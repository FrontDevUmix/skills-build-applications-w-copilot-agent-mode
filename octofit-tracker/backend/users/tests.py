from django.test import TestCase
from django.contrib.auth.models import User
from .models import UserProfile

class UserProfileModelTest(TestCase):
    def setUp(self):
        self.user = User.objects.create(username='testuser')

    def test_create_user_profile(self):
        profile = UserProfile.objects.create(user=self.user, bio='Test bio', fitness_level='beginner')
        self.assertEqual(profile.user.username, 'testuser')
        self.assertEqual(profile.bio, 'Test bio')
        self.assertEqual(profile.fitness_level, 'beginner')
