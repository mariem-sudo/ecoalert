from django.db import models
from django.contrib.auth.models import User

class AgentProfile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    municipalite = models.CharField(max_length=100)
    
    def __str__(self):
        return f"{self.user.username} - {self.municipalite}"

from django.db import models
from django.contrib.auth.models import User

# ✅ Liste des choix pour la catégorie (à ajouter avant la classe)
CATEGORIES = [
    ('air', 'Pollution de l’air'),
    ('eau', 'Pollution de l’eau'),
    ('sol', 'Pollution du sol'),
    ('bruit', 'Pollution sonore'),
]

STATUT_CHOICES = [
    ('en_attente', 'En attente'),
    ('en_cours', 'En cours'),
    ('resolu', 'Résolu'),
]

class Signalement(models.Model):
    titre = models.CharField(max_length=200)
    description = models.TextField()
    categorie = models.CharField(max_length=20, choices=CATEGORIES)
    latitude = models.FloatField(null=True, blank=True)
    longitude = models.FloatField(null=True, blank=True)
    statut = models.CharField(max_length=50, choices=STATUT_CHOICES, default='en_attente')
    date_signalement = models.DateTimeField(auto_now_add=True)
    user = models.ForeignKey(User, on_delete=models.CASCADE)

    def __str__(self):
        return self.titre
