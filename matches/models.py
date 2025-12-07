from django.db import models
from django.utils import timezone

class Player(models.Model):
    name = models.CharField(max_length=100)

    def __str__(self):
        return self.name


class Match(models.Model):
    player1 = models.ForeignKey(Player, on_delete=models.CASCADE, related_name='matches_as_player1')
    player2 = models.ForeignKey(Player, on_delete=models.CASCADE, related_name='matches_as_player2')
    winner = models.ForeignKey(Player, on_delete=models.CASCADE, related_name='matches_won')
    date_played = models.DateField(default=timezone.now)

    def __str__(self):
        return f"{self.player1} vs {self.player2} ({self.winner} won)"
