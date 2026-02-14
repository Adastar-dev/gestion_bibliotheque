from django.contrib import admin
from .models import Livre, Emprunt

@admin.register(Livre)
class LivreAdmin(admin.ModelAdmin):
    list_display = ('titre', 'auteur', 'isbn', 'date_ajout', 'est_disponible')
    list_filter = ('auteur', 'date_ajout')
    search_fields = ('titre', 'auteur', 'isbn')
    ordering = ('-date_ajout',)

@admin.register(Emprunt)
class EmpruntAdmin(admin.ModelAdmin):
    list_display = ('livre', 'emprunteur', 'date_emprunt', 'date_retour', 'est_en_cours')
    list_filter = ('date_emprunt', 'date_retour')
    search_fields = ('livre__titre', 'emprunteur')
    ordering = ('-date_emprunt',)