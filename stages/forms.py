from django import forms 
from .models import Offre,Candidature

class OffreForm(forms.ModelForm):
    template_name="stages/formulaires/formulaire.html"

    class Meta:
        model=Offre
        fields=["titre","description","date_debut","date_fin","nb_places","competences"]
        
class CandidatureForm(forms.ModelForm):
    class Meta:
        model=Candidature
        fields=["date_depot"]
        widgets={"date_depot":forms.SelectDateWidget()}