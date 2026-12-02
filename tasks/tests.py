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

class BoardCRUDTests(TestCase):

    def setUp(self):
        User = get_user_model()

        self.owner = User.objects.create_user(
            username="owner_test",
            password="TestPassword123!"
        )

        self.member = User.objects.create_user(
            username="member_test",
            password="TestPassword123!"
        )

        self.board = Board.objects.create(
            name="Tablero de prueba",
            description="Descripción original",
            owner=self.owner
        )

        self.board.members.add(self.member)

        self.column = TaskList.objects.create(
            board=self.board,
            name="Pendiente"
        )

        self.task = Task.objects.create(
            title="Tarea de prueba",
            task_list=self.column
        )

        self.client.force_login(self.owner)

    def test_owner_can_open_edit_form(self):
        response = self.client.get(
            reverse("edit_board", args=[self.board.id])
        )
        self.assertEqual(response.status_code, 200)

    def test_owner_can_edit_board(self):
        response = self.client.post(
            reverse("edit_board", args=[self.board.id]),
            {
                "name": "Tablero actualizado",
                "description": "Nueva descripción"
            }
        )

        self.board.refresh_from_db()

        self.assertEqual(response.status_code, 302)
        self.assertEqual(self.board.name, "Tablero actualizado")
        self.assertEqual(self.board.description, "Nueva descripción")

    def test_owner_can_delete_board(self):
        response = self.client.post(
            reverse("delete_board", args=[self.board.id])
        )

        self.assertEqual(response.status_code, 302)
        self.assertFalse(
            Board.objects.filter(id=self.board.id).exists()
        )

    def test_member_cannot_edit_board(self):
        self.client.force_login(self.member)

        response = self.client.post(
            reverse("edit_board", args=[self.board.id]),
            {"name": "Cambio no autorizado"}
        )

        self.assertEqual(response.status_code, 404)
        self.board.refresh_from_db()
        self.assertEqual(self.board.name, "Tablero de prueba")

    def test_member_cannot_delete_board(self):
        self.client.force_login(self.member)

        response = self.client.post(
            reverse("delete_board", args=[self.board.id])
        )

        self.assertEqual(response.status_code, 404)
        self.assertTrue(
            Board.objects.filter(id=self.board.id).exists()
        )

    def test_delete_requires_post(self):
        response = self.client.get(
            reverse("delete_board", args=[self.board.id])
        )

        self.assertEqual(response.status_code, 405)
        self.assertTrue(
            Board.objects.filter(id=self.board.id).exists()
        )

    def test_delete_board_removes_related_data(self):
        self.client.post(
            reverse("delete_board", args=[self.board.id])
        )

        self.assertFalse(
            TaskList.objects.filter(id=self.column.id).exists()
        )

        self.assertFalse(
            Task.objects.filter(id=self.task.id).exists()
        )        