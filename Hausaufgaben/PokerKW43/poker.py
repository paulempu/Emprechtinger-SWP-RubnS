import random
import sys

def getFarbe(kartennummer: int, farben: list, anzahlSymbole: int) -> str:
    indiz = kartennummer // anzahlSymbole
    return farben[indiz]

def getSymbol(kartennummer: int, symbole: list) -> str:
    return symbole[kartennummer % len(symbole)]


def ziehung(liste: list, kartenProHand: int) -> list:
    for i in range(1, kartenProHand + 1):
        tlength = len(liste) - i
        rzahl = random.randint(0, tlength)
        liste[rzahl], liste[tlength] = liste[tlength], liste[rzahl]
    return liste[-kartenProHand:]

def zaehleWerte(hand: list, anzahlSymbole: int) -> dict:
    zaehler = {}
    for karte in hand:
        wert = karte % anzahlSymbole
        if wert in zaehler:
            zaehler[wert] += 1
        else:
            zaehler[wert] = 1
    return zaehler

def istFlush(hand: list, anzahlSymbole: int) -> bool:
    farben = []
    for karte in hand:
        farbe = karte // anzahlSymbole
        farben.append(farbe)
    if len(set(farben)) == 1:
        return True
    return False

def istStrasse(hand: list, anzahlSymbole: int) -> bool:
    werte = []
    for karte in hand:
        wert = karte % anzahlSymbole
        werte.append(wert)
    werte.sort()
    if len(set(werte)) == len(hand):
        if werte[-1] - werte[0] == len(hand) - 1:
            return True
    return False

def getKombination(hand: list, anzahlSymbole: int) -> str:
    zaehler = zaehleWerte(hand, anzahlSymbole)
    haeufigkeiten = list(zaehler.values())
    haeufigkeiten.sort()
    flush = istFlush(hand, anzahlSymbole)
    strasse = istStrasse(hand, anzahlSymbole)
    if flush and strasse:
        return "Straight Flush"
    if haeufigkeiten == [1, 4]:
        return "Vierling"
    if haeufigkeiten == [2, 3]:
        return "Full House"
    if flush:
        return "Flush"
    if strasse:
        return "Straße"
    if haeufigkeiten == [1, 1, 3]:
        return "Drilling"
    if haeufigkeiten == [1, 2, 2]:
        return "Zwei Paare"
    if haeufigkeiten == [1, 1, 1, 2]:
        return "Paar"
    return "Nichts"

def main():
    farben = ["herz", "karo", "pik", "kreuz"]
    symbole = ["2", "3", "4", "5", "6", "7", "8", "9", "10", "Bube", "Dame", "König", "Ass"]
    anzahlSymbole = len(symbole)
    kartenProHand = 5

    #0-12: herz   13-25: karo   26-38: pik   39-51: kreuz
    karten = []
    for k in range(len(farben) * anzahlSymbole):
        karten.append(k)

    # Eingabe Anzahl der Spiele
    anzahl = 0
    while anzahl <= 0:
        try:
            anzahl = int(input("Wie viele Spiele sollen gespielt werden? "))
            if anzahl <= 0:
                print("Die Zahl muss größer als 0 sein!")
        except ValueError:
            print("Das war keine gültige Zahl! ")

    #Beispielhand
    hand = ziehung(karten, kartenProHand)
    for karte in hand:
        print(getFarbe(karte, farben, anzahlSymbole), getSymbol(karte, symbole))
    print(getKombination(hand, anzahlSymbole))
    print()

    #Statistik
    statistik = {"Nichts": 0, "Paar": 0, "Zwei Paare": 0, "Drilling": 0, "Straße": 0, "Flush": 0, "Full House": 0, "Vierling": 0, "Straight Flush": 0}
    echt = {"Nichts": 50.12, "Paar": 42.26, "Zwei Paare": 4.75, "Drilling": 2.11, "Straße": 0.39, "Flush": 0.20, "Full House": 0.14, "Vierling": 0.02, "Straight Flush": 0.0015}

    #Ziehung mit Anzahl von Benutzer eingabe
    for i in range(anzahl):
        hand = ziehung(karten, kartenProHand)
        kombination = getKombination(hand, anzahlSymbole)
        statistik[kombination] += 1

    #ternärer Operator mit Tuple: False: Index 0, True: Index 1
    wort = ("Spiele", "Spiel")[anzahl == 1]
    print(f"Statistik für {anzahl} {wort}")
    for kombination, zaehler in statistik.items():
        prozent = zaehler / anzahl * 100
        echterWert = echt[kombination]
        # normaler ternärer Operator
        vergleich = "mehr" if prozent > echterWert else "weniger"
        print(f"{kombination}: {zaehler} = {prozent:.2f} % (echt: {echterWert:.2f} %) -> {vergleich} als echt")


if __name__ == "__main__":
    try:
        main()
    except Exception as error:
        print(f"Unerwarteter Fehler: {error}")
        sys.exit(1)
