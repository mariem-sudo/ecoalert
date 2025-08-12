from django.db import models

class Reclamation(models.Model):
    STATUT_CHOICES = [
        ('en_attente', 'En attente'),
        ('acceptee', 'Acceptée'),
        ('refusee', 'Refusée'),
    ]
    TYPE_CHOICES = [
        ('eclairage', 'Éclairage public'),
        ('voirie', 'Voirie urbaine'),
        ('assainissement', 'Réseau d\'assainissement'),
        ('securite', 'Sécurité routière'),
    ]

    type = models.CharField(max_length=50, choices=TYPE_CHOICES)
    date = models.DateTimeField(auto_now_add=True)
    description = models.TextField()
    municipalite = models.CharField(max_length=100)
    created_by = models.CharField(max_length=100)
    statut = models.CharField(max_length=20, choices=STATUT_CHOICES, default='en_attente')

    def __str__(self):
        return f"{self.type} - {self.municipalite} - {self.statut}"
