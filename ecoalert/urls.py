from django.contrib import admin
from django.urls import path, include
from alerts import views as alert_views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', alert_views.home_choice, name='home'),

    path('register/citizen/', alert_views.CitizenSignUpView.as_view(), name='citizen_register'),
    path('register/agent/', alert_views.AgentSignUpView.as_view(), name='agent_register'),

    path('login/', alert_views.login_view, name='login'),
    path('dashboard/', alert_views.dashboard_view, name='dashboard'),
    path('logout/', alert_views.logout_view, name='logout'),
    path('alert/new/', alert_views.new_alert, name='new_alert'),
    path('alerts/', alert_views.alerts_list, name='alerts_list'),
    path('map/', alert_views.carte_view, name='map'),

    # ✅ Inclusion des URLs de l'app reclamations
    path('reclamations/', include('reclamations.urls')),
]
