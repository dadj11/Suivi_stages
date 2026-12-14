from django.db import models
from django.core.exceptions import ValidationError

class Offre(models.Model):
    titre = models.CharField(max_length=150)
    description = models.TextField()
    date_debut = models.DateField(null=True, blank=True)
    date_fin = models.DateField(null=True, blank=True)
    nb_places = models.IntegerField()
    entreprise = models.ForeignKey(
        "Entreprise", on_delete=models.PROTECT, related_name="offres"
    )
    competences = models.ManyToManyField(
        "Competence", related_name="offres", blank=True
    )
    def clean(self):
        if self.date_debut and self.date_fin and self.date_debut >= self.date_fin:
            raise ValidationError(
                {"date_debut":"le l'offre doit avoire une date de debut inferieur a la date de fin ",
                 "date_fin":"le l'offre doit avoire une date de fin superieur a la date de debut"}
            )
     
    def __str__(self):
        return self.titre
