from django.test import TestCase
from .models import Team, CustomUser, Activity, Workout, Leaderboard

class ModelTests(TestCase):
    def test_team_creation(self):
        team = Team.objects.create(name='Test Team')
        self.assertEqual(str(team), 'Test Team')

    def test_user_creation(self):
        team = Team.objects.create(name='Test Team')
        user = CustomUser.objects.create_user(username='testuser', email='test@example.com', password='testpass', team=team)
        self.assertEqual(str(user), 'testuser')

    def test_activity_creation(self):
        team = Team.objects.create(name='Test Team')
        user = CustomUser.objects.create_user(username='testuser', email='test@example.com', password='testpass', team=team)
        activity = Activity.objects.create(user=user, type='run', duration=30, distance=5)
        self.assertEqual(str(activity), 'testuser - run')

    def test_workout_creation(self):
        workout = Workout.objects.create(name='Workout', description='desc')
        self.assertEqual(str(workout), 'Workout')

    def test_leaderboard_creation(self):
        team = Team.objects.create(name='Test Team')
        user = CustomUser.objects.create_user(username='testuser', email='test@example.com', password='testpass', team=team)
        leaderboard = Leaderboard.objects.create(user=user, score=100)
        self.assertEqual(str(leaderboard), 'testuser: 100')
