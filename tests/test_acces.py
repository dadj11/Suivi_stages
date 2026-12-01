from django.contrib.auth.models import User
from datetime import date
from stages.models import (
    Entreprise, Competence, Etudiant, 
    TuteurEntreprise, EnseignantReferent, 
    Offre, Stage, Candidature
)
from django.urls import reverse
import pytest

@pytest.fixture
def etudiant(db):
    user, _ = User.objects.get_or_create(username='IFNTI-2025-001', defaults={
        'email': 'yyyyy@ifnti.tg',
        'password': 'etudiant2027'
    })
    return Etudiant.objects.get_or_create(
    matricule='IFNTI-2025-001',
    user=user,
    defaults={
        'nom': 'DADJA',
        'prenom': 'Godwin',
        'sexe': 'M',
        'date_naissance': date(2003, 5, 12),
        'email': 'godwin.dadja@ifnti.tg',
        'promotion': '2026'
    }
    
)[0]
@pytest.fixture
def offre(db):
    ent1, _ = Entreprise.objects.get_or_create(nom="Togo Telecom", defaults={'ville': 'Lomé'})
    return Offre.objects.get_or_create(
    titre='Développeur Backend Django',
    entreprise=ent1,
    defaults={'description': 'Mise en place d\'API REST.', 'nb_places': 2}
)[0]







def test_anonyme_renvoye_a_la_connexion(client,offre,etudiant):
    response = client.post(reverse("stages:candidate", args=[etudiant.pk, offre.pk]))
    assert response.status_code == 302
    assert response.header["Location"] == reverse("login")
    assert not etudiant.candidatures.exists()