from django import forms
from .models import Board, TaskList, Task
from django.contrib.auth import get_user_model


class BoardForm(forms.ModelForm):
    class Meta:
        model = Board
        fields = ["name", "description"]
        labels = {
            "name": "Nombre del tablero",
            "description": "Descripción",
        }


class TaskListForm(forms.ModelForm):
    class Meta:
        model = TaskList
        fields = ["name"]
        labels = {
            "name": "Nombre de la columna",
        }


class TaskForm(forms.ModelForm):
    class Meta:
        model = Task
        fields = [
            "title",
            "description",
            "assigned_to",
            "priority",
            "labels",
            "due_date",
        ]
        labels = {
            "title": "Título",
            "description": "Descripción",
            "assigned_to": "Asignar a",
            "priority": "Prioridad",
            "labels": "Etiquetas",
            "due_date": "Fecha límite",
        }
        widgets = {
            "due_date": forms.DateInput(
                attrs={"type": "date"}
            ),
        }
class BoardMemberForm(forms.Form):
    user = forms.ModelChoiceField(
        queryset=get_user_model().objects.none(),
        label="Seleccionar usuario"
    )

    def __init__(self, *args, board, **kwargs):
        super().__init__(*args, **kwargs)

        self.fields["user"].queryset = (
            get_user_model().objects
            .filter(is_active=True)
            .exclude(id=board.owner_id)
            .exclude(id__in=board.members.values_list("id", flat=True))
        )        
