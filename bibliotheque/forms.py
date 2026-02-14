from django import forms
from .models import Livre, Emprunt
from django.core.exceptions import ValidationError


class LivreForm(forms.ModelForm):
    class Meta:
        model = Livre
        fields = ['titre', 'auteur', 'isbn']
        widgets = {
            'titre': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Titre du livre'}),
            'auteur': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Nom de l\'auteur'}),
            'isbn': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'ISBN (13 chiffres)'}),
        }

    def clean_isbn(self):
        isbn = self.cleaned_data.get('isbn')
        if not isbn.isdigit():
            raise ValidationError("L'ISBN doit contenir uniquement des chiffres.")
        if len(isbn) != 13:
            raise ValidationError("L'ISBN doit contenir exactement 13 chiffres.")
        return isbn


class EmpruntForm(forms.ModelForm):
    class Meta:
        model = Emprunt
        fields = ['livre', 'emprunteur', 'date_emprunt', 'date_retour']
        widgets = {
            'livre': forms.Select(attrs={'class': 'form-control'}),
            'emprunteur': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Nom de l\'emprunteur'}),
            'date_emprunt': forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}),
            'date_retour': forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        if not self.instance.pk:
            livres_empruntes = Emprunt.objects.filter(date_retour__isnull=True).values_list('livre_id', flat=True)
            self.fields['livre'].queryset = Livre.objects.exclude(id__in=livres_empruntes)
            self.fields['date_retour'].required = False

    def clean(self):
        cleaned_data = super().clean()
        date_emprunt = cleaned_data.get('date_emprunt')
        date_retour = cleaned_data.get('date_retour')

        if date_retour and date_emprunt and date_retour < date_emprunt:
            raise ValidationError("La date de retour ne peut pas être antérieure à la date d'emprunt.")

        return cleaned_data