from django.shortcuts import render, redirect
from matches.models import Player, Match
from matches.forms import PlayerForm, MatchForm


def stats(request):
    players = Player.objects.all()
    matches = Match.objects.all()

    if players.count() != 2:
        return render(request, "stats.html", {"error": "There must be exactly 2 players to show stats."})

    player1, player2 = players
    player1_wins = matches.filter(winner=player1).count()
    player2_wins = matches.filter(winner=player2).count()
    total_matches = matches.count()

    player1_pct = round(player1_wins / total_matches * 100, 1) if total_matches else 0
    player2_pct = round(player2_wins / total_matches * 100, 1) if total_matches else 0

    # Include a blank form for the modal
    form = MatchForm()

    context = {
        "player1": player1,
        "player2": player2,
        "player1_wins": player1_wins,
        "player2_wins": player2_wins,
        "player1_pct": player1_pct,
        "player2_pct": player2_pct,
        "total_matches": total_matches,
        "form": form,
    }

    return render(request, "stats.html", context)

def home(request):
    players = Player.objects.all()
    matches = Match.objects.all()

    # Compute head-to-head stats if exactly 2 players
    if players.count() == 2:
        player1, player2 = players
        player1_wins = matches.filter(winner=player1).count()
        player2_wins = matches.filter(winner=player2).count()
        total_matches = matches.count()
    else:
        player1 = player2 = None
        player1_wins = player2_wins = total_matches = 0

    context = {
        "players": players,
        "matches": matches,
        "player1": player1,
        "player2": player2,
        "player1_wins": player1_wins,
        "player2_wins": player2_wins,
        "total_matches": total_matches,
    }

    return render(request, "home.html", context)


def players(request):
    players = Player.objects.all()
    return render(request, "players.html", {"players": players})


def add_player(request):
    if request.method == "POST":
        form = PlayerForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("players")
    else:
        form = PlayerForm()

    return render(request, "add_player.html", {"form": form})


def matches(request):
    matches = Match.objects.all().order_by("-date_played")
    return render(request, "matches.html", {"matches": matches})


def add_match(request):
    if request.method == "POST":
        form = MatchForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("matches")
    else:
        form = MatchForm()

    return render(request, "add_match.html", {"form": form})
