from django.conf import settings
from django.conf.urls.static import static
from django.urls import path
from . import views

urlpatterns = [
    path('', views.Presentation_app, name= 'presentation_app'),
    path('tableau_de_bord/', views.tableau_de_bord, name= 'accueil'),
    path('annee_academique/', views.Annee_academique, name='annee_academique'),
    path('statistique/', views.Statistique, name='statistique'),
    #LISTE
    path('liste_ufr/', views.Liste_ufr, name='liste_ufr'),
    path('liste_filiere/', views.Liste_filiere, name='liste_filiere'),
    path('liste_etudiant/', views.Liste_etudiant, name='liste_etudiant'),
    path('liste_chambre/', views.Liste_chambre, name='liste_chambre'),
    #AJOUT
    path('ajout_chambre/', views.Ajout_chambre, name='ajout_chambre'),
    path('ajout_ufr/', views.Ajout_ufr, name='ajout_ufr'),
    path('ajout_etudiant/', views.Ajout_etudiant, name='ajout_etudiant'),
    path('ajout_filiere/', views.Ajout_filiere, name='ajout_filiere'),
    #MODIFIER
    path('modifier_ufr/<int:id>/', views.Modifier_ufr, name='modifier_ufr'),
    path('modifier_etudiant/<int:id>/', views.Modifier_etudiant, name='modifier_etudiant'),
    path('modifier_filiere/<int:id>/', views.Modifier_filiere, name='modifier_filiere'),
    path('modifier_annee/<int:id>/', views.Modifier_annee, name='modifier_annee'),
    path('modifier_chambre/<int:id>/', views.Modifier_chambre, name='modifier_chambre'),
    #fichier a telecharger excel et pdf
    path('etudiants/pdf/', views.export_pdf, name='export_pdf'),
    path('etudiants/excel/', views.export_excel, name='export_excel'),
    #suppression
    path('etudiant/supprimer/<int:id>/', views.supprimer_etudiant, name='supprimer_etudiant'),

] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)