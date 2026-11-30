from rest_framework import viewsets
from .models import Auteur, Livre, Emprunt
from .serializers import AuteurSerializer, LivreSerializer, EmpruntSerializer
from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required, permission_required
from django.urls import reverse


class AuteurViewSet(viewsets.ModelViewSet):
    queryset = Auteur.objects.all()
    serializer_class = AuteurSerializer


class LivreViewSet(viewsets.ModelViewSet):
    queryset = Livre.objects.all()
    serializer_class = LivreSerializer


class EmpruntViewSet(viewsets.ModelViewSet):
    queryset = Emprunt.objects.all()
    serializer_class = EmpruntSerializer


def accueil(request):
    nb_visites = request.session.get('visites', 0) + 1
    request.session['visites'] = nb_visites
    return render(request, 'accueil.html', {'visites': nb_visites})

@login_required(login_url='comptes:login')
def ajouter_livre(request):
    # Placeholder for adding book
    return render(request, 'ajouter_livre.html')

# ============================================
# AUTEUR (Vues fonctionnelles)
# ============================================
def liste_auteurs(request):
    auteurs = Auteur.objects.all()
    return render(request, 'bib/auteurs.html', {'auteurs': auteurs})

@login_required(login_url='comptes:login')
@permission_required('gestion.add_auteur', raise_exception=True)
def creer_auteur(request):
    if request.method == 'POST':
        nom = request.POST.get('nom')
        prenom = request.POST.get('prenom')
        nationalite = request.POST.get('nationalite')
        date_naissance = request.POST.get('date_naissance')
        Auteur.objects.create(nom=nom, prenom=prenom, nationalite=nationalite, date_naissance=date_naissance)
        return redirect('liste_auteurs')
    return render(request, 'bib/creer_auteur.html')

def detail_auteur(request, id):
    auteur = get_object_or_404(Auteur, id=id)
    return render(request, 'bib/detail_auteur.html', {'auteur': auteur})

@login_required(login_url='comptes:login')
@permission_required('gestion.change_auteur', raise_exception=True)
def modifier_auteur(request, id):
    auteur = get_object_or_404(Auteur, id=id)
    if request.method == 'POST':
        auteur.nom = request.POST.get('nom')
        auteur.prenom = request.POST.get('prenom')
        auteur.nationalite = request.POST.get('nationalite')
        auteur.date_naissance = request.POST.get('date_naissance')
        auteur.save()
        return redirect('liste_auteurs')
    return render(request, 'bib/modifier_auteur.html', {'auteur': auteur})

@login_required(login_url='comptes:login')
@permission_required('gestion.delete_auteur', raise_exception=True)
def supprimer_auteur(request, id):
    auteur = get_object_or_404(Auteur, id=id)
    if request.method == 'POST':
        auteur.delete()
        return redirect('liste_auteurs')
    return render(request, 'bib/supprimer_auteur.html', {'auteur': auteur})

# ============================================
# LIVRE (Vues basées sur des classes)
# ============================================
from django.views.generic import ListView, DetailView

class ListeLivresView(ListView):
    model = Livre
    template_name = 'bib/livres.html'
    context_object_name = 'livres'

class DetailLivreView(DetailView):
    model = Livre
    template_name = 'bib/detail_livre.html'
    context_object_name = 'livre'

@login_required(login_url='comptes:login')
@permission_required('gestion.add_livre', raise_exception=True)
def creer_livre(request):
    if request.method == 'POST':
        titre = request.POST.get('titre')
        auteur_id = request.POST.get('auteur')
        isbn = request.POST.get('isbn')
        date_publication = request.POST.get('date_publication')
        auteur = get_object_or_404(Auteur, id=auteur_id)
        Livre.objects.create(titre=titre, auteur=auteur, isbn=isbn, date_publication=date_publication)
        return redirect('liste_livres')
    auteurs = Auteur.objects.all()
    return render(request, 'bib/creer_livre.html', {'auteurs': auteurs})

@login_required(login_url='comptes:login')
@permission_required('gestion.change_livre', raise_exception=True)
def modifier_livre(request, pk):
    livre = get_object_or_404(Livre, pk=pk)
    if request.method == 'POST':
        livre.titre = request.POST.get('titre')
        auteur_id = request.POST.get('auteur')
        livre.isbn = request.POST.get('isbn')
        livre.date_publication = request.POST.get('date_publication')
        livre.auteur = get_object_or_404(Auteur, id=auteur_id)
        livre.save()
        return redirect('liste_livres')
    auteurs = Auteur.objects.all()
    return render(request, 'bib/modifier_livre.html', {'livre': livre, 'auteurs': auteurs})

@login_required(login_url='comptes:login')
@permission_required('gestion.delete_livre', raise_exception=True)
def supprimer_livre(request, pk):
    livre = get_object_or_404(Livre, pk=pk)
    if request.method == 'POST':
        livre.delete()
        return redirect('liste_livres')
    return render(request, 'bib/supprimer_livre.html', {'livre': livre})

# ============================================
# EMPRUNT (Vues fonctionnelles - EXERCICE 1)
# ============================================
def liste_emprunts(request):
    emprunts = Emprunt.objects.all()
    return render(request, 'bib/emprunts.html', {'emprunts': emprunts})

@login_required(login_url='comptes:login')
@permission_required('gestion.add_emprunt', raise_exception=True)
def creer_emprunt(request):
    if request.method == 'POST':
        livre_id = request.POST.get('livre')
        nom_lecteur = request.POST.get('nom_lecteur')
        date_emprunt = request.POST.get('date_emprunt')
        livre = get_object_or_404(Livre, id=livre_id)
        Emprunt.objects.create(livre=livre, nom_lecteur=nom_lecteur, date_emprunt=date_emprunt)
        return redirect('liste_emprunts')
    livres = Livre.objects.all()
    return render(request, 'bib/creer_emprunt.html', {'livres': livres})

def detail_emprunt(request, id):
    emprunt = get_object_or_404(Emprunt, id=id)
    return render(request, 'bib/detail_emprunt.html', {'emprunt': emprunt})

@login_required(login_url='comptes:login')
@permission_required('gestion.change_emprunt', raise_exception=True)
def retourner_emprunt(request, id):
    emprunt = get_object_or_404(Emprunt, id=id)
    if request.method == 'POST':
        emprunt.date_retour = request.POST.get('date_retour')
        emprunt.save()
        return redirect('liste_emprunts')
    return render(request, 'bib/retourner_emprunt.html', {'emprunt': emprunt})

@login_required(login_url='comptes:login')
@permission_required('gestion.delete_emprunt', raise_exception=True)
def supprimer_emprunt(request, id):
    emprunt = get_object_or_404(Emprunt, id=id)
    if request.method == 'POST':
        emprunt.delete()
        return redirect('liste_emprunts')
    return render(request, 'bib/supprimer_emprunt.html', {'emprunt': emprunt})

# ============================================
# ROUTES SUPPLEMENTAIRES (EXERCICE 3)
# ============================================
def livres_par_auteur(request, auteur_id):
    auteur = get_object_or_404(Auteur, id=auteur_id)
    livres = Livre.objects.filter(auteur=auteur)
    return render(request, 'bib/livres_par_auteur.html', {'auteur': auteur, 'livres': livres})

def emprunts_par_utilisateur(request, nom):
    emprunts = Emprunt.objects.filter(nom_lecteur=nom)
    return render(request, 'bib/emprunts_par_utilisateur.html', {'nom': nom, 'emprunts': emprunts})