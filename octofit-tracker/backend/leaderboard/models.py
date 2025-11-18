from django.db import models
from django.contrib.auth.models import User
from teams.models import Team

class LeaderboardEntry(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='leaderboard_entries')
    team = models.ForeignKey(Team, on_delete=models.CASCADE, related_name='leaderboard_entries', null=True, blank=True)
    total_points = models.IntegerField(default=0)
    total_activities = models.IntegerField(default=0)
    last_activity_date = models.DateTimeField(null=True, blank=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name_plural = 'Leaderboard Entries'
        ordering = ['-total_points', '-last_activity_date']

    def __str__(self):
        return f"{self.user.username} - {self.total_points} pts"
