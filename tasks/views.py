from django.shortcuts import render, redirect, get_object_or_404
from .models import Board, TaskList, Task
from .forms import BoardForm, TaskListForm, TaskForm, BoardMemberForm
from django.db.models import Q, Max
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import login, get_user_model
from django.contrib.auth.decorators import login_required
from django.http import JsonResponse
from django.views.decorators.http import require_POST


def accessible_tasks(user):
    return Task.objects.filter(
        Q(task_list__board__owner=user) |
        Q(task_list__board__members=user)
    ).distinct()


def board_users(board):
    User = get_user_model()

    return User.objects.filter(
        Q(id=board.owner_id) |
        Q(id__in=board.members.values_list("id", flat=True))
    ).distinct()


@login_required
def task_list(request):
    return redirect("board_list")


@login_required
@require_POST
def toggle_task(request, task_id):
    task = get_object_or_404(
        accessible_tasks(request.user),
        id=task_id
    )

    board = task.task_list.board

    target_name = (
        "Pendiente" if task.completed else "Completado"
    )

    column = get_object_or_404(
        TaskList,
        board=board,
        name=target_name
    )

    task.task_list = column
    task.completed = column.name == "Completado"
    task.save()

    return redirect("board_detail", board_id=board.id)


@login_required
@require_POST
def delete_task(request, task_id):
    task = get_object_or_404(
        accessible_tasks(request.user),
        id=task_id
    )

    board_id = task.task_list.board_id
    task.delete()

    return redirect("board_detail", board_id=board_id)


@login_required
def edit_task(request, task_id):
    task = get_object_or_404(
        accessible_tasks(request.user),
        id=task_id
    )

    board = task.task_list.board

    if request.method == "POST":
        form = TaskForm(request.POST, instance=task)
    else:
        form = TaskForm(instance=task)

    form.fields["assigned_to"].queryset = board_users(board)

    if request.method == "POST" and form.is_valid():
        form.save()

        return redirect("board_detail", board_id=board.id)

    return render(request, "tasks/task_edit.html", {
        "form": form,
        "task": task,
        "board": board,
    })


def register(request):
    if request.method == "POST":
        form = UserCreationForm(request.POST)

        if form.is_valid():
            user = form.save()
            login(request, user)

            return redirect("board_list")
    else:
        form = UserCreationForm()

    return render(request, "tasks/register.html", {
        "form": form,
    })


@login_required
def board_list(request):
    boards = Board.objects.filter(
        Q(owner=request.user) |
        Q(members=request.user)
    ).distinct()

    if request.method == "POST":
        form = BoardForm(request.POST)

        if form.is_valid():
            board = form.save(commit=False)
            board.owner = request.user
            board.save()

            TaskList.objects.create(
                board=board,
                name="Pendiente",
                position=0
            )

            TaskList.objects.create(
                board=board,
                name="En progreso",
                position=1
            )

            TaskList.objects.create(
                board=board,
                name="Completado",
                position=2
            )

            return redirect("board_list")
    else:
        form = BoardForm()

    return render(request, "tasks/board_list.html", {
        "boards": boards,
        "form": form,
    })


@login_required
def board_detail(request, board_id):
    board = get_object_or_404(
        Board.objects.filter(
            Q(owner=request.user) |
            Q(members=request.user)
        ).distinct(),
        id=board_id
    )

    columns = board.columns.all()

    return render(request, "tasks/board_detail.html", {
        "board": board,
        "columns": columns,
    })


@login_required
def create_task(request, column_id):
    column = get_object_or_404(
        TaskList.objects.filter(
            Q(board__owner=request.user) |
            Q(board__members=request.user)
        ).distinct(),
        id=column_id
    )

    board = column.board

    if request.method == "POST":
        form = TaskForm(request.POST)
    else:
        form = TaskForm()

    form.fields["assigned_to"].queryset = board_users(board)

    if request.method == "POST" and form.is_valid():
        task = form.save(commit=False)
        task.task_list = column
        task.completed = column.name == "Completado"

        last_position = column.tasks.aggregate(
            maximum=Max("position")
        )["maximum"]

        task.position = (
            0 if last_position is None else last_position + 1
        )

        task.save()

        return redirect("board_detail", board_id=board.id)

    return render(request, "tasks/task_create.html", {
        "form": form,
        "column": column,
        "board": board,
    })


@login_required
def add_member(request, board_id):
    board = get_object_or_404(
        Board,
        id=board_id,
        owner=request.user
    )

    if request.method == "POST":
        form = BoardMemberForm(request.POST, board=board)

        if form.is_valid():
            user = form.cleaned_data["user"]
            board.members.add(user)

            return redirect("board_detail", board_id=board.id)
    else:
        form = BoardMemberForm(board=board)

    return render(request, "tasks/add_member.html", {
        "form": form,
        "board": board,
    })


@login_required
@require_POST
def move_task(request, task_id):
    task = get_object_or_404(
        accessible_tasks(request.user),
        id=task_id
    )

    column_id = request.POST.get("column_id", "")

    if not column_id.isdecimal():
        return JsonResponse(
            {"success": False},
            status=400
        )

    column = get_object_or_404(
        TaskList,
        id=column_id,
        board=task.task_list.board
    )

    if task.task_list_id != column.id:
        last_position = column.tasks.aggregate(
            maximum=Max("position")
        )["maximum"]

        task.position = (
            0 if last_position is None else last_position + 1
        )

    task.task_list = column
    task.completed = column.name == "Completado"
    task.save()

    return JsonResponse({"success": True})

@login_required
def create_column(request, board_id):
    board = get_object_or_404(
        Board,
        id=board_id,
        owner=request.user
    )

    if request.method == "POST":
        form = TaskListForm(request.POST)

        if form.is_valid():
            column = form.save(commit=False)
            column.board = board

            if board.columns.filter(name__iexact=column.name).exists():
                form.add_error("name", "Esta columna ya existe.")
            else:
                last_position = board.columns.aggregate(
                    maximum=Max("position")
                )["maximum"]

                column.position = (
                    0 if last_position is None else last_position + 1
                )

                column.save()

                return redirect("board_detail", board_id=board.id)
    else:
        form = TaskListForm()

    return render(request, "tasks/column_create.html", {
        "form": form,
        "board": board,
    })

@login_required
def edit_board(request, board_id):
    board = get_object_or_404(
        Board,
        id=board_id,
        owner=request.user
    )

    if request.method == "POST":
        form = BoardForm(request.POST, instance=board)

        if form.is_valid():
            form.save()

            return redirect("board_detail", board_id=board.id)
    else:
        form = BoardForm(instance=board)

    return render(request, "tasks/board_edit.html", {
        "form": form,
        "board": board,
    })


@login_required
@require_POST
def delete_board(request, board_id):
    board = get_object_or_404(
        Board,
        id=board_id,
        owner=request.user
    )

    board.delete()

    return redirect("board_list")