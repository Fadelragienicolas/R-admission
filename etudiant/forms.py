
from django import forms
from .models import *

# Formulaire pour UFR
class UFRForm(forms.ModelForm):
    class Meta:
        model = UFR
        fields = ['nom', 'description']
        widgets = {
            'nom': forms.TextInput(attrs={'class': 'form-control'}),
            'description': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
        }

# Formulaire pour Année Académique
class AnneeAcademiqueForm(forms.ModelForm):
    class Meta:
        model = AnneeAcademique
        fields = ['annee_academique']
        widgets = {
            'annee_academique': forms.TextInput(attrs={'class': 'form-control'}),
        }

# Formulaire pour Filiere
class FiliereForm(forms.ModelForm):
    class Meta:
        model = Filiere
        fields = ['nom', 'description', 'ufr', 'annee_academique']
        widgets = {
            'nom': forms.TextInput(attrs={'class': 'form-control'}),
            'description': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
            'ufr': forms.Select(attrs={'class': 'form-control'}),
            'annee_academique': forms.Select(attrs={'class': 'form-control'}),
        }


# Formulaire pour chambre
class ChambreForm(forms.ModelForm):
    class Meta:
        model = Chambre
        fields = ['numero', 'cite', 'capacite']
        widgets = {
            'numero': forms.TextInput(attrs={'class': 'form-control'}),
            'cite': forms.Select(attrs={'class': 'form-control'}),
            'capacite': forms.NumberInput(attrs={'class': 'form-control'}),            
        }

# Formulaire pour Etudiant
class EtudiantForm(forms.ModelForm):
    class Meta:
        model = Etudiant
        fields = [
            'photo_identite', 'nom', 'prenoms', 'date_naissance',
            'sexe', 'telephone', 'numero_urgence', 'filiere',
            'niveau', 'resident','chambre','actif'
        ]
        widgets = {
            'photo_identite': forms.ClearableFileInput(attrs={'class': 'form-control'}),
            'nom': forms.TextInput(attrs={'class': 'form-control'}),
            'prenoms': forms.TextInput(attrs={'class': 'form-control'}),
            'date_naissance': forms.DateInput(attrs={'type': 'date', 'class': 'form-control'}),
            'sexe': forms.Select(attrs={'class': 'form-control'}),
            'telephone': forms.TextInput(attrs={'class': 'form-control'}),
            'numero_urgence': forms.TextInput(attrs={'class': 'form-control'}),
            'filiere': forms.Select(attrs={'class': 'form-control'}),
            'niveau': forms.Select(attrs={'class': 'form-control'}),
            'resident': forms.Select(attrs={'class': 'form-control'}),
            'chambre': forms.Select(attrs={'class': 'form-control'}),
            'actif': forms.CheckboxInput(attrs={'class': 'form-select'}),
        }