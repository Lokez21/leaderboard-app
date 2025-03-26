from django.test import TestCase
from django.urls import reverse
from leaderboard_app.models import Participant, Submission
from datetime import date

class LeaderboardViewTests(TestCase):

    def setUp(self):
        # Create participant with 3+ submissions
        p1 = Participant.objects.create(fullname="Alice")
        Submission.objects.create(participant=p1, competition_name="C1", score=100, submitted_on=date.today())
        Submission.objects.create(participant=p1, competition_name="C2", score=200, submitted_on=date.today())
        Submission.objects.create(participant=p1, competition_name="C3", score=300, submitted_on=date.today())

        # Participant with < 3 submissions (should be excluded)
        p2 = Participant.objects.create(fullname="Bob")
        Submission.objects.create(participant=p2, competition_name="C1", score=400, submitted_on=date.today())

        # Participant with 4 scores to test top 24 logic
        p3 = Participant.objects.create(fullname="Charlie")
        for i in range(4):
            Submission.objects.create(participant=p3, competition_name=f"C{i}", score=100+i, submitted_on=date.today())

    def test_participants_filtered_by_submission_count(self):
        response = self.client.get(reverse('leaderboard-home'))
        leaderboard = response.context['leaderboard']
        names = [p.fullname for p in leaderboard]
        self.assertIn("Alice", names)
        self.assertIn("Charlie", names)
        self.assertNotIn("Bob", names)  # Less than 3 submissions

    def test_total_score_calculation(self):
        response = self.client.get(reverse('leaderboard-home'))
        leaderboard = response.context['leaderboard']
        alice = next(p for p in leaderboard if p.fullname == "Alice")
        self.assertEqual(alice.total_score, 600)  # 100 + 200 + 300
