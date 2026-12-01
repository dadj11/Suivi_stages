from django.urls import path

from .views.entreprise import detail_entreprise, liste_entreprises
from .views.offre import detail_offre, liste_offres,publier_offre
from .views.candidature import candidater,liste_candidtures,change_status
app_name="stages"
urlpatterns = [
    path("", liste_offres, name="liste_offres"),
    path("offres/<int:pk>/", detail_offre, name="detail_offre"),
    path("entreprises/", liste_entreprises, name="liste_entreprises"),
    path("entreprises/<int:pk>/", detail_entreprise, name="detail_entreprise"),
    path("offres/publier/<int:entreprise_pk>/",publier_offre,name="publier_offre"),
    path("candidatures/<int:etudiant_pk>/<int:offre_pk>/",candidater,name="candidate"),
    path("candidatures/",liste_candidtures,name="liste_candidatures"),
    path("candidatures/status/<int:candidature_pk>/",change_status,name="changer_status")
    
]
