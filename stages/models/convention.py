
from django.db import models, transaction
from django.utils import timezone


class Convention(models.Model):

    # Identification
    numero = models.CharField(
        max_length=50,
        unique=True,
        blank=True,
        null=True,
        editable=False,
    )

    date_signature = models.DateField(
        null=True,
        blank=True,
        editable=False,
    )

    # Relations
    etudiant = models.ForeignKey(
        'Etudiant',
        on_delete=models.PROTECT,
        related_name='conventions',
    )

    entreprise = models.ForeignKey(
        'Entreprise',
        on_delete=models.PROTECT,
        related_name='conventions',
    )

    tuteur_entreprise = models.ForeignKey(
        'TuteurEntreprise',
        on_delete=models.PROTECT,
        related_name='conventions',
    )

    enseignant_referent = models.ForeignKey(
        'EnseignantReferent',
        on_delete=models.PROTECT,
        related_name='conventions',
    )

    stage = models.OneToOneField(
        'Stage',
        on_delete=models.PROTECT,
        related_name='convention',
    )

    # Gestion des signatures
    etudiant_a_signe = models.BooleanField(default=False)
    tuteur_entreprise_a_signe = models.BooleanField(default=False)
    enseignant_referent_a_signe = models.BooleanField(default=False)

    class Meta:
        ordering = ['-date_signature', '-id']
        verbose_name = "Convention"
        verbose_name_plural = "Conventions"

    def __str__(self):
        return (
            f"Convention {self.numero or 'En attente'} - "
            f"{self.etudiant.nom} {self.etudiant.prenom}"
        )

    @property
    def toutes_les_signatures(self):
        return (
            self.etudiant_a_signe
            and self.tuteur_entreprise_a_signe
            and self.enseignant_referent_a_signe
        )

    def save(self, *args, **kwargs):
        with transaction.atomic():

            # Conserver le numéro initial après sa génération
            if not self._state.adding:
                existing_numero = (
                    type(self).objects.filter(pk=self.pk)
                    .values_list('numero', flat=True)
                    .first()
                )

                if existing_numero:
                    self.numero = existing_numero

            # Générer le numéro après les trois signatures
            if self.toutes_les_signatures:

                if not self.date_signature:
                    self.date_signature = timezone.localdate()

            if not self.numero:
                    prefix = f"CONV-{timezone.localdate().year}-"

                    numbers = type(self).objects.filter(
                        numero__startswith=prefix
                    ).values_list('numero', flat=True)

                    last_number = max(
                        (
                            int(numero[len(prefix):])
                            for numero in numbers
                            if numero[len(prefix):].isdigit()
                        ),
                        default=0,
                    )

                    self.numero = f"{prefix}{last_number + 1:03d}"

            super().save(*args, **kwargs)
