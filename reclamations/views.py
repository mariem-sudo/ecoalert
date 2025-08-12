from django.shortcuts import render, get_object_or_404, redirect
from .models import Reclamation

def detail_reclamation(request, id):
    reclamation = get_object_or_404(Reclamation, id=id)
    if request.method == 'POST':
        if 'approuver' in request.POST:
            reclamation.statut = 'acceptee'
        elif 'rejeter' in request.POST:
            reclamation.statut = 'refusee'
        reclamation.save()
        return redirect('liste_reclamations')
    return render(request, 'reclamations/detail.html', {'reclamation': reclamation})

def liste_reclamations(request):
    reclamations = Reclamation.objects.all().order_by('-date')
    return render(request, 'reclamations/liste.html', {'reclamations': reclamations})
def statistiques(request):
    from .models import Reclamation
    total = Reclamation.objects.count()
    accepte = Reclamation.objects.filter(statut='acceptee').count()
    refuse = Reclamation.objects.filter(statut='refusee').count()
    attente = Reclamation.objects.filter(statut='en_attente').count()

    return render(request, 'reclamations/statistiques.html', {
        'total': total,
        'accepte': accepte,
        'refuse': refuse,
        'attente': attente,
    })
