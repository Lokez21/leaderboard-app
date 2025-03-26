from django.contrib import admin
from leaderboard_app.models import Participant, Submission

@admin.register(Participant)
class ParticipantAdmin(admin.ModelAdmin):
    list_display = ('fullname', 'submission_count', 'top_score')
    search_fields = ('fullname',)

    def submission_count(self, obj):
        return obj.submissions.count()

    def top_score(self, obj):
        return obj.submissions.order_by('-score').first().score if obj.submissions.exists() else '-'


@admin.register(Submission)
class SubmissionAdmin(admin.ModelAdmin):
    list_display = ('participant', 'competition_name', 'score', 'submitted_on')
    list_filter = ('submitted_on',)
    search_fields = ('competition_name', 'participant__fullname')