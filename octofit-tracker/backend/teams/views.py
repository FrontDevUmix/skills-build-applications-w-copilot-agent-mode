from django.shortcuts import render
from rest_framework import viewsets
from .models import Team, TeamMembership
from .serializers import TeamSerializer, TeamMembershipSerializer

# Create your views here.

class TeamViewSet(viewsets.ModelViewSet):
    queryset = Team.objects.all()
    serializer_class = TeamSerializer

class TeamMembershipViewSet(viewsets.ModelViewSet):
    queryset = TeamMembership.objects.all()
    serializer_class = TeamMembershipSerializer
