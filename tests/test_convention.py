
from datetime import date

import pytest
from django.contrib.auth import get_user_model, models, models

from stages.models import (
    Convention,
    EnseignantReferent,
    Entreprise,
    Etudiant,
    Stage,
    TuteurEntreprise,
)


@pytest.fixture
def convention_factory(db, monkeypatch):
    user_model = get_user_model()

    entreprise = Entreprise.objects.create(
        nom="Entreprise de test",
        ville="Lome",
        contact="entreprise@example.com",
    )

    etudiant = Etudiant.objects.create(
        matricule="ETU-001",
        promotion="2027",
        user=user_model.objects.create_user(username="etudiant"),
        nom="Doe",
        prenom="Jane",
        date_naissance=date(2000, 1, 1),
        email="etudiant@example.com",
    )

    tuteur = TuteurEntreprise.objects.create(
        entreprise=entreprise,
        user=user_model.objects.create_user(username="tuteur"),
        nom="Test",
        prenom="Tuteur",
        date_naissance=date(1980, 1, 1),
        email="tuteur@example.com",
    )

    enseignant = EnseignantReferent.objects.create(
        user=user_model.objects.create_user(username="enseignant"),
        nom="Test",
        prenom="Enseignant",
        date_naissance=date(1980, 1, 1),
        email="enseignant@example.com",
    )

    stage_counter = 0

    def create_convention(year, sign=True):
        nonlocal stage_counter
        stage_counter += 1

        # Simuler la date actuelle
 

        monkeypatch.setattr(
         models.timezone,
        "localdate",
         lambda: date(year, 1, 1))

        stage = Stage.objects.create(
            sujet=f"Stage {stage_counter}",
            description="Stage de test",
            date_debut=date(year, 1, 1),
            date_fin=date(year, 6, 30),
            entreprise=entreprise,
            tuteur_entreprise=tuteur,
            enseignant_referent=enseignant,
            etudiant=etudiant,
        )

        # Création sans date ni numéro
        convention = Convention.objects.create(
            etudiant=etudiant,
            entreprise=entreprise,
            tuteur_entreprise=tuteur,
            enseignant_referent=enseignant,
            stage=stage,
        )

        # Simuler les trois signatures
        if sign:
            convention.etudiant_a_signe = True
            convention.save()

            convention.tuteur_entreprise_a_signe = True
            convention.save()

            convention.enseignant_referent_a_signe = True
            convention.save()

        return convention

    return create_convention


def test_convention_sans_signature(convention_factory):
    convention = convention_factory(2027, sign=False)

    assert convention.numero is not None
    assert convention.date_signature is None


def test_premiere_convention_de_2027(convention_factory):
    convention = convention_factory(2027)

    assert convention.numero == "CONV-2027-001"
    assert convention.date_signature == date(2027, 1, 1)


def test_deuxieme_convention_de_2027(convention_factory):
    convention_factory(2027)

    convention = convention_factory(2027)

    assert convention.numero == "CONV-2027-002"


def test_numerotation_repart_a_un_pour_une_nouvelle_annee(
    convention_factory,
):
    convention_factory(2027)

    convention = convention_factory(2028)

    assert convention.numero == "CONV-2028-001"


def test_numero_genere_uniquement_apres_les_trois_signatures(
    convention_factory,
):
    convention = convention_factory(2027, sign=False)

    # Première signature
    convention.etudiant_a_signe = True
    convention.save()

    assert convention.numero is not None
    assert convention.date_signature is None

    # Deuxième signature
    convention.tuteur_entreprise_a_signe = True
    convention.save()

    assert convention.numero is not None
    assert convention.date_signature is None

    # Troisième signature
    convention.enseignant_referent_a_signe = True
    convention.save()

    
    assert convention.date_signature == date(2027, 1, 1)


def test_reenregistrer_une_convention_conserve_son_numero(
    convention_factory,
):
    convention = convention_factory(2027)
    numero = convention.numero

    convention.save()

    assert convention.numero == numero


def test_modifier_la_date_ne_modifie_pas_le_numero(
    convention_factory,
):
    convention = convention_factory(2027)
    numero = convention.numero

    convention.date_signature = date(2028, 1, 1)
    convention.save()

    assert convention.numero == numero


def test_la_suppression_d_un_numero_ne_le_reutilise_pas(
    convention_factory,
):
    conventions = [
        convention_factory(2027)
        for _ in range(5)
    ]

    conventions[2].delete()

    convention = convention_factory(2027)

    assert convention.numero == "CONV-2027-006"
