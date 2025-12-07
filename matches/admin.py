from django.contrib import admin
from .models import Player, Match

@admin.register(Player)
class PlayerAdmin(admin.ModelAdmin):
    list_display = ('name',)

@admin.register(Match)
class MatchAdmin(admin.ModelAdmin):
    list_display = ('date_played', 'player1', 'player2', 'winner')
    list_filter = ('date_played', 'player1', 'player2', 'winner')
    search_fields = ('player1__name', 'player2__name', 'winner__name')
