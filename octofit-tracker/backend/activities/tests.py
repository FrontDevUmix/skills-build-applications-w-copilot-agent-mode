from django.test import TestCase
from django.contrib.auth.models import User
from .models import Activity
from datetime import datetime

class ActivityModelTest(TestCase):
    def setUp(self):
        self.user = User.objects.create(username='testuser')

    def test_create_activity(self):
        activity = Activity.objects.create(user=self.user, activity_type='running', duration=30, activity_date=datetime.now())
        self.assertEqual(activity.user.username, 'testuser')
        self.assertEqual(activity.activity_type, 'running')
        self.assertEqual(activity.duration, 30)
