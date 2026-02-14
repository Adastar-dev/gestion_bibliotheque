from django.urls import path
from . import views

urlpatterns = [
    # Accueil
    path('', views.accueil, name='accueil'),

    # URLs pour les livres
    path('livres/', views.liste_livres, name='liste_livres'),
    path('livres/ajouter/', views.ajouter_livre, name='ajouter_livre'),
    path('livres/<int:pk>/', views.detail_livre, name='detail_livre'),
    path('livres/<int:pk>/modifier/', views.modifier_livre, name='modifier_livre'),
    path('livres/<int:pk>/supprimer/', views.supprimer_livre, name='supprimer_livre'),

    # URLs pour les emprunts
    path('emprunts/', views.liste_emprunts, name='liste_emprunts'),
    path('emprunts/ajouter/', views.ajouter_emprunt, name='ajouter_emprunt'),
    path('emprunts/<int:pk>/modifier/', views.modifier_emprunt, name='modifier_emprunt'),
    path('emprunts/<int:pk>/supprimer/', views.supprimer_emprunt, name='supprimer_emprunt'),
    path('emprunts/<int:pk>/retourner/', views.retourner_livre, name='retourner_livre'),
]