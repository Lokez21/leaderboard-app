from django.db import models

class Participant(models.Model):
    fullname = models.CharField(max_length=120)

    def __str__(self):
        return self.fullname


class Submission(models.Model):
    participant = models.ForeignKey(Participant, on_delete=models.CASCADE, related_name='submissions')
    competition_name = models.CharField(max_length=255)
    submitted_on = models.DateField(blank=True, null=True)
    score = models.IntegerField(blank=True, null=True)

    def __str__(self):
        return f"'{self.competition_name}' - by ({self.participant.fullname})"
