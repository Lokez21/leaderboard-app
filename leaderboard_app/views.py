from django.views.generic import DetailView
from django.views.generic.list import ListView
from django_filters.views import FilterView

from .models import Participant
from .filters import ParticipantFilter

class LeaderboardListView(ListView):
    model = Participant
    paginate_by = 50
    template_name = 'leaderboard_app/leaderboard.html'
    context_object_name = 'leaderboard'

    def get_queryset(self):
        participants = Participant.objects.prefetch_related('submissions').all()

        # Filter users with at least 3 submissions
        participants = [participant for participant in participants if participant.submissions.count() >= 3]

        # Get only top 24 submissions for each users if exists
        for participant in participants:
            top_24 = participant.submissions.order_by('-score')[:24]
            participant.total_score = sum(sub.score for sub in top_24 if sub.score is not None)

        # Sort by total_score descending
        participants.sort(key=lambda p: p.total_score, reverse=True)

        # Assign ranks logic based on the scores
        previous_score = None
        rank_counter = 0

        for participant in participants:
            if participant.total_score == previous_score:
                rank_counter = rank_counter
            else:
                rank_counter = rank_counter + 1
            previous_score = participant.total_score

            participant.rank = rank_counter

        return participants


class ParticipantDetailView(DetailView):
    model = Participant
    template_name = 'leaderboard_app/participant_detail.html'
    context_object_name = 'participant'

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['submissions'] = self.object.submissions.order_by('-submitted_on')
        context['submission_count'] = self.object.submissions.count()
        return context


class ParticipantSearchView(FilterView):
    model = Participant
    filterset_class = ParticipantFilter
    template_name = 'leaderboard_app/participant_search.html'
    context_object_name = 'participants'
    paginate_by = 10