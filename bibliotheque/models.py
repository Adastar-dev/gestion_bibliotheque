from django.db import models
from django.core.validators import MinValueValidator
from django.db.models import Count


class Livre(models.Model):
    titre = models.CharField(max_length=200, verbose_name="Titre")
    auteur = models.CharField(max_length=200, verbose_name="Auteur")
    isbn = models.CharField(max_length=13, unique=True, verbose_name="ISBN")
    date_ajout = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = "Livre"
        verbose_name_plural = "Livres"
        ordering = ['-date_ajout']

    def __str__(self):
        return f"{self.titre} - {self.auteur}"

    def est_disponible(self):
        """Vérifie si le livre est disponible (pas emprunté ou retourné)"""
        return not self.emprunt_set.filter(date_retour__isnull=True).exists()

    @staticmethod
    def nombre_livres_disponibles():
        """Retourne le nombre total de livres disponibles"""
        from django.db.models import Q
        livres_empruntes = Emprunt.objects.filter(date_retour__isnull=True).values_list('livre_id', flat=True)
        return Livre.objects.exclude(id__in=livres_empruntes).count()

    @staticmethod
    def auteur_avec_plus_de_livres():
        """Retourne l'auteur qui a publié le plus de livres"""
        return Livre.objects.values('auteur').annotate(
            nombre_livres=Count('id')
        ).order_by('-nombre_livres').first()


class Emprunt(models.Model):
    livre = models.ForeignKey(Livre, on_delete=models.CASCADE, verbose_name="Livre")
    date_emprunt = models.DateField(verbose_name="Date d'emprunt")
    date_retour = models.DateField(null=True, blank=True, verbose_name="Date de retour")
    emprunteur = models.CharField(max_length=200, verbose_name="Nom de l'emprunteur")

    class Meta:
        verbose_name = "Emprunt"
        verbose_name_plural = "Emprunts"
        ordering = ['-date_emprunt']

    def __str__(self):
        statut = "En cours" if not self.date_retour else f"Retourné le {self.date_retour}"
        return f"{self.livre.titre} - {self.emprunteur} ({statut})"

    def est_en_cours(self):
        """Vérifie si l'emprunt est toujours en cours"""
        return self.date_retour is None