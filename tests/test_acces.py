
from django.contrib.auth.models import User,Group,Permission
from datetime import date

from django.views import defaults
from stages.models import (
    Entreprise, Competence, Etudiant, 
    TuteurEntreprise, EnseignantReferent, 
    Offre, Stage, Candidature
)
from django.urls import reverse
import pytest



    
@pytest.fixture
def groupe_etudiant():
            groupe, _ = Group.objects.get_or_create(name="etudiants")
            permission = Permission.objects.get(codename="add_candidature")
            groupe.permissions.add(permission)
            return groupe

@pytest.fixture
def etudiant(db,groupe_etudiant):
    user, _ = User.objects.get_or_create(username='IFNTI-2025-001', defaults={
        'email': 'yyyyy@ifnti.tg',
        'password': 'etudiant2027'
    })
    etudiant1=Etudiant.objects.get_or_create(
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
    groupe_etudiant.user_set.add(etudiant1.user)
    
    return etudiant1


@pytest.fixture
def entr1(db):
        return Entreprise.objects.get_or_create(nom="Togo Telecom", defaults={'ville': 'Lomé'})
@pytest.fixture
def offre(db,entr1):
    ent1, _ = entr1
    return Offre.objects.get_or_create(
    titre='Développeur Backend Django',
    entreprise=ent1,
    defaults={'description': 'Mise en place d\'API REST.', 'nb_places': 2}
)[0]
@pytest.fixture
def tuteur(db,entr1):
        ent1, _ = entr1
        user = User.objects.create_user(username='tuteur', password='tuteur2027')
        return TuteurEntreprise.objects.get_or_create(
    email='aklesso.tuteur@togotelecom.tg',
    user=user,
    defaults={
        'nom': 'AKLESSO',
        'prenom': 'Koffi',
        'sexe': 'M',
        'date_naissance': date(1985, 4, 12),
        'entreprise': ent1 
    }
)[0]
        
@pytest.fixture
def entr2(db):
        return Entreprise.objects.get_or_create(nom="Moov Africa", defaults={'ville': 'Lomé'})
@pytest.fixture
def tuteur_c(db,entr2):
        ent2, _ = entr2
        user = User.objects.create_user(username='tuteur_c', password='tuteur2027')
        return TuteurEntreprise.objects.get_or_create(
    email='aklesso.tuteur@moovafrica.tg',
    user=user,
    defaults={
        'nom': 'AKLESSO',
        'prenom': 'Koffi',
        'sexe': 'M',
        'date_naissance': date(1985, 4, 12),
        'entreprise': ent2
    }
)[0]




def test_anonyme_renvoye_a_la_connexion(client,offre,etudiant):
    response = client.post(reverse("stages:candidate", args=[ offre.pk]), data={'date_depot':"2004-02-02"})
    assert response.status_code == 302
    assert response.headers["Location"].startswith(reverse("login"))
    assert not etudiant.candidatures.exists()
    
def test_un_etudiant_candidate_en_son_propre_nom(client, db, etudiant, offre):
    client.force_login(etudiant.user)
    response = client.post(reverse("stages:candidate", args=[ offre.pk]), data={'date_depot':"2004-02-02"})
    assert Candidature.objects.get().etudiant == etudiant
    
    
def test_un_tuteur_entreprise_ne_peut_pas_candidater(client, db, offre, tuteur):
    client.force_login(tuteur.user)
    response = client.post(reverse("stages:candidate", args=[ offre.pk]), data={'date_depot':"2004-02-02"})
    assert response.status_code == 403
    
    
def test_un_tuteur_peut_approuver_une_candidature(client,tuteur,etudiant,offre):
    candidature=Candidature.objects.create(
        etudiant=etudiant,
        offre=offre,
        date_depot=date(2004, 2, 2),
    )
    client.force_login(tuteur.user)
    response=client.post(
        reverse("stages:changer_status", args=[candidature.pk]),
        {"status": "accepter"},
    )
    assert response.status_code==302
    candidature.refresh_from_db()
    assert candidature.statut=="ACCEPTER"
    
def test_un_tuteur_c_ne_peut_pas_approuver_une_candidature(client,tuteur_c,etudiant,offre):
    candidature=Candidature.objects.create(
        etudiant=etudiant,
        offre=offre,
        date_depot=date(2004, 2, 2),
    )
    client.force_login(tuteur_c.user)
    response=client.post(
        reverse("stages:changer_status", args=[candidature.pk]),
        {"status": "accepter"},
    )
    assert response.status_code==404

def test_inconnu_ne_peut_pas_modifier_candidature(client,etudiant,offre):
    candidature=Candidature.objects.create(
        etudiant=etudiant,
        offre=offre,
        date_depot=date(2004, 2, 2),
    )
    response=client.post(
        reverse("stages:changer_status", args=[candidature.pk]),
        {"status": "accepter"},
    )
    assert response.status_code==302
    assert response.headers["Location"].startswith(reverse("login"))
    candidature.refresh_from_db()
    assert candidature.statut=="EN ATTANTE"
def test_un_etudiant_conecter_ne_peut_pas_mmodifier_etat_candidature(client,etudiant,offre):
    candidature=Candidature.objects.create(
        etudiant=etudiant,
        offre=offre,
        date_depot=date(2004, 2, 2),
    )
    client.force_login(etudiant.user)
    response=client.post(
        reverse("stages:changer_status", args=[candidature.pk]),
        {"status": "accepter"},
    )
    assert response.status_code==403
    candidature.refresh_from_db()
    assert candidature.statut=="EN ATTANTE"
    
def test_seule_un_tuteur_peut_cree_une_offre_pour_son_entreprise(client,db,entr1,tuteur):
    entreprise, _ = entr1
    client.force_login(tuteur.user)
    response=client.post(
        reverse("stages:publier_offre"),
        {"titre": "Développeur Backend Django", "description": "Mise en place d'API REST.", "nb_places": 2},
    )
    assert response.status_code==302
    offre=Offre.objects.get(titre="Développeur Backend Django")
    assert offre.entreprise==entreprise

def test_un_etudiant_connecte_ne_peut_pas_publier_une_offre(client,db,etudiant):
    client.force_login(etudiant.user)
    response=client.post(
        reverse("stages:publier_offre"),
        {"titre": "Offre interdite", "description": "Test", "nb_places": 1},
    )
    assert response.status_code==403
    assert not Offre.objects.filter(titre="Offre interdite").exists()

def test_un_tuteur_publie_pour_son_entreprise_meme_si_le_post_est_falsifie(client,db,entr1,tuteur_c):
    entreprise, _ = entr1
    client.force_login(tuteur_c.user)
    response=client.post(
        reverse("stages:publier_offre"),
        {"titre": "Offre Moov", "description": "Test", "nb_places": 1, "entreprise": entreprise.pk},
    )
    assert response.status_code==302
    offre=Offre.objects.get(titre="Offre Moov")
    assert offre.entreprise==tuteur_c.entreprise
    assert offre.entreprise!=entreprise