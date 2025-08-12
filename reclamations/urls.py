from django.urls import path
from . import views

urlpatterns = [
    path('', views.liste_reclamations, name='liste_reclamations'),
    path('reclamation/<int:id>/', views.detail_reclamation, name='detail_reclamation'),
    path('statistiques/', views.statistiques, name='statistiques'),
]
