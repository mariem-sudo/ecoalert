from django.urls import path, include
from django.contrib import admin
from alerts import views as alert_views

urlpatterns = [
    path('home/', alert_views.home_choice, name='home'),



    # Administration
    path('admin/', admin.site.urls),
    
    
  
    
    # Authentification
    path('login/', alert_views.login_view, name='login'),
    path('logout/', alert_views.logout_view, name='logout'),
    
    # Inscriptions séparées et claires
    path('register/citizen/', alert_views.CitizenSignUpView.as_view(), name='citizen_register'),
    path('register/agent/', alert_views.AgentSignUpView.as_view(), name='agent_register'),
    
    # Tableau de bord et fonctionnalités
    path('dashboard/', alert_views.dashboard_view, name='dashboard'),
    
    # Gestion des alertes
    path('alerts/', include([
        path('', alert_views.alerts_list, name='alerts_list'),
        path('new/', alert_views.new_alert, name='new_alert'),
    ])),
    
    # Carte interactive
    path('map/', alert_views.carte_view, name='map'),
    
    # Réclamations
    path('complaints/', include('reclamations.urls', namespace='complaints')),
]