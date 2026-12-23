# LEITPLANKEN.md — Regeln und Fertig-Linie Streamwerk

Ownership: Nur die Regeln, an denen jeder Streamwerk-Baustein geprüft
wird — was Twitchs Entwickler-Vertrag für dieses Programm verlangt,
Isors eigene Grundsätze dazu, und die Fertig-Linie. Warum eine Regel so
entschieden wurde, steht in den DECISIONS dieser Schicht; was gebaut
wird, in der ROADMAP. Regeln für Kanal, Impressum, Musik und Gewerbe
besitzt der STREAMLOG im Datenbaum unter `06_Stream\`
(`Kern/PFADE.md` → `DATENBAUM`).
Format: Regeln als Tabelle `Kurzname | Regel | Fundstelle`. Verwiesen
wird auf den Kurznamen, nie auf die Zeilennummer.

## Quelle

- **Original:** Twitch Developer Services Agreement,
  `https://legal.twitch.com/legal/developer-agreement/`
- **Gelesen am** 2026-12-23, **Stand laut Seite** 11/01/2023.
- **Bei Zweifel gilt das Original**, nicht diese Zusammenfassung. Diese
  Datei ist keine Rechtsberatung.
- **Neu gelesen wird das Original**, bevor ein Baustein neue Daten
  speichert oder ein neues Leserecht braucht. Hat sich das Stand-Datum
  geändert, wird diese Datei ganz gegen das Original geprüft.
- **Lesehinweis:** Ein einfacher Abruf liefert nur die Navigation. Die
  Seite muss im Browser-Werkzeug geöffnet werden.

## Grundsatz

Streamwerk behält **nur Zahlen über den eigenen Stream**. Wer etwas
getan hat, wird angezeigt und sofort vergessen. Aus keiner Datei darf
sich zurückverfolgen lassen, wer da war. *(Isor, 2026-12-23)*

## Twitch-Regeln

| Kurzname | Regel für Streamwerk | Fundstelle |
|---|---|---|
| Nur nötige Rechte | Ein Leserecht wird erst angefordert, wenn ein gebauter Baustein es braucht. Nie auf Vorrat. | Schedule 1 A |
| Schlüssel geheim | Zugangsdaten liegen nur lokal in `*.local.json`. Nie im Repo, nie im Protokoll, nie auf einer Seite des Fensters. | IV B |
| Maß halten | Gefragt wird nur, was Twitch nicht von selbst meldet: im Stream alle 30 Sekunden (Zuschauerzahl), offline alle 5 Minuten als Sicherheitsnetz, dazu einmal nach jeder Meldung. Keine Schleife, die nach einem Fehler schneller fragt. | IV C |
| Keine Namen auf der Platte | Von Zuschauern wird nur gespeichert, **was** geschah (Art, Menge, Zeit auf die Minute), nie **wer**. Gilt für Stream-Dateien, Protokoll und Einstellungen. Namen leben nur im Arbeitsspeicher und in der Anzeige. | VI D, VI F, XIII B, Schedule 1 A |
| Fremde Kanäle nur flüchtig | Daten anderer Kanäle höchstens als Zwischenspeicher für 24 Stunden. Bei uns: Der Testmodus schreibt in einen Wegwerf-Ordner, der mit dem Probelauf endet. | Schedule 1 C |
| Nichts weitergeben | Kein Verkauf, kein Teilen, kein Hochladen von Daten aus der Schnittstelle. Alles bleibt auf Isors Rechner. Die Zentrale antwortet nur ihren eigenen Seiten, nie einer fremden Webseite im Browser. | VI C, Schedule 1 B, Schedule 1 C |
| Kein Marketing aus Daten | Daten dienen nie dazu, Zuschauer anzuschreiben oder in Gruppen einzuteilen. | Schedule 1 B |
| Nur dokumentierte Wege | Nur die offizielle Schnittstelle und die offizielle Anmeldung. Keine Seiten auslesen, keine undokumentierten Endpunkte. | II B 3, XI I |
| Chat nur live | Chat-Nachrichten dürfen angezeigt, aber nicht gespeichert werden. Gilt ab dem Baustein „Eigener Chat". | Schedule 1 C |
| Twitch-Regeln gelten mit | Nichts bauen, was Nutzungsbedingungen oder Community-Richtlinien verletzt oder dazu einlädt. | II B 4 |
| Zugang stündlich prüfen | Der Zugang wird beim Start und danach jede Stunde bei Twitch geprüft. Hat Twitch ihn entzogen, fragt Streamwerk nicht weiter, bis neu angemeldet ist. | Twitch-Doku „Validating Tokens", `https://dev.twitch.tv/docs/authentication/validate-tokens/`, gelesen 2026-12-23 |

## Bekannte offene Stelle

**Eigene Zuschauer-Kurve länger als 24 Stunden.** Der Wortlaut von
Schedule 1 C deckt das nicht eindeutig. Isor hat entschieden, die
eigenen Zahlen zu behalten (DECISIONS dieser Schicht → „2026-12-23 —
Eigene Zahlen bleiben, Zuschauer-Daten nie"). Für eine Prüfung ist das
ein bekannter Stand, kein Fund.

**Ereigniszeiten neben Twitchs Follower-Liste.** Die Stream-Datei
führt Ereignisse ohne Namen, auf die Minute genau. Twitch selbst zeigt
dem Kanalinhaber, wer wann gefolgt ist; wer beides nebeneinanderlegt,
kann einen Follow zuordnen. Das Runden macht es gröber, nicht
unmöglich — auch die Follower-Zahl in den Messzeilen ändert sich im
30-Sekunden-Takt. Die zweite Liste hat nur Isor. Entschieden in den
DECISIONS dieser Schicht → „2026-12-23 — Ereignisse auf die Minute".
Das Protokoll führt weiter Sekunden und lebt höchstens zwei Starts
lang. Für eine Prüfung ist das ein bekannter Stand, kein Fund.

## Eigene Regeln

| Kurzname | Regel |
|---|---|
| Nichts Geheimes im Bild | Jede Seite des Fensters muss sich live zeigen lassen: keine Schlüssel, keine Pfade mit Benutzernamen, keine Werte aus der Konfiguration. |
| Eigene oder lizenzierte Bilder | Bilder, Videos und Töne in den Overlays haben eine bekannte Herkunft. Keine Emotes fremder Kanäle, keine Twitch-eigenen. |
| Testdaten sind erfunden | Test-Meldungen tragen erfundene Namen, gehen nie an Twitch und landen in keiner Statistik. |

## Fertig-Linie

Ein Baustein gilt als fertig, wenn jeder Punkt erfüllt oder sein Fehlen
in der ROADMAP als offen benannt ist.

- **Baut sauber** — ohne Warnung und ohne Fehler.
- **Geprobt** — als zweite Instanz auf einem Nebenport, ohne Isors
  laufendes Fenster zu berühren. Nie, während Isor live ist.
- **Regeln geprüft** — ein Prüf-Agent hat den Baustein gegen diese Datei
  gelesen (Auftrag unten). Seine Funde gehen an Isor, bevor etwas
  geändert wird.
- **Karte aktuell** — der Reiter „Aufbau" stimmt mit dem Code. Gilt ab
  dem Baustein, der den Reiter bringt.
- **Durchgegangen** — Isor ist den Baustein einmal mit Claude
  durchgegangen.
- **Festgehalten** — DECISIONS, LOG und ROADMAP dieser Schicht sind
  nachgezogen.

## Auftrag an den Prüf-Agenten

Der Agent bekommt diese Datei und das Streamwerk-Repo
(`Kern/PFADE.md` → `PROJEKT_STREAMWERK`), **nicht** Claudes eigenes
Urteil über den Baustein. Er prüft jede Regel oben einzeln gegen den
Code und meldet je Fund: Regel, Datei mit Zeile, was dort geschieht.
Er nennt auch, was er nicht prüfen konnte. Dateien mit dem Muster
`*.local.json` liest er nie. Er ändert nichts.
