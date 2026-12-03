from poker import ziehung, zaehleWerte, istFlush, istStrasse, getKombination

def test_ziehung():
    hand = ziehung(list(range(52)), 5)
    assert len(hand) == 5
    assert len(set(hand)) == 5

def test_zaehleWerte():
    hand = [0, 13, 2]
    assert zaehleWerte(hand, 13) == {0: 2, 2: 1}

def test_flush():
    hand = [0, 2, 4, 6, 8]
    assert istFlush(hand, 13) == True
    assert getKombination(hand, 13) == "Flush"

def test_kein_flush():
    hand = [0, 13, 2, 3, 4]
    assert istFlush(hand, 13) == False

def test_strasse():
    hand = [0, 14, 2, 3, 4]
    assert istStrasse(hand, 13) == True
    assert getKombination(hand, 13) == "Straße"

def test_straight_flush():
    hand = [0, 1, 2, 3, 4]
    assert getKombination(hand, 13) == "Straight Flush"

def test_vierling():
    hand = [0, 13, 26, 39, 5]
    assert getKombination(hand, 13) == "Vierling"

def test_full_house():
    hand = [0, 13, 26, 1, 14]
    assert getKombination(hand, 13) == "Full House"

def test_paar():
    hand = [0, 13, 2, 3, 5]
    assert getKombination(hand, 13) == "Paar"
