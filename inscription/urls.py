from django.urls import path
from . import views

urlpatterns = [
    path('recu/<int:candidat_id>/', views.recu_pdf, name='recu_pdf'),
    # ajoute d’autres URLs ici si tu veux (formulaire, liste, etc.)
]
