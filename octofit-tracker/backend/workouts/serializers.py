from rest_framework import serializers
from .models import WorkoutSuggestion

class WorkoutSuggestionSerializer(serializers.ModelSerializer):
    class Meta:
        model = WorkoutSuggestion
        fields = ['id', 'title', 'description', 'difficulty', 'duration', 'workout_type', 'exercises', 'created_at', 'updated_at']
