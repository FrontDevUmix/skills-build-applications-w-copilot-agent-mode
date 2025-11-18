from rest_framework import serializers
from .models import Team, TeamMembership
from django.contrib.auth.models import User

class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ['id', 'username', 'email']

class TeamMembershipSerializer(serializers.ModelSerializer):
    user = UserSerializer(read_only=True)
    class Meta:
        model = TeamMembership
        fields = ['id', 'user', 'role', 'joined_at']

class TeamSerializer(serializers.ModelSerializer):
    members = TeamMembershipSerializer(source='teammembership_set', many=True, read_only=True)
    created_by = UserSerializer(read_only=True)
    class Meta:
        model = Team
        fields = ['id', 'name', 'description', 'created_by', 'members', 'created_at', 'updated_at']
