# Code-Lageplan bauen

```
python bauen.py "C:\Pfad\zu\Assets\Scripts"
```

Der Befehl liest den Code, prüft die Karte und schreibt `index.html` neu.
Er braucht Python ab 3.10, keine Zusatzpakete und kein Netz. Den Code liest er nur.

## Was der Befehl meldet

| Meldung | Bedeutung | Was tun |
|---|---|---|
| ABBRUCH: Skript ohne System | Neues Skript im Code | In `karte.py` bei `SYSTEME` und `SATZ` eintragen |
| ABBRUCH: Skript gibt es nicht mehr | Gelöscht oder umbenannt | Aus `karte.py` nehmen |
| ABBRUCH: Linie nicht mehr im Code | Aufruf ist weg oder heißt anders | L-Zeile im Bild ändern |
| ABBRUCH: kein Feld mehr | Feld ist weg oder heißt anders | F-Zeile und V-Zeilen ändern |
| WARNUNG: A ruft B auf, das Bild zeigt es nicht | Neuer Aufruf zwischen zwei gezeichneten Klassen | L-Zeile ergänzen oder `--merken` |

Bei einem Abbruch bleibt die alte `index.html` stehen. Bei einer Warnung ist die Seite gebaut.

Zusätze:

- `--merken` speichert alle offenen Warnungen in `bekannt.json`. Sie gelten dann als bewusst weggelassen.
- `--neu` ordnet alle Bilder neu an. Ohne den Zusatz bleiben die Kästen an ihrem Platz.

## Was von Hand gepflegt wird

Nur `karte.py`:

- `SYSTEME`: welches Skript zu welchem System gehört
- `SATZ`: Rolle und ein Satz je Skript
- `BILDER`: Kästen, Linien, Schritte und Beispielzahlen
- `MUSTER`: die Tabelle „Ich baue …“

Kurzschrift in `BILDER`:

```
== mine | mine | In der Mine kaufen          Kennung | System | Name
. Ein kurzer Satz.
PC: MinePanel MineCard                       Kästen in der Zone JEDER PC
HOST: MineBoard                              Kästen in der Zone HOST
F MineBoard: CarryLoad=Traglast              Felder im Kasten
L bau: MineNetMessenger a MineBoard QueueMiner()
     a ändert, l liest, v erbt, e Event (Sender zuerst)
S Kaufen | Ein Satz. | rpc=1 geld=2 v1       Schritt mit Nummern, v1 ohne Nummer
     geld=2@0 zeigt im Schritt nur die erste Methode der Linie
V MineBoard.CarryLoad=10 → 15                Beispielzahlen zum Schritt darüber
```

Jede Linie muss in mindestens einem Schritt stehen, sonst fehlt sie am Handy. Das prüft der Befehl.
Die Kästen im Bild „Das Ganze“ liegen von Hand fest: `GANZ_LAGE` in `bauen.py`.

## Was das Skript nicht sieht

- Verbindungen aus dem Inspector, zum Beispiel Knöpfe mit `OnClick`
- Aufrufe über `SendMessage` oder über Namen als Text
- ob die Reihenfolge der Schritte stimmt und ob die Beispielzahlen noch passen
- Werte aus Assets, zum Beispiel `SO_Monster_01`
- Aufrufe an Unity selbst
- neue Methoden zwischen zwei Klassen, die im Bild schon verbunden sind. Dafür kommt keine Warnung.

Der Scan ist eine Textsuche mit Typ-Zuordnung, kein Compiler. Eine seltene Schreibweise kann er übersehen.

## Dateien

| Datei | Aufgabe |
|---|---|
| `scan.py` | liest Klassen, Felder und Aufrufe aus dem Code |
| `karte.py` | Inhalt von Hand |
| `zeichnen.py` | ordnet Kästen an und verlegt Linien |
| `bauen.py` | prüft und baut die Seite |
| `vorlage.html` | Aussehen und Verhalten der Seite |
| `lage.json` | gemerkte Plätze der Kästen, wird erzeugt |
| `bekannt.json` | bewusst weggelassene Aufrufe, wird erzeugt |
| `pruefe_seite.py` | öffnet die Seite in Edge, klickt alles an, misst Überlappungen |
