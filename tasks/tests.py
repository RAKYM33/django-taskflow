from django.test import TestCase
from django.contrib.auth import get_user_model
from django.urls import reverse
from .models import Board, TaskList, Task


class SecurityTests(TestCase):

    def setUp(self):
        User = get_user_model()

        self.owner = User.objects.create_user(
            username="propietario",
            password="TestPassword123!"
        )

        self.outsider = User.objects.create_user(
            username="externo",
            password="TestPassword123!"
        )

        self.board = Board.objects.create(
            name="Tablero privado",
            owner=self.owner
        )

        self.column = TaskList.objects.create(
            board=self.board,
            name="Pendiente"
        )

        self.task = Task.objects.create(
            title="Tarea privada",
            task_list=self.column
        )

        self.client.force_login(self.outsider)

    def test_private_board(self):
        response = self.client.get(
            reverse("board_detail", args=[self.board.id])
        )
        self.assertEqual(response.status_code, 404)

    def test_private_task_edit(self):
        response = self.client.get(
            reverse("edit_task", args=[self.task.id])
        )
        self.assertEqual(response.status_code, 404)

    def test_private_task_delete(self):
        response = self.client.post(
            reverse("delete_task", args=[self.task.id])
        )
        self.assertEqual(response.status_code, 404)
        self.assertTrue(
            Task.objects.filter(id=self.task.id).exists()
        )

    def test_private_task_move(self):
        response = self.client.post(
            reverse("move_task", args=[self.task.id]),
            {"column_id": self.column.id}
        )
        self.assertEqual(response.status_code, 404)