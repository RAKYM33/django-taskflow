from django.test import TestCase
from .models import Task


class TaskModelTest(TestCase):

    def test_create_task(self):
        task = Task.objects.create(
            title="Tarea de prueba",
            description="Probando el modelo Task"
        )

        self.assertEqual(task.title, "Tarea de prueba")
        self.assertFalse(task.completed)
class TaskViewsTest(TestCase):

    def setUp(self):
        self.task = Task.objects.create(
            title="Estudiar Django",
            description="Repasar las clases"
        )

    def test_task_list(self):
        response = self.client.get('/')
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Estudiar Django")

    def test_create_task(self):
        self.client.post('/', {
            'title': 'Nueva tarea',
            'description': 'Descripción de prueba'
        })
        self.assertTrue(
            Task.objects.filter(title='Nueva tarea').exists()
        )

    def test_toggle_task(self):
        self.client.post(f'/toggle/{self.task.id}/')
        self.task.refresh_from_db()
        self.assertTrue(self.task.completed)

    def test_edit_task(self):
        self.client.post(f'/edit/{self.task.id}/', {
            'title': 'Tarea modificada',
            'description': 'Nueva descripción'
        })
        self.task.refresh_from_db()
        self.assertEqual(self.task.title, 'Tarea modificada')

    def test_delete_task(self):
        self.client.post(f'/delete/{self.task.id}/')
        self.assertFalse(
            Task.objects.filter(id=self.task.id).exists()
        )

    def test_filter_pending(self):
        response = self.client.get('/?status=pending')
        self.assertContains(response, 'Estudiar Django')

    def test_filter_completed(self):
        response = self.client.get('/?status=completed')
        self.assertNotContains(response, 'Estudiar Django')        