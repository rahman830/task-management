from django.test import TestCase
from django.contrib.auth.models import User
from .models import Task


class TaskModelTest(TestCase):

    def setUp(self):

        self.user = User.objects.create_user(
            username='rahman',
            password='test12345'
        )

        self.task = Task.objects.create(
            user=self.user,
            title='Learn Django',
            description='Practice Django daily',
            priority='high',
            status='pending'
        )

    def test_task_creation(self):

        self.assertEqual(
            self.task.title,
            'Learn Django'
        )

    def test_task_priority(self):

        self.assertEqual(
            self.task.priority,
            'high'
        )

    def test_task_status(self):

        self.assertEqual(
            self.task.status,
            'pending'
        )