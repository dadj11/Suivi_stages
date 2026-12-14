from django.db import models
from .personne import Personne
from .entreprise import Entreprise
from django.conf import settings

class TuteurEntreprise(Personne):
  entreprise = models.ForeignKey(Entreprise, on_delete=models.PROTECT, related_name='tuteurs')
  user = models.OneToOneField(settings.AUTH_USER_MODEL, on_delete=models.PROTECT,null=False)
  def __str__(self):
        return f"Tuteur : {self.prenom} {self.nom}"