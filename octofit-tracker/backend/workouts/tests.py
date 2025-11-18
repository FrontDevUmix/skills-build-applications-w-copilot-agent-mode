from django.test import TestCase
from .models import WorkoutSuggestion

class WorkoutSuggestionModelTest(TestCase):
    def test_create_workout_suggestion(self):
        workout = WorkoutSuggestion.objects.create(title='Test Workout', description='Test', difficulty='beginner', duration=20, workout_type='cardio', exercises='Jumping Jacks')
        self.assertEqual(workout.title, 'Test Workout')
        self.assertEqual(workout.difficulty, 'beginner')
