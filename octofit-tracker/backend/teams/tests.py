from django.test import TestCase
from django.contrib.auth.models import User
from .models import Team

class TeamModelTest(TestCase):
    def setUp(self):
        self.user = User.objects.create(username='testuser')

    def test_create_team(self):
        team = Team.objects.create(name='Test Team', created_by=self.user)
        self.assertEqual(team.name, 'Test Team')
        self.assertEqual(team.created_by.username, 'testuser')
