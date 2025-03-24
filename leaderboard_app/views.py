from django.shortcuts import render

def leaderboard_view(request):
    leaderboard = [
        {"name": "Karl Bradley", "total_score": 1653},
        {"name": "Alice Smith", "total_score": 1432},
    ]
    return render(request, "leaderboard_app/leaderboard.html", {"leaderboard": leaderboard})