from django.shortcuts import render, redirect, get_object_or_404
from django.core.paginator import Paginator
from django.contrib import messages
from .models import Livre, Emprunt
from .forms import LivreForm, EmpruntForm



def liste_livres(request):
    livres_list = Livre.objects.all()

    paginator = Paginator(livres_list, 5)  # 5 livres par page
    page_number = request.GET.get('page')
    livres = paginator.get_page(page_number)

    nombre_disponibles = Livre.nombre_livres_disponibles()
    auteur_top = Livre.auteur_avec_plus_de_livres()

    context = {
        'livres': livres,
        'nombre_disponibles': nombre_disponibles,
        'auteur_top': auteur_top,
    }
    return render(request, 'bibliotheque/livre_liste.html', context)


def ajouter_livre(request):
    if request.method == 'POST':
        form = LivreForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Livre ajouté avec succès!')
            return redirect('liste_livres')
    else:
        form = LivreForm()

    return render(request, 'bibliotheque/livre_form.html', {'form': form, 'action': 'Ajouter'})


def modifier_livre(request, pk):
    livre = get_object_or_404(Livre, pk=pk)

    if request.method == 'POST':
        form = LivreForm(request.POST, instance=livre)
        if form.is_valid():
            form.save()
            messages.success(request, 'Livre modifié avec succès!')
            return redirect('liste_livres')
    else:
        form = LivreForm(instance=livre)

    return render(request, 'bibliotheque/livre_form.html', {'form': form, 'action': 'Modifier'})


def supprimer_livre(request, pk):
    livre = get_object_or_404(Livre, pk=pk)

    if request.method == 'POST':
        livre.delete()
        messages.success(request, 'Livre supprimé avec succès!')
        return redirect('liste_livres')

    return render(request, 'bibliotheque/livre_confirm_delete.html', {'livre': livre})


def detail_livre(request, pk):
    livre = get_object_or_404(Livre, pk=pk)
    emprunts = livre.emprunt_set.all()

    context = {
        'livre': livre,
        'emprunts': emprunts,
    }
    return render(request, 'bibliotheque/livre_detail.html', context)



def liste_emprunts(request):
    emprunts_list = Emprunt.objects.all()

    # Pagination
    paginator = Paginator(emprunts_list, 10)  # 10 emprunts par page
    page_number = request.GET.get('page')
    emprunts = paginator.get_page(page_number)

    return render(request, 'bibliotheque/emprunt_liste.html', {'emprunts': emprunts})


def ajouter_emprunt(request):
    """Ajoute un nouvel emprunt"""
    if request.method == 'POST':
        form = EmpruntForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Emprunt enregistré avec succès!')
            return redirect('liste_emprunts')
    else:
        form = EmpruntForm()

    return render(request, 'bibliotheque/emprunt_form.html', {'form': form, 'action': 'Ajouter'})


def modifier_emprunt(request, pk):
    emprunt = get_object_or_404(Emprunt, pk=pk)

    if request.method == 'POST':
        form = EmpruntForm(request.POST, instance=emprunt)
        if form.is_valid():
            form.save()
            messages.success(request, 'Emprunt modifié avec succès!')
            return redirect('liste_emprunts')
    else:
        form = EmpruntForm(instance=emprunt)

    return render(request, 'bibliotheque/emprunt_form.html', {'form': form, 'action': 'Modifier'})


def supprimer_emprunt(request, pk):
    """Supprime un emprunt"""
    emprunt = get_object_or_404(Emprunt, pk=pk)

    if request.method == 'POST':
        emprunt.delete()
        messages.success(request, 'Emprunt supprimé avec succès!')
        return redirect('liste_emprunts')

    return render(request, 'bibliotheque/emprunt_confirm_delete.html', {'emprunt': emprunt})


def retourner_livre(request, pk):
    """Marque un livre comme retourné"""
    emprunt = get_object_or_404(Emprunt, pk=pk)

    if request.method == 'POST':
        from django.utils import timezone
        emprunt.date_retour = timezone.now().date()
        emprunt.save()
        messages.success(request, 'Livre retourné avec succès!')
        return redirect('liste_emprunts')

    return render(request, 'bibliotheque/emprunt_retour.html', {'emprunt': emprunt})



def accueil(request):
    """Page d'accueil avec statistiques"""
    total_livres = Livre.objects.count()
    nombre_disponibles = Livre.nombre_livres_disponibles()
    emprunts_en_cours = Emprunt.objects.filter(date_retour__isnull=True).count()
    auteur_top = Livre.auteur_avec_plus_de_livres()

    context = {
        'total_livres': total_livres,
        'nombre_disponibles': nombre_disponibles,
        'emprunts_en_cours': emprunts_en_cours,
        'auteur_top': auteur_top,
    }
    return render(request, 'bibliotheque/accueil.html', context)