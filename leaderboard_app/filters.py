import django_filters

from leaderboard_app.models import Participant

class ParticipantFilter(django_filters.FilterSet):
    fullname = django_filters.CharFilter(
        lookup_expr='icontains',
        label='Full Name',
        widget=django_filters.widgets.forms.TextInput(attrs={
            'class': 'form-control',
            'placeholder': 'Search by full name...'
        })
    )

    class Meta:
        model = Participant
        fields = ['fullname']