from stages.poker import Carte,main_poker


def test_carte_haute():
    ma_main=[
        Carte("As","Coeur"),
        Carte("valeit","Ccarreau"),
        Carte("Roi","Trefle"),
        Carte("3","Coeur"),
        Carte("5","Pique"),
    ]
    
    assert main_poker(ma_main)=="carte haute"
    
    
def test_paire():
    ma_main=[
        Carte("As","Coeur"),
        Carte("Roi","Trefle"),
        Carte("As","Ccarreau"),
        Carte("3","Coeur"),
        Carte("5","Pique"),
    ]
    
    assert main_poker(ma_main)=="Paire"
    
def test_brelan():
    ma_main=[
        Carte("As","Coeur"),
        Carte("Roi","Trefle"),
        Carte("As","Ccarreau"),
        Carte("3","Coeur"),
        Carte("As","Pique"),
    ]
    
    assert main_poker(ma_main)=="Brelan"
    
    
def test_carre():
    ma_main=[
        Carte("As","Coeur"),
        Carte("As","Trefle"),
        Carte("As","Ccarreau"),
        Carte("3","Coeur"),
        Carte("As","Pique"),
    ]
    
    assert main_poker(ma_main)=="Carre"
    
    
def test_full():
    ma_main=[
        Carte("As","Coeur"),
        Carte("As","Trefle"),
        Carte("As","Ccarreau"),
        Carte("3","Coeur"),
        Carte("3","Pique"),
    ]
    
    assert main_poker(ma_main)=="Full"