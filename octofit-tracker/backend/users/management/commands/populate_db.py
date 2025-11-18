from django.core.management.base import BaseCommand
from django.contrib.auth.models import User
from django.utils import timezone
from datetime import timedelta, datetime
from users.models import UserProfile
from activities.models import Activity
from teams.models import Team, TeamMembership
from workouts.models import WorkoutSuggestion
from leaderboard.models import LeaderboardEntry

class Command(BaseCommand):
    help = 'Populate the octofit_db database with test data'

    def handle(self, *args, **options):
        self.stdout.write(self.style.SUCCESS('Starting database population...'))

        # Clear existing data
        self.stdout.write('Clearing existing data...')
        LeaderboardEntry.objects.all().delete()
        Activity.objects.all().delete()
        TeamMembership.objects.all().delete()
        Team.objects.all().delete()
        WorkoutSuggestion.objects.all().delete()
        UserProfile.objects.all().delete()
        User.objects.all().delete()

        # Create users
        self.stdout.write('Creating users...')
        users_data = [
            {'username': 'john_runner', 'email': 'john@example.com', 'first_name': 'John', 'last_name': 'Doe', 'fitness_level': 'intermediate'},
            {'username': 'sarah_fitness', 'email': 'sarah@example.com', 'first_name': 'Sarah', 'last_name': 'Smith', 'fitness_level': 'advanced'},
            {'username': 'mike_cyclist', 'email': 'mike@example.com', 'first_name': 'Mike', 'last_name': 'Johnson', 'fitness_level': 'beginner'},
            {'username': 'emma_yoga', 'email': 'emma@example.com', 'first_name': 'Emma', 'last_name': 'Williams', 'fitness_level': 'intermediate'},
            {'username': 'alex_swimmer', 'email': 'alex@example.com', 'first_name': 'Alex', 'last_name': 'Brown', 'fitness_level': 'advanced'},
        ]

        users = {}
        for user_data in users_data:
            fitness_level = user_data.pop('fitness_level')
            user = User.objects.create_user(
                username=user_data['username'],
                email=user_data['email'],
                first_name=user_data['first_name'],
                last_name=user_data['last_name'],
                password='password123'
            )
            UserProfile.objects.create(
                user=user,
                fitness_level=fitness_level,
                bio=f"Fitness enthusiast and {fitness_level} level athlete",
                height=170 + len(user_data['username']) % 20,
                weight=60 + len(user_data['username']) % 30
            )
            users[user_data['username']] = user
            self.stdout.write(self.style.SUCCESS(f'  Created user: {user.username}'))

        # Create teams
        self.stdout.write('Creating teams...')
        teams_data = [
            {'name': 'Morning Warriors', 'description': 'Early birds who love morning workouts', 'creator': 'john_runner', 'members': ['john_runner', 'sarah_fitness', 'emma_yoga']},
            {'name': 'Cardio Kings', 'description': 'Focused on cardiovascular fitness', 'creator': 'mike_cyclist', 'members': ['mike_cyclist', 'alex_swimmer', 'john_runner']},
            {'name': 'Weekend Warriors', 'description': 'Making the most of weekend fitness', 'creator': 'sarah_fitness', 'members': ['sarah_fitness', 'emma_yoga', 'alex_swimmer', 'mike_cyclist']},
        ]

        teams = {}
        for team_data in teams_data:
            team = Team.objects.create(
                name=team_data['name'],
                description=team_data['description'],
                created_by=users[team_data['creator']]
            )
            
            for member_username in team_data['members']:
                role = 'admin' if member_username == team_data['creator'] else 'member'
                TeamMembership.objects.create(
                    user=users[member_username],
                    team=team,
                    role=role
                )
            
            teams[team_data['name']] = team
            self.stdout.write(self.style.SUCCESS(f'  Created team: {team.name}'))

        # Create activities
        self.stdout.write('Creating activities...')
        activities_data = [
            {'user': 'john_runner', 'type': 'running', 'duration': 45, 'distance': 8.5, 'calories': 550, 'days_ago': 1},
            {'user': 'john_runner', 'type': 'running', 'duration': 30, 'distance': 5.0, 'calories': 400, 'days_ago': 3},
            {'user': 'sarah_fitness', 'type': 'gym', 'duration': 60, 'distance': None, 'calories': 450, 'days_ago': 1},
            {'user': 'sarah_fitness', 'type': 'yoga', 'duration': 45, 'distance': None, 'calories': 200, 'days_ago': 2},
            {'user': 'mike_cyclist', 'type': 'cycling', 'duration': 90, 'distance': 25.0, 'calories': 700, 'days_ago': 1},
            {'user': 'mike_cyclist', 'type': 'cycling', 'duration': 60, 'distance': 18.0, 'calories': 500, 'days_ago': 4},
            {'user': 'emma_yoga', 'type': 'yoga', 'duration': 60, 'distance': None, 'calories': 250, 'days_ago': 1},
            {'user': 'emma_yoga', 'type': 'walking', 'duration': 30, 'distance': 3.5, 'calories': 150, 'days_ago': 2},
            {'user': 'alex_swimmer', 'type': 'swimming', 'duration': 45, 'distance': 2.0, 'calories': 500, 'days_ago': 1},
            {'user': 'alex_swimmer', 'type': 'swimming', 'duration': 60, 'distance': 3.0, 'calories': 650, 'days_ago': 3},
        ]

        for activity_data in activities_data:
            activity_date = timezone.now() - timedelta(days=activity_data['days_ago'])
            Activity.objects.create(
                user=users[activity_data['user']],
                activity_type=activity_data['type'],
                duration=activity_data['duration'],
                distance=activity_data['distance'],
                calories_burned=activity_data['calories'],
                activity_date=activity_date,
                notes=f"Great {activity_data['type']} session!"
            )
        
        self.stdout.write(self.style.SUCCESS(f'  Created {len(activities_data)} activities'))

        # Create workout suggestions
        self.stdout.write('Creating workout suggestions...')
        workouts_data = [
            {
                'title': '5K Beginner Running Plan',
                'description': 'Perfect for those starting their running journey. Build up to running 5K continuously.',
                'difficulty': 'beginner',
                'duration': 30,
                'workout_type': 'running',
                'exercises': '1. 5 min warm-up walk\n2. Alternate 1 min jog / 2 min walk (repeat 6 times)\n3. 5 min cool-down walk'
            },
            {
                'title': 'Full Body Strength Training',
                'description': 'A comprehensive workout targeting all major muscle groups.',
                'difficulty': 'intermediate',
                'duration': 45,
                'workout_type': 'gym',
                'exercises': '1. Squats - 3 sets of 12\n2. Push-ups - 3 sets of 10\n3. Lunges - 3 sets of 10 each leg\n4. Plank - 3 sets of 30 seconds\n5. Dumbbell rows - 3 sets of 12'
            },
            {
                'title': 'Morning Yoga Flow',
                'description': 'Start your day with this energizing yoga sequence.',
                'difficulty': 'beginner',
                'duration': 20,
                'workout_type': 'yoga',
                'exercises': '1. Sun Salutations - 5 rounds\n2. Warrior I & II - hold each 30 seconds\n3. Tree Pose - 1 minute each side\n4. Child\'s Pose - 2 minutes'
            },
            {
                'title': 'HIIT Cardio Blast',
                'description': 'High-intensity interval training for maximum calorie burn.',
                'difficulty': 'advanced',
                'duration': 30,
                'workout_type': 'gym',
                'exercises': '1. Jumping jacks - 45 sec\n2. Burpees - 45 sec\n3. Mountain climbers - 45 sec\n4. High knees - 45 sec\n5. Rest - 15 sec\nRepeat circuit 4 times'
            },
            {
                'title': 'Cyclist Endurance Builder',
                'description': 'Build your cycling endurance with this structured ride.',
                'difficulty': 'intermediate',
                'duration': 60,
                'workout_type': 'cycling',
                'exercises': '1. Easy warm-up - 10 min\n2. Steady moderate pace - 40 min\n3. Cool-down - 10 min\nMaintain cadence of 80-90 RPM'
            },
            {
                'title': 'Swimming Technique Session',
                'description': 'Focus on improving your swimming technique and efficiency.',
                'difficulty': 'intermediate',
                'duration': 45,
                'workout_type': 'swimming',
                'exercises': '1. Warm-up - 200m easy\n2. Drill work - 4x50m (catch-up drill)\n3. Main set - 8x100m with 20sec rest\n4. Cool-down - 200m easy'
            },
        ]

        for workout_data in workouts_data:
            WorkoutSuggestion.objects.create(**workout_data)
        
        self.stdout.write(self.style.SUCCESS(f'  Created {len(workouts_data)} workout suggestions'))

        # Create leaderboard entries
        self.stdout.write('Creating leaderboard entries...')
        for username, user in users.items():
            user_activities = Activity.objects.filter(user=user)
            total_activities = user_activities.count()
            total_points = sum(activity.calories_burned or 0 for activity in user_activities)
            last_activity = user_activities.first()
            
            LeaderboardEntry.objects.create(
                user=user,
                total_points=total_points,
                total_activities=total_activities,
                last_activity_date=last_activity.activity_date if last_activity else None
            )
        
        self.stdout.write(self.style.SUCCESS(f'  Created {LeaderboardEntry.objects.count()} leaderboard entries'))

        # Summary
        self.stdout.write(self.style.SUCCESS('\n=== Database Population Complete ==='))
        self.stdout.write(self.style.SUCCESS(f'Users created: {User.objects.count()}'))
        self.stdout.write(self.style.SUCCESS(f'Teams created: {Team.objects.count()}'))
        self.stdout.write(self.style.SUCCESS(f'Activities created: {Activity.objects.count()}'))
        self.stdout.write(self.style.SUCCESS(f'Workout suggestions created: {WorkoutSuggestion.objects.count()}'))
        self.stdout.write(self.style.SUCCESS(f'Leaderboard entries created: {LeaderboardEntry.objects.count()}'))
        self.stdout.write(self.style.SUCCESS('\nAll users have password: password123'))
