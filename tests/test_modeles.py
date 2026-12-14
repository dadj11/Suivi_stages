from   stages.admin import Entreprise

def test_une_entreprise_s_affiche_avec_sa_ville(db):
    entreprise = Entreprise.objects.create(
        nom="Sokode Numérique",
        ville="Sokode", 
        secteur="Service informatique",
        contact="contact@sokode-numerique.exemple",
    )
    assert str(entreprise) == "Sokode Numérique (Sokode)"
   