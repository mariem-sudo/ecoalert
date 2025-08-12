from django.shortcuts import render, redirect
from django.contrib.auth import login, logout
from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth.decorators import login_required, user_passes_test
from django.views.generic import CreateView
from django.utils import timezone
from django.db.models import Count
from django.contrib import messages
from django.http import JsonResponse
from django.contrib.auth import get_user_model 

from .forms import CitizenSignUpForm, AgentSignUpForm, SignalementForm
from .models import Signalement, AgentProfile

def is_agent(user):
    """Vérifie si l'utilisateur est un agent"""
    return hasattr(user, 'agentprofile')


def home_choice(request):
    return render(request, 'alerts/home_choice.html')
def home_redirect(request):
    return redirect('home')  # et la vue 'home' doit afficher home_choice.html




def login_view(request):
    """Gestion de la connexion utilisateur"""
    if request.user.is_authenticated:
        return redirect('dashboard')
        
    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            messages.success(request, f"Bienvenue {user.username} !")
            next_url = request.GET.get('next', 'dashboard')
            return redirect(next_url)
        else:
            messages.error(request, "Identifiants incorrects. Veuillez réessayer.")
    else:
        form = AuthenticationForm()
    
    return render(request, 'alerts/login.html', {
        'form': form,
        'title': 'Connexion'
    })

def logout_view(request):
    """Gestion de la déconnexion"""
    logout(request)
    messages.info(request, "Vous avez été déconnecté avec succès.")
    return redirect('home')

class CitizenSignUpView(CreateView):
    """Inscription pour les citoyens"""
    form_class = CitizenSignUpForm
    template_name = 'alerts/citizen_signup.html' 
    success_url = '/dashboard/'
   


    def form_valid(self, form):
        response = super().form_valid(form)
        login(self.request, self.object)
        messages.success(self.request, "Inscription citoyen réussie !")
        return response

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['title'] = 'Inscription Citoyen'
        context['user_type'] = 'citoyen'
        return context


User = get_user_model()  # Définition cohérente

class AgentSignUpView(CreateView):
    model = User  # Utilisation du modèle User
    form_class = AgentSignUpForm
    template_name = 'alerts/agent_signup.html'
    success_url = '/dashboard/'

    def form_valid(self, form):
        user = form.save()
        AgentProfile.objects.create(
            user=user,
            municipalite=form.cleaned_data['municipalite']
        )
        login(self.request, user)
        messages.success(self.request, "Inscription agent réussie !")
        return redirect(self.get_success_url())

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['title'] = 'Inscription Agent'
        context['user_type'] = 'agent'
        return context
 

@login_required
@login_required
def dashboard_view(request):
    """Tableau de bord principal"""
    user_type = "Agent" if hasattr(request.user, 'agentprofile') else "Citoyen"
    
    signalements = Signalement.objects.all()
    
    if user_type == "Agent":
        statut_counts = signalements.values('statut').annotate(total=Count('id'))
        recent_signals = signalements.order_by('-date_signalement')[:5]
    else:
        statut_counts = signalements.filter(user=request.user).values('statut').annotate(total=Count('id'))
        recent_signals = signalements.filter(user=request.user).order_by('-date_signalement')[:5]

    context = {
        'statut_counts': statut_counts,
        'recent_signals': recent_signals,
        'user_type': user_type,  # Envoyez le type d'utilisateur au template
    }
    return render(request, 'alerts/dashboard.html', context)

@login_required
def alerts_list(request):
    """Liste des signalements de l'utilisateur"""
    alerts = Signalement.objects.filter(user=request.user).order_by('-date_signalement')
    return render(request, 'alerts/alerts_list.html', {'alerts': alerts})
@login_required
def new_alert(request):
    """Création d'un nouveau signalement"""
    if request.method == 'POST':
        form = SignalementForm(request.POST, request.FILES)
        if form.is_valid():
            alert = form.save(commit=False)
            alert.user = request.user  # 🔥 Important : lier le signalement à l'utilisateur
            alert.save()
            messages.success(request, "Signalement créé avec succès !")
            return redirect('alerts_list')
        else:
            messages.error(request, "Veuillez corriger les erreurs ci-dessous.")
    else:
        form = SignalementForm()
    
    return render(request, 'alerts/new_alert.html', {
        'form': form,
        'title': 'Nouveau Signalement'
    })


@login_required
def carte_view(request):
    """Carte interactive des signalements"""
    signals = Signalement.objects.all().values('id', 'titre', 'categorie', 'statut', 'latitude', 'longitude')
    return render(request, 'alerts/carte.html', {
        'signals': list(signals),
        'is_agent': is_agent(request.user)
    })

@login_required
@user_passes_test(is_agent)
def manage_alert(request, alert_id):
    """Gestion des signalements (pour agents seulement)"""
    alert = get_object_or_404(Signalement, id=alert_id)
    
    if request.method == 'POST':
        new_status = request.POST.get('status')
        if new_status in dict(Signalement.STATUT_CHOICES):
            alert.statut = new_status
            alert.save()
            messages.success(request, f"Statut mis à jour: {alert.get_statut_display()}")
        return redirect('dashboard')
    
    return render(request, 'alerts/manage_alert.html', {
        'alert': alert,
        'title': 'Gérer Signalement'
    })
    from django.shortcuts import redirect

