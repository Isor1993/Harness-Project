# _HARNESS_Streamwerk_Gutachten.md — Neutrales Gutachten Streamwerk

Ownership: Nur die Befunde des neutralen Gutachtens vom 2026-12-23 über
den Streamwerk-Code — temporäre Befundliste, bis jeder Punkt entschieden
ist und als Aufgabe in `Projekte/Streamwerk/ROADMAP.md` steht oder
verworfen wurde. Danach ins Archiv.
Format: Kürzel, Befund, Stelle im Code, Stand der Nachprüfung.

**Herkunft:** Ein unabhängiger Agent (Fable) hat am 2026-12-23 gegen
21:00 alle 14 `.cs`-Dateien, alle Seiten unter `overlay\` und
`Projekte/Streamwerk/LEITPLANKEN.md` gelesen, ohne Claudes Urteil und
ohne die übrigen Harness-Dateien zu kennen. Nichts ausgeführt, nichts
gebaut. Stand des Codes: vor der OBS-Fernsteuerung; Zeilennummern in
`HubHost.cs` haben sich seither verschoben.

**Umgesetzt am 2026-12-23** (Beleg: `Projekte/Streamwerk/LOG.md`,
„Erstes Viererpaket aus dem Gutachten gebaut" und „Vier Punkte der
Regelprüfung behoben"): a1, a3, a7, b1, aus a8 die Vorschau-Zählung,
aus den Nähten der erste Teil von Naht 3.

**Umgesetzt am 2026-12-24** (Beleg: `Projekte/Streamwerk/LOG.md`,
„OBS-Fernsteuerung Stufe 2 und Befehls-Eingang gebaut" und „Sechs
Punkte der Regelprüfung behoben"; `Projekte/Streamwerk/DECISIONS.md`,
„Look als Ordner und als Einstellung der Zentrale"): Naht 1
(Befehls-Eingang), aus Optimierung 7 der Test nur für bekannte Arten,
aus Naht 5 der Look als Einstellung (die Variablen-Datei für Farben
fehlt).

**Entschieden am 2026-12-24, wird gebaut** (Beleg:
`Projekte/Streamwerk/DECISIONS.md`, „Gutachten, zweites Viererpaket";
je eine Zeile in `Projekte/Streamwerk/ROADMAP.md`): b3, b4, b5, b7.
Alle vier sind am selben Tag gebaut.

**Entschieden am 2026-12-24 von Claude auf Isors Auftrag** (Beleg:
`Projekte/Streamwerk/DECISIONS.md`, „Rest des Gutachtens"): gebaut a4,
a5 und aus a8 das verschwundene Ziel · als Aufgabe in der ROADMAP a6,
der Rest von a8, b2, b6, b8, b9, b10, die Nähte 2 und 4, der Rest der
Nähte 3 und 5, das Teilen von `HubHost.cs` · bekannter Stand a2 und
die zwei Randbemerkungen zu den Leitplanken.
**Damit ist jeder Punkt entschieden.** Offen ist nur Isors Blick auf
die Entscheidungen des letzten Absatzes, danach geht die Liste ins
Archiv.

**Nachprüfung:** „bestätigt" heißt von Claude am Code gegengelesen,
„bekannt" heißt schon in ROADMAP oder DECISIONS der Schicht geführt,
„offen" heißt nur Aussage des Agenten.

## Kurzurteil des Agenten

Kleines, sorgfältig geschriebenes Programm (rund 2.800 Zeilen C#, 1.400
Zeilen Seiten), tut im Normalfall sauber, was es soll. Datenschutz und
Twitch-Regeln sind in den Code eingebaut. **Kein Verstoß gegen die
Leitplanken gefunden.** Schwächen liegen an den Rändern: Fehlerpfade,
die das Falsche melden, und eine Gesundheitsanzeige, die den wichtigsten
Ausfall (keine Alerts) nicht sieht. `HubHost.cs` ist auf dem Weg zur
Alleskönner-Klasse. Brauchbare Basis für das Ziel „Steuerzentrale",
wenn vorher drei, vier Nähte geschnitten werden. Tests gibt es keine.

## Stärken

- Schutz der lokalen Schnittstelle (`IsOwnRequest` in `HubHost.cs`):
  Host, Origin und Sec-Fetch-Site geprüft.
- Token-Behandlung (`TwitchAuth.cs`, `TokenStore.cs`): Reihenfolge-Sperre,
  Schreiben über Entwurfsdatei, nach Entzug wird nicht mehr gefragt.
- Datenschutz durch Bauform: `RecordLine` hat kein Namensfeld,
  Ereignisse auf die Minute, Protokoll ohne Namen.
- Aufzeichnung nur anhängend, ein Neustart mitten im Stream setzt
  dieselbe Datei fort; das Archiv verträgt eine halbe letzte Zeile.
- Frage-Takt mit zwei Schleifen, nach Fehler nie schneller, eine
  schlechte Runde beendet nie das Programm.
- Seiten ohne Framework und ohne fremde Adressen, Namen nur als Text.
- Kommentare sagen fast überall das Warum; Statusfarben meiden Rot/Grün.

## Echte Fehler

- **a1 · Schreibfehler friert die Live-Anzeige ein.** In `AskStreamAsync`
  (`HubHost.cs`) steht `_recorder.Update` vor dem Setzen von `Live`,
  `OnAir`, `Recording`. Wirft das Schreiben (Ordner weg, Platte voll,
  Datei gesperrt), bleibt die Zuschauerzahl stehen, „LIVE" kommt nicht,
  das Fenster meldet „Twitch nicht erreichbar". Zweiter Weg: `NoteEvent`
  wirft in die Ereignisleitung, die baut sich dann neu auf.
  *Nachprüfung: Reihenfolge bestätigt. Als Randfall bekannt („ein
  Plattenfehler beim Messen setzt ‚Twitch ok' auf falsch"), die
  eingefrorene Anzeige und der zweite Weg sind neu.*
- **a2 · Nach einer gescheiterten Runde bis zu 5 Minuten taub, auch im
  Stream.** Kanal-Schleife wartet nach Fehler 300 s; Follower-Zahl und
  Zielbalken stehen so lange. Stream-Schleife offline ebenso: ein Start
  kurz nach einer gescheiterten Runde wird bis zu 5 Minuten spät bemerkt.
  *Nachprüfung: bestätigt. Für die Kanal-Schleife bekannt und von Isor
  als Preis bestätigt (DECISIONS → „Nach dem Gegenlesen des Umbaus");
  der späte Stream-Start steht als Randfall in der ROADMAP.*
- **a3 · Abgelaufener Countdown bleibt für immer stehen.** Der Countdown
  liegt in den Einstellungen; `scene.html` kennt „kein Countdown" nur
  bei Endzeit 0. Nach einem Lauf gestern zeigt die Startszene heute
  sofort den vollen Balken, das Kontrollpult sagt „Kein Countdown
  aktiv". *Nachprüfung: offen.*
- **a4 · Fenster und HUD beantworten „live?" aus zwei Quellen**
  (`state.live` gegen `state.onAir`). *Nachprüfung: bekannt, ROADMAP →
  „Anzeige-Kleinigkeiten aus der vierten Regelprüfung".*
- **a5 · Fehler in der Konfiguration verweisen auf ein Protokoll, das
  noch nicht läuft** (`HubLog.Start` erst nach `HubConfig.Load`). Das
  Feld `channel` ist Pflicht, wird aber nirgends benutzt.
  *Nachprüfung: Reihenfolge bestätigt, `channel` offen.*
- **a6 · Umzug der Ereignisleitung verliert Meldungen** (`TwitchEvents.cs`):
  alte Verbindung wird geschlossen, bevor die neue steht, die
  Aufhol-Runde entfällt. Selten (Twitch-Wartung). *Nachprüfung: offen;
  Twitchs Vorgabe am Original gegenlesen.*
- **a7 · Alert-Schlange hängt nach einem einzigen Fehler** (`alerts.js`,
  `alertBusy` ohne `try/finally`). Heute nur von Hand auslösbar über
  einen unbekannten Art-Namen an `/test/...`. *Nachprüfung: offen.*
- **a8 · Kleinere Stellen:** verschwundenes Ziel lässt alte Zahlen
  stehen (`quests.js`, `goals.html`) · die Vorschau zählt als drei
  Overlays (`preview.html`) · ein Serverfehler von Twitch gilt beim
  Start als ungültiger Zugang (`TwitchAuth.cs`) · ein abgelehntes Thema
  bleibt bis zum Neuaufbau stumm (`TwitchEvents.cs`).
  *Nachprüfung: Vorschau-Zählung passt zur Probe vom Abend (3 bis 4
  Overlays auf dem Nebenport ohne OBS-Quellen), Rest offen.*

## Schwächen im Entwurf

- **b1 · Die Gesundheitsanzeige sieht die Ereignisleitung nicht.**
  `TwitchOk` besteht nur aus den zwei Frage-Schleifen und dem Zugang.
  Kommt die Leitung nicht zustande, laufen die Zahlen weiter, das
  Fenster sagt „Twitch verbunden", und den ganzen Stream erscheint kein
  Alert. Vom Agenten als gewichtigster Punkt genannt.
  *Nachprüfung: bestätigt (`NewStatus` in `HubHost.cs`).*
- **b2 · Kein Start ohne Netz, verlorener Zugang braucht Neustart.**
  *Nachprüfung: offen.*
- **b3 · Eine Sende-Sperre für alle Seiten, ohne Zeitgrenze**
  (`OverlayClients.cs`). Hängt eine Seite, hängen Veröffentlichen, beide
  Schleifen und die Ereignisleitung; das Fenster lässt sich dann nicht
  schließen. *Nachprüfung: Bauform bestätigt, als Randfall bekannt.*
- **b4 · Einstellungen: ganzes Paket ersetzen, Laufzeit-Zustand darin,
  Schreiben nicht abgesichert** (`/api/settings`, `HubSettings.cs`).
  Mit mehreren Schreibern überschreibt der Letzte alles; `{}` setzt
  alles auf Standard. *Nachprüfung: bestätigt am 2026-12-24 (ganzes
  Paket ersetzt, Countdown-Zeiten liegen darin, `Save` schreibt direkt
  in die Datei); der Fall `{}` ist nicht nachgestellt.*
- **b5 · Alert-Schlange ohne Grenze und ohne Bedienung.** 300 Follows
  einer Bot-Welle ergäben rund 28 Minuten Alerts; kein „leeren", kein
  „pausieren". *Nachprüfung: Bauform bestätigt am 2026-12-24
  (`alertQueue` in `alerts.js` ohne Grenze), die 28 Minuten nicht
  nachgerechnet.*
- **b6 · Geteilter Zustand jenseits der einen Sperre** (Begleitfelder in
  `HubHost.cs`, `StreamRecorder.cs`). *Nachprüfung: für den Recorder
  bekannt, Rest offen.*
- **b7 · Die Seiten kommen live aus dem Arbeitsordner.** Wer im Stream
  an `hud.html` arbeitet, sendet das binnen einer Sekunde. Die
  Startdatei baut nur, wenn es keine exe gibt. *Nachprüfung: bestätigt.*
- **b8 · Keine Tests.** Leicht prüfbar wären `IsOwnRequest`,
  `TwitchEvents.Translate`, `HubSettings.Repair`, `StreamRecorder.Update`,
  `StreamArchive.Load`.
- **b9 · Dasselbe an mehreren Orten:** Quest-Block dreimal, die
  Ereignisarten als Text in sechs Dateien. *Nachprüfung: offen.*
- **b10 · .NET 9:** laut Agent seit November 2026 ohne Unterstützung,
  .NET 10 ist die Langzeit-Version. *Nachprüfung: offen, am Original
  gegenlesen.*

## Architektur gegen das Ziel

Trägt: eine Zentrale spricht mit der Außenwelt, dumme Seiten bekommen
Zustand und Ereignisse; OBS-Fernsteuerung ist eine weitere lange
Verbindung im selben Muster.

Nähte, die vor den neuen Bausteinen stehen sollten, in dieser Folge:

1. **Befehls-Eingang** — ein Eingang mit Namen und Werten, den Fenster,
   Stream Deck, Chat und Einlösungen gleich benutzen. Heute drei Formen
   nebeneinander als Lambdas in `BuildWebApp`.
2. **Tabelle der Ereignisarten** mit Eigenschaften (zeigt Alert, wird
   gezählt, löst Nachfragen aus). Heute behandelt `HandleEventAsync`
   jede Art gleich; Chat über denselben Weg bräche „Maß halten" und
   „Chat nur live".
3. **Seiten melden ihren Namen**, die Zentrale sendet gezielt.
   *Erster Teil am 2026-12-23 mit der OBS-Fernsteuerung gebaut (Seite
   meldet sich), gezieltes Senden fehlt.*
4. **Ein Besitzer für den Zustand**, Laufzeit getrennt von Einstellungen.
5. **Look als Einstellung plus Variablen-Datei.** Farben stehen wörtlich
   in sechs Dateien, Bilder und Wortlaut fest in `alerts.js` und
   `scene.html`. Ohne die Naht wird die Weihnachtsversion eine Kopie.

Dazu: `HubHost.cs` teilen (Zustand und Veröffentlichen, Routen,
Schleifen). Kanalpunkte gibt es laut Agent erst ab Affiliate.

Nicht bauen: Plugin-System, DI- oder Nachrichten-Rahmenwerk, Datenbank,
Framework für die Fensterseite, Anmeldung oder LAN-Freigabe, allgemeine
Theme-Maschine, andere Plattformen, Layout-Editor.

## Leitplanken

Kein Verstoß, alle elf Twitch-Regeln und die drei eigenen einzeln
gelesen. Randbemerkungen: Die Warnung MSB3277 ist per Schalter
versteckt, nicht weg · die Pause der Ereignisleitung springt bei jeder
Begrüßung auf 5 s zurück.

## Optimierungen des Agenten, mit Größe

1. Ereignisleitung in den Status, eigene Zeile im Fenster — klein (b1).
2. Aufzeichnung vom Zustand entkoppeln — klein (a1).
3. Fehlerpause im laufenden Stream — klein, Isors Entscheidung (a2).
4. Countdown aus den Einstellungen lösen, Einstellungen über
   Entwurfsdatei schreiben — klein (a3, b4).
5. Eine Quelle für „live" — klein (a4).
6. Befehls-Eingang — mittel.
7. Ereignisarten-Tabelle, `/test` nur für bekannte Arten — klein bis mittel.
8. Seiten melden ihren Namen, gezieltes Senden — klein.
9. `HubHost` teilen — mittel.
10. Look vorbereiten — mittel, vor der Weihnachtsversion.
11. Alert-Schlange: `try/finally`, Obergrenze, „überspringen", „leeren",
    „pausieren" — klein.
12. Sende-Zeitgrenze je Seite, harter zweiter Schließversuch — klein.
13. Start ohne Netz, neu anmelden ohne Neustart — klein bis mittel.
14. Tests für die reinen Stücke — mittel.
15. Kleinkram: Protokoll vor der Konfiguration starten · Umzug der
    Leitung · Startdatei baut neu, wenn Quellen jünger sind · .NET 10.

## Vom Agenten nicht geprüft

Nichts ausgeführt · keine `*.local.json` · `overlay\assets\` (Herkunft
und Lizenz) · `app\`, Protokolle · Aussagen über Twitch, Kestrel, OBS
und .NET stammen aus seinem Wissen, nicht aus frisch gelesenen Quellen ·
Kurven-Zeichnung in `app.js` und die Stildateien nur überflogen.
