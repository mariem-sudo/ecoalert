from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import get_user_model
from .models import Signalement, AgentProfile

User = get_user_model()  # Définition globale

# Formulaire de base
class SignUpForm(UserCreationForm):
    email = forms.EmailField(required=True)
    municipalite = forms.CharField(max_length=100, required=False)

    class Meta:
        model = User
        fields = ['username', 'email', 'password1', 'password2']

# Formulaire pour inscription citoyen
class CitizenSignUpForm(SignUpForm):
    pass

# Formulaire pour inscription agent
class AgentSignUpForm(UserCreationForm):
    municipalite = forms.CharField(max_length=100, required=True)

    class Meta:
        model = User  # Utilisation cohérente
        fields = ['username', 'password1', 'password2', 'municipalite']

# Formulaire pour créer un signalement
class SignalementForm(forms.ModelForm):
    class Meta:
        model = Signalement
        fields = ['titre', 'description', 'categorie', 'latitude', 'longitude']
        widgets = {
            'description': forms.Textarea(attrs={'rows': 4, 'class': 'form-control'}),
            'categorie': forms.Select(attrs={'class': 'form-select'}),
            'titre': forms.TextInput(attrs={'class': 'form-control'}),
            'latitude': forms.NumberInput(attrs={'class': 'form-control', 'step': '0.000001'}),
            'longitude': forms.NumberInput(attrs={'class': 'form-control', 'step': '0.000001'}),
        }
        labels = {
            'titre': 'Titre du problème',
            'description': 'Description détaillée',
            'categorie': 'Type de problème',
        }