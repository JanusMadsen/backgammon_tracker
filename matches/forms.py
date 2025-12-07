from django import forms
from .models import Player, Match

class PlayerForm(forms.ModelForm):
    class Meta:
        model = Player
        fields = ['name']

class MatchForm(forms.ModelForm):
    # New confirmation checkboxes
    player1_confirm = forms.BooleanField(
        required=True,
        label="Mie confirms this match is correct"
    )
    player2_confirm = forms.BooleanField(
        required=True,
        label="Janus confirms this match is correct"
    )

    class Meta:
        model = Match
        fields = ['player1', 'player2', 'winner', 'player1_confirm', 'player2_confirm']

    def clean(self):
        cleaned_data = super().clean()
        p1 = cleaned_data.get("player1")
        p2 = cleaned_data.get("player2")
        winner = cleaned_data.get("winner")
        p1_confirm = cleaned_data.get("player1_confirm")
        p2_confirm = cleaned_data.get("player2_confirm")

        # Existing validation
        if p1 == p2:
            raise forms.ValidationError("Player 1 and Player 2 cannot be the same.")
        if winner not in [p1, p2]:
            raise forms.ValidationError("Winner must be either Player 1 or Player 2.")

        # New validation
        if not p1_confirm or not p2_confirm:
            raise forms.ValidationError("Both players must confirm the match before submission.")

        return cleaned_data

