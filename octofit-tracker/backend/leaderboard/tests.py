from django.test import TestCase
from django.contrib.auth.models import User
from .models import LeaderboardEntry
from teams.models import Team

class LeaderboardEntryModelTest(TestCase):
    def setUp(self):
        self.user = User.objects.create(username='testuser')
        self.team = Team.objects.create(name='Test Team', created_by=self.user)

    def test_create_leaderboard_entry(self):
        entry = LeaderboardEntry.objects.create(user=self.user, team=self.team, total_points=100, total_activities=5)
        self.assertEqual(entry.user.username, 'testuser')
        self.assertEqual(entry.team.name, 'Test Team')
        self.assertEqual(entry.total_points, 100)
        self.assertEqual(entry.total_activities, 5)
