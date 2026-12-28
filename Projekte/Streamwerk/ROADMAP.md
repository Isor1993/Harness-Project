# ROADMAP.md — Bauplan Streamwerk

Ownership: Nur was an Streamwerk als Nächstes gebaut wird — Bausteine
und offene Aufgaben am Code. Warum es so geschnitten ist, steht in den
DECISIONS dieser Schicht; was passiert ist, im LOG. Offene Punkte zu
Kanal, OBS-Szenen und Grafik besitzt der STREAMLOG im Datenbaum unter
`06_Stream\` (`Kern/PFADE.md` → `DATENBAUM`).
Format: `- [ ] **Titel** — Inhalt in Stichworten.` Abgehakt wird mit
Beleg (LOG-Eintrag oder Datei).

Arbeitsteilung: Claude schreibt den Code, Isor designt mit — Block für
Block mit seinem Go (STREAMLOG, „2026-12-22 (abends) — Streamwerk:
eigenes System statt Twitch-Widgets").

## Bausteine

Zielbild und Reihenfolge: DECISIONS dieser Schicht → „2026-12-22 —
Zielbild: ein Programm mit eigenem Fenster".

- [ ] **Statistik-Sammler** — die Zentrale schreibt je Stream eine Datei
  mit Messpunkten und Ereignissen. Geschrieben am 2026-12-22
  (`src/Streamwerk.Hub/StreamRecorder.cs`, Anschluss in `Program.cs`,
  `TwitchApi.cs`, `HubConfig.cs`). Probelauf am 2026-12-22 gegen einen
  fremden Live-Stream (Schalter `--watch top`): Startzeile und drei
  Messpunkte im 30-Sekunden-Abstand in der Datei. **Offen:** der erste
  eigene Stream, erst er prüft Ereignis-Zeilen, Ende-Erkennung und die
  Zahlen gegen Twitch.
- [ ] **Eigenes Fenster** — ein Klick auf die exe öffnet ein Fenster mit
  dem Kontrollpult, die Zentrale läuft darin. Gebaut am 2026-12-22
  (`MainWindow.cs`, `HubHost.cs`, `HubLog.cs`, `Program.cs`; exe unter
  `app\`, die Startdatei startet sie). Geprobt als zweite Instanz auf
  einem Nebenport: Fenster öffnet, Kontrollpult verbindet, Beenden über
  Knopf und über das Fenster-X sauber. Isors erster eigener Start am
  2026-12-23 (LOG). **Offen:** ungeprobt sind der Anmelde-Schirm und
  die Rückfrage beim Schließen während eines Streams.
- [ ] **Auswertung im Fenster** — erste Fassung gebaut am 2026-12-22
  (`StreamArchive.cs`, Seite „Streams" in `overlay/app.html` und
  `app.js`): Liste aller Streams, Kennzahlen und Zuschauer-Kurve mit
  Zeichen für Ereignisse und Spielwechsel; geprüft an der Probe-Datei
  eines fremden Streams. **Offen:** die Zeile für die Stream-Tabelle im
  Datenbaum, der Vergleich mehrerer Streams, und die Gegenprobe an
  einem eigenen Stream.
- [ ] **Oberfläche abnehmen** — Seitenleiste mit Übersicht, Streams und
  Alerts ist gebaut (DECISIONS dieser Schicht → „2026-12-22 —
  Oberfläche"). Isors Eindruck nach dem ersten echten Stream steht aus.
- [x] **Alert-Blatt mit Ton** — fertig (DECISIONS dieser Schicht →
  „2026-12-23 — Eigenes Alert-Blatt mit Ton, OBS-Umbau"). Stand je
  Schritt, Beleg: LOG, drei Einträge vom 2026-12-23 abends.
  1. Erledigt: eigene Seite `alerts.html`, `hud.html` und `scene.html`
     zeigen keine Alerts mehr.
  2. Erledigt: Ton-Ordner `overlay\assets\sounds` mit sechs MP3, von
     Git ausgenommen. Die Töne „Donation" und „Host" haben keine eigene
     Meldungsart und sind frei zuzuordnen.
  3. Erledigt am 2026-12-23 im Baustein „Alert-Regel je Meldungsart"
     (unten): Ton je Regel, Lautstärke, Knopf „Hören".
  4. Erledigt und vorgezogen: OBS-Umbau der Sammlung „Streamwerk"
     (DECISIONS → „OBS-Umbau vorgezogen, per Skript über das Terminal").
     Die Sammlung „Neuer Versuch" ist unberührt.
  5. Gelaufen am 2026-12-23 abends: ein Fund und fünf Randfälle, alle
     im Bestand von vor dem Ton. Der Fund ist behoben, die Randfälle
     liegen bei Isor, geändert ist dazu nichts (unten, „Randfälle des dritten Prüflaufs").
  Isors Durchgang am 2026-12-23: passt, den Ton hat er in OBS gehört
  (LOG, „Isors Test und Design-Runde").
- [x] **Alert-Regel je Meldungsart** — fertig: Bits ab 1000 und ab 2000
  hat Isor ausgelöst, das Scrollen im schmalen Fenster gesehen (LOG,
  „Neue exe und Isors Blick"). Stand davor: gebaut am 2026-12-23 abends
  (DECISIONS dieser Schicht → „2026-12-23 — Alert-Regel je Meldungsart,
  Bits in Stufen, Ton"; `HubSettings.cs`, `HubHost.cs`, `alerts.js`,
  `hud.css`, Reiter „Alerts" in `app.html` und `app.js`). Auf dem
  Nebenport geprobt, Beleg im LOG. Isors Test am 2026-12-23: passt, die
  Tabelle ist im Fenster, die Test-Knöpfe laufen (LOG, „Isors Test und
  Design-Runde"). Die Töne will er später durch eigene ersetzen (Punkt
  „Eigene Töne" unten). **Offen:** Bits ab 1000 und ab 2000 sind nicht
  ausgelöst worden · die letzte Korrektur (Tabelle scrollt im schmalen
  Fenster) ist ungeprobt.
- [x] **Kleine Meldung in Start, Pause und Ende unter den Ticker** —
  fertig, Isors Blick in OBS: passt (LOG, „Neue exe und Isors Blick").
  Stand davor: entschieden am 2026-12-23 (DECISIONS dieser Schicht → „Platz ‚unten'
  sitzt bei den Quests, Chat rückt in die Mitte"): klein mit Platz
  „unten" bei 130/954, Mittel und Groß in diesen Szenen immer oben.
  Betrifft das Szenen-Layout in `alerts.html` und die Platzwahl in
  `alerts.js`. Gebaut am 2026-12-23, auf dem Nebenport in allen drei
  Szenen gemessen (LOG, „Fünf Blöcke gebaut"). **Offen:** Isors Blick
  in OBS.
- [x] **HUD-Leiste: Chat und Quests tauschen** — fertig, Isors Blick
  in OBS: der Chat sitzt im Rahmen (LOG, „Neue exe und Isors Blick").
  Stand davor: entschieden am
  2026-12-23 (derselbe DECISIONS-Eintrag): Quests und Ticker links bei
  24, Chat-Rahmen bei 748, der Platz „unten" zieht mit den Quests.
  Betrifft die Positionen in `hud.css` und die Chat-Quelle in OBS in
  Zocken und Dev (nach 774/882, per Skript bei geschlossenem OBS).
  Gebaut am 2026-12-23, Chat-Quelle per Skript umgezogen, HUD auf dem
  Nebenport gemessen (LOG, „Fünf Blöcke gebaut"). **Offen:** Isors
  Blick in OBS, ob der Chat im Rahmen sitzt.
- [ ] **„LIVE"-Schild folgt dem Stream-Zustand** — entschieden am
  2026-12-23 (DECISIONS dieser Schicht → „‚LIVE'-Schild folgt dem
  Stream-Zustand"). Betrifft `HubHost.cs`, `StreamState.cs` und
  `hud.html`.
  Gebaut am 2026-12-23, offline und im Beobachtungsmodus geprobt (LOG,
  „Fünf Blöcke gebaut"). Isors Blick am 2026-12-23: offline aus, die
  Stelle passt (LOG, „Neue exe und Isors Blick"). **Offen:** der Weg
  über Twitchs Meldungen „Stream läuft" und „Stream beendet", den zeigt
  erst ein eigener Stream.
- [x] **Spalte „Animation" in der Regel-Tabelle** — fertig, Isors Blick
  ins Fenster: passt (LOG, „Neue exe und Isors Blick"). Stand davor:
  entschieden am
  2026-12-23 (DECISIONS dieser Schicht → „Spalte ‚Animation' statt
  ‚Video', Haken nur wo er wirkt"). Betrifft den Reiter „Alerts" in
  `app.html` und `app.js`.
  Gebaut am 2026-12-23, auf dem Nebenport geprüft (LOG, „Fünf Blöcke
  gebaut"). **Offen:** Isors Blick ins Fenster.
- [ ] **OBS-Fernsteuerung, Stufe 1: Verbindung und Neuladen** — löst
  Isors Punkt vom 2026-12-23 „erst Streamwerk, dann OBS" (DECISIONS
  dieser Schicht → „OBS-Fernsteuerung, Stufe 1: Verbindung und
  Neuladen"). Gebaut am 2026-12-23: `ObsRemote.cs`, Anschluss in
  `HubHost.cs`, `OverlayClients.cs`, `StreamState.cs`, `live.js`,
  `app.html`, `app.js`. Echter Fall bestanden: OBS zuerst, Streamwerk
  danach, sechs Quellen neu geladen (LOG, „OBS-Fernsteuerung Stufe 1").
  Regelprüfung am 2026-12-23: kein Verstoß (LOG, „Regelprüfung der
  OBS-Fernsteuerung"). Vier Punkte daraus am selben Abend behoben und
  im echten Fall erneut bestanden (LOG, „Vier Punkte der Regelprüfung
  behoben"): Vorschau verdeckt keine Quelle mehr, Neulade-Zähler und
  Prüfrunde robuster, Texte und Protokoll, Satz in `LEITPLANKEN.md`.
  Die drei Punkte sind am 2026-12-24 entschieden (DECISIONS dieser
  Schicht → „Offene Randfälle"): der Szenenname ist mit der
  Szenenliste erledigt, die zwei anderen bleiben bekannter Stand.
  **Stand davor:** der Adressvergleich ist ein
  genauer Textvergleich, eine Quelle mit „abschalten, wenn nicht
  sichtbar" bekäme drei wirkungslose Neuladen · nach 6 s kann eine
  langsame, gesunde Seite einmal neu geladen werden · der Szenenname
  kann veralten (Umbenennen in OBS). **Weiter offen:** Isors Durchgang
  und sein Blick auf die neuen Zeilen im Fenster · ungeprobt sind
  „gestört", ein abgelehntes Passwort, eine in OBS beendete Sitzung
  und eine Quelle, die leer bleibt · der Prüf-Agent hat die vier
  Korrekturen selbst nicht gegengelesen.
- [ ] **OBS-Fernsteuerung, Stufe 2: Szenen schalten** — entworfen am
  2026-12-23, nicht gebaut (DECISIONS dieser Schicht →
  „OBS-Fernsteuerung, Stufe 2: Szenen schalten über einen
  Befehls-Eingang"): Knopf je Szene mit den Namen aus OBS, laufende
  Szene sichtbar, gemeinsamer Befehls-Eingang, nur der Hauptport
  steuert OBS. Design-Runde für die neue Klasse am 2026-12-24
  (DECISIONS dieser Schicht → „2026-12-24 — Befehls-Eingang
  `HubCommands`"). Bau in vier Blöcken: Szenenliste und Schalten in
  `ObsRemote` · `HubCommands` mit der neuen Adresse · Karte „Szenen" im
  Fenster · Umzug von Countdown, Test-Alert und Beenden. Alle vier
  gebaut und auf dem Nebenport geprobt am 2026-12-24 (LOG, „OBS-
  Fernsteuerung Stufe 2 und Befehls-Eingang gebaut"). Regelprüfung ohne
  Verstoß, ein Fund und fünf Fehler am selben Abend behoben, die neue
  exe liegt in `app` (LOG, „Sechs Punkte der Regelprüfung behoben").
  Isors Test am echten OBS am 2026-12-24: klappt (LOG, „Isors Test der
  Szenen-Knöpfe").
  **Offen:** ungeprobt sind OBS' Meldungen zu neuen,
  gelöschten und umbenannten Szenen, die Fehlersätze an Countdown und
  Beenden-Knopf und der überholte Listen-Fall · der Prüf-Agent hat die
  Korrekturen nicht gegengelesen · Isors Durchgang durch den Code.
- [ ] **Übersicht als Kontrollpult** — Isors Vorgabe vom 2026-12-23
  (DECISIONS dieser Schicht → „Übersicht wird das Kontrollpult für den
  Stream, Countdown zieht in ‚Einstellungen'"): on/offline, Kanal mit
  Followern und Abos, Szenen-Knöpfe, keine Zuschauerzahl in der
  Live-Anzeige. Erste Fassung gebaut am 2026-12-24 (DECISIONS dieser
  Schicht → „Erste Fassung: Übersicht ohne Zuschauerzahl"; LOG,
  „Übersicht und Reiter ‚Einstellungen'"). **Offen:** Isors Blick, es
  ist ein Vorschlag · die Abo-Zahl (neues Leserecht) · „ein neues Ziel
  anlegen" · nicht in `app`.
- [ ] **Reiter „Einstellungen" mit dem Countdown** — an oder aus, Zeit
  frei in Stunden, Minuten, Sekunden (derselbe DECISIONS-Eintrag).
  Erste Fassung gebaut am 2026-12-24 als vierter Reiter (dieselben
  Belege wie der Punkt darüber). **Offen:** Isors Blick · nicht in
  `app`.
- [ ] **Weihnachtsversion der Optik** — soll zum ersten Stream am
  2026-12-24 stehen. Entworfen am 2026-12-23, gebaut in der Nacht zum
  2026-12-24 (DECISIONS dieser Schicht → „2026-12-23 — Weihnachtsversion:
  Schmuck-Ebene über dem Layout, Bewegung aus der Seite" und
  „2026-12-24 — Look als Ordner und als Einstellung der Zentrale").
  **Steht im Code:** Generator `weihnachten_ebene.py` · Ebene in
  `scene.html` und `hud.html` · eigenes Bild je Szene · Schalter
  „Overlay" in der Übersicht · Bewegung (Schnee in den Szenen,
  Lichterketten blinken abwechselnd, Laterne flackert, Schneemann wippt,
  zwei Kugeln pendeln).
  Neu gestartet und von Isor abgenommen am 2026-12-24 gegen 01:05
  („ok klappt"); Regelprüfung ohne Verstoß, vier von fünf Hinweisen
  behoben; Lichtflächen danach auf die Streifen ihrer Lampen verkleinert.
  Last in OBS gemessen am 2026-12-24: rund 1,4 Prozentpunkte des
  Prozessors mehr als ohne Look, in Start wie in Zocken (LOG, „Last des
  Looks in OBS gemessen").
  **Fehlt bis zum Abhaken:** der erste Stream damit, samt OBS' Zahl der
  verpassten Frames (Ansicht → Statistiken) neben einem laufenden Spiel.
  **Bewusst offen gelassen:** im HUD wippt nichts (Schneemann und Figur
  hängen dort am durchgehenden Schneestreifen, ein Ausschnitt gäbe
  Schnittkanten) · die Zweige in den Szenen stehen still, nur die
  Kugeln pendeln · der dünne Draht der Lichterkette im HUD fehlt
  stellenweise · die Alerts tragen keinen Schmuck.
- [ ] **Eigene Töne** — Isors Wunsch vom 2026-12-23: die Töne aus dem
  gekauften Paket später durch eigene ersetzen. Wie sie entstehen, ist
  offen. Noch nicht entworfen.
- [ ] **Aufbau des Fensters** — Isors Vorgabe vom 2026-12-23: modern,
  übersichtlich, professionell, Reiter mit klarem Sinn; unten ein
  Trenner „Einstellungen" mit je einem Eintrag pro Bereich. Gilt auch
  für den Reiter „Aufbau": mehr als Kästen mit Pfeilen. Eigene
  Design-Runde **ganz am Schluss**, wenn alles andere steht, dann Stück
  für Stück (Isor, 2026-12-23); dazu ein Agent, der Vorbilder guter
  Bedienoberflächen sammelt. Für Grafiken und Töne steht bei Bedarf Isors ChatGPT-Abo
  bereit.
- [ ] **Reiter „Aufbau"** — vierter Bereich im Fenster: lebende Karte
  des Programms mit echten Dateinamen, eine Meldung läuft sichtbar durch
  die Stationen (DECISIONS dieser Schicht → „2026-12-23 — Reiter
  ‚Aufbau' als lebende Karte"). Muss die Regel „Nichts Geheimes im Bild"
  halten (`LEITPLANKEN.md`). Die Karte selbst gibt es seit dem
  2026-12-26 als eigene Seite `werkstatt.html` (Punkt „Werkstatt-Monitor"
  direkt darunter). **Offen:** der Platz im Fenster und die Meldung, die
  durch die Stationen läuft.
- [ ] **Werkstatt-Monitor** — zeigt live, was Agenten an Streamwerk
  bauen: Büro von oben und Karte der Dateien (DECISIONS dieser Schicht →
  „2026-12-26 — Werkstatt-Monitor: Büro von oben und Karte der Dateien").
  Gebaut und von den Prüfern bestanden am 2026-12-27 (LOG,
  „Werkstatt-Monitor, das Büro"). **Offen:** Isors Blick · die kleinen
  Funde aus demselben LOG-Eintrag · nicht in `app`.
- [ ] **Code-Runden** — Isor geht den Bestand mit Claude durch, eine
  Runde je Station der Karte, beginnend mit `HubHost.cs`.
- [ ] **Eigener Chat — zurückgestellt am 2026-12-27** (DECISIONS dieser
  Schicht → „2026-12-27 — Eigener Chat zurückgestellt"): bleibt
  ausgeschaltet im Code, auch die Emotes werden nicht gebaut. Stand
  davor: Chat als eigene Anzeige in den Rahmen
  „Chat-Log" und als freie Seite. Gebaut und von den Prüfern bestanden am
  2026-12-27, ohne neues Leserecht (DECISIONS dieser Schicht →
  „2026-12-27 — Eigener Chat statt Twitchs Chat-Seite"; LOG, „Eigener
  Chat gebaut und geprüft"). **Offen:** Isors Umstieg in OBS: Quellen
  `Chat` und `Chat Szenen` ausblenden, dann im Fenster unter „Chat &
  Twitch", Reiter „Chat im Bild", den Rahmen einschalten · mit echtem
  Chat löschen, sperren und leeren · alle Emotes als Bild (entschieden am
  2026-12-27, DECISIONS → „Emotes der Zuschauer erscheinen im Chat als
  Bild", noch nicht gebaut: `MayShowPicture` in `ChatLine.cs`, der Satz
  dazu im Fenster) · ob `LEITPLANKEN.md` die 60 Zeilen und 10 Minuten nennen
  soll · die Chatter-Zahl für die Statistik · nicht in `app`.
- [ ] **Verlässlich verbunden (Version 3.7)** — Start ohne Netz (b2),
  neu anmelden im Fenster, Leitung zu Twitch heilt sich selbst. Gebaut am
  2026-12-27, aber **nicht geprüft** (LOG, „Teams-Lauf auf Isors Wunsch
  angehalten"). **Offen, bevor es in `app` darf:** neutrale Prüfung ·
  Start mit der echten Anmeldung · Blick ins Programmfenster.
- [ ] **Version 3.0** — Bühne, Deck, Abläufe, Chat-Befehle, Twitch-
  Funktionen und neues Fenster (DECISIONS, „2026-12-24 — Version 3.0:
  Aufbau und Umfang"). Gebaut am 2026-12-24, liegt in `releases\v3.0`,
  geprobt auf Port 5511 (LOG, drei Einträge „Version 3.0 …" und
  „Prüfrunde 2"). Isor hat sie am 2026-12-24 vormittags selbst auf
  dem Hauptport gestartet und grob ausprobiert. **Offen:** alles in
  OBS · Titel setzen, Abstimmung, Vorhersage, Kanalpunkte, Mikrofon
  und Aufnahme umschalten sind ungeprobt · nichts davon liegt in
  `app`.
- [ ] **Version 3.5** — dasselbe Programm mit ruhigerem, leichterem
  Fenster (DECISIONS, „2026-12-24 — Version 3.5: Bedienung und
  Aussehen"). Gebaut am 2026-12-24 vormittags in zwölf Runden aus
  Bauen und Prüfen, Isor hat um 11:50 den Schnitt gemeldet (LOG,
  „Version 3.5: Fenster umgebaut", die Einträge „Prüfrunde …" und
  „Version 3.5 fertig gebaut"). Endbau in `releases\v3.5`, Start über
  `Version 3.5 starten.cmd` dort. Rückweg: `releases\v1.0`.
  **Offen:** Isors Blick und der erste Stream damit · alles, was bei
  3.0 ungeprobt ist, bleibt es auch hier (Kanalpunkte, echte
  Abstimmung und Vorhersage, Titel setzen, Clip und Marker) · Isors
  Wahl, ob „Deck" und „Bühne" so heißen bleiben · Isors Blick in OBS,
  ob der Chat in Start, Pause und Ende im Rahmen sitzt (neue Quelle
  „Chat Szenen", am 2026-12-24 per Skript angelegt).

## Offene Aufgaben

- [x] **Ziel-Alerts laufen doppelt** — Twitch und Streamwerk melden
  dasselbe Ziel; eine der beiden Meldungen muss weichen. Erledigt am
  2026-12-23: „Twitch Alerts" ist in allen fünf Szenen ausgeblendet
  (LOG, „Alert-Blatt und OBS-Umbau").
- [ ] **OBS, vom Umbau am 2026-12-23 offen** — beim Start von OBS um
  17:00 stand im Chat-Rahmen von Zocken und Dev ein Cookie-Hinweis von
  Twitch, um 17:35 war der Rahmen leer; ungeklärt · Start, Pause und
  Ende haben keine Chat-Quelle, der Chat-Rahmen bleibt leer · die
  Fensteraufnahmen in „Dev" zeigen auf alte Fenster · Banner und
  Hintergrund liegen im Eingang des Datenbaums, beim Umsortieren
  brechen die Pfade · die Kopien der Sammlung im Repo-Ordner `obs` sind
  veraltet · die Quelle „Twitch Alerts" ist überall ausgeblendet,
  bleibt aber geladen und belegt Speicher (Beobachtung vom 2026-12-23
  abends, nichts geändert).
- [ ] **Gutachten vom 2026-12-23 abarbeiten** — Isor entscheidet je
  Punkt, in Viererpaketen; was gebaut wird, bekommt hier eine eigene
  Zeile. Die Befunde stehen in `_HARNESS_Streamwerk_Gutachten.md` in
  der Repo-Wurzel. Vom Agenten als gewichtigster Punkt genannt und am
  Code bestätigt: Das Fenster zeigt nicht, ob die Ereignisleitung
  steht; fällt sie aus, erscheint kein Alert, und nichts meldet es.
  Erstes Viererpaket gebaut am 2026-12-23 (LOG, „Erstes Viererpaket
  aus dem Gutachten gebaut"): Alert-Leitung im Fenster (b1),
  Alert-Schlange abgesichert (a7), alter Countdown verworfen (a3),
  Schreibfehler getrennt gemeldet (a1). **Offen:** Isors Blick auf die
  Zeile „Alerts bereit" · der verworfene Countdown ist ungeprobt · die
  übrigen Punkte der Liste. Zweites Viererpaket entschieden am
  2026-12-24 (DECISIONS dieser Schicht → „Gutachten, zweites
  Viererpaket"), die vier Zeilen stehen direkt darunter. Den Rest hat
  Claude auf Isors Auftrag entschieden (DECISIONS → „Rest des
  Gutachtens"): a4, a5 und das verschwundene Ziel aus a8 sind gebaut
  und auf dem Nebenport geprobt (LOG, „Drei kleine Gutachten-Punkte
  gebaut"), neun Punkte stehen als Aufgabe weiter unten. **Offen:**
  Isors Blick auf diese Entscheidungen, danach die Liste ins Archiv.
- [ ] **Alert-Schlange mit Grenze und Bedienung** (Gutachten b5) —
  Obergrenze, „überspringen" und „leeren" als Knöpfe über den
  Befehls-Eingang. Gebaut am 2026-12-24 (DECISIONS dieser Schicht →
  „Zuschnitt von Sende-Grenze, Countdown und Alert-Schlange"), auf dem
  Nebenport geprobt (LOG, „Sende-Grenze, Countdown und Alert-Schlange
  gebaut"). **Offen:** nicht in `app` · Isors Test in OBS ·
  „überspringen" bei einem großen Alert mit Video · Regelprüfung.
- [ ] **Zeitgrenze beim Senden an eine Seite** (Gutachten b3) — eine
  Seite, die nicht annimmt, wird getrennt. Gebaut am 2026-12-24 in
  `OverlayClients.cs`, mit einer nachgebauten hängenden Seite geprobt
  (LOG, derselbe Eintrag). Erledigt den Randfall „hängt eine Seite
  beim Empfang" weiter unten. **Offen:** nicht in `app` ·
  Regelprüfung.
- [ ] **Seiten wandern beim Bau mit in `app`** (Gutachten b7) — die exe
  aus `app` zeigt nur ihre Kopie, die Probe liest den Arbeitsordner.
  Gebaut am 2026-12-24 in `Streamwerk.Hub.csproj`, `HubConfig.cs`,
  `HubHost.cs` (DECISIONS dieser Schicht → „Die exe entscheidet,
  welche Seiten sie zeigt"), auf dem Nebenport mit einem Wegwerf-Bau
  geprobt (LOG, „Seiten wandern beim Bau mit"). Liegt seit dem
  2026-12-24 gegen 01:14 in `app` (LOG, „Stand für den ersten Stream
  eingefroren"). **Offen:** Isors Start aus `app` und sein Blick, ob
  die Overlays in OBS aus der Kopie kommen · keine Regelprüfung durch
  einen Agenten.
- [ ] **Countdown aus den Einstellungen, Schreiben über Entwurfsdatei**
  (Gutachten b4) — gebaut am 2026-12-24 in `HubSettings.cs`,
  `StreamState.cs`, `HubHost.cs`, `scene.html`, `app.js`, auf dem
  Nebenport geprobt (LOG, derselbe Eintrag). Ein Neustart der Zentrale
  beendet jetzt einen laufenden Countdown. Berührt den geplanten
  Reiter „Einstellungen mit dem Countdown". **Offen:** nicht in `app`
  · Regelprüfung.
- [x] **Stand im Stream-Fenster prüfen** — das Fenster zeigt die
  Regel-Tabelle im Reiter „Alerts" (Isors Bericht vom 2026-12-23: Ton,
  Platz, Größe, Lautstärke und Video-Haken sind da, die Test-Knöpfe
  laufen). „LIVE" bei 1476 passt für Isor (LOG, „Neue exe und Isors
  Blick").
- [ ] **Aus dem Gutachten, nicht gebaut** — entschieden am 2026-12-24
  (DECISIONS dieser Schicht → „Rest des Gutachtens"), jeder Punkt ein
  eigener Baustein mit Design-Runde:
  Umzug der Ereignisleitung ohne Lücke (a6, vorher Twitchs Vorgabe am
  Original lesen) · ein Serverfehler von Twitch beim Start gilt als
  ungültiger Zugang, ein abgelehntes Thema bleibt bis zum Neuaufbau
  stumm (a8) · Start ohne Netz und neu anmelden ohne Neustart (b2) ·
  ein Besitzer für den Zustand, `HubHost.cs` teilen (b6, Naht 4) ·
  Tabelle der Ereignisarten statt Text in sechs Dateien (b9, Naht 2) ·
  gezieltes Senden an eine Seite (Naht 3) · Farben als Variablen-Datei
  (Naht 5) · Tests für die reinen Stücke (b8) · .NET 10 (b10, die
  Aussage zum Ende der Unterstützung erst am Original prüfen).
- [ ] **Zwei getrennte Schleifen** — Stream-Schleife fragt im Takt den
  Stream und misst, Kanal-Schleife fragt Follower und Ziele nach einer
  Meldung und alle 5 Minuten (DECISIONS dieser Schicht → „Nach der
  vierten Regelprüfung: zwei getrennte Schleifen, Hauptprotokoll
  bleibt"). Betrifft `HubHost.cs` und `StreamRecorder.cs`. Gebaut am
  2026-12-23, auf dem Nebenport offline und im Beobachtungsmodus
  geprobt (LOG, „Vierte Regelprüfung und Umbau"). Vom zweiten Prüf-Agenten gegengelesen, sein
  Fund und zwei Randfälle sind behoben (DECISIONS dieser Schicht →
  „Nach dem Gegenlesen des Umbaus"). Die exe mit zwei Schleifen läuft
  seit dem 2026-12-23 gegen 21:00 aus `app\` (LOG, „Neue exe und Isors
  Blick"). **Offen:** eine echte Meldung im eigenen Stream.
- [x] **Alte Protokolle beim Start löschen** — fertig, die exe liegt in
  `app\` (LOG, „Neue exe und Isors Blick"). Stand davor: nur Protokolle von
  Nebenports, die älter als 2 Tage sind (derselbe DECISIONS-Eintrag).
  Betrifft `HubLog.cs`. Gebaut am 2026-12-23, mit gealterten
  Probe-Dateien geprüft, der Satz in `LEITPLANKEN.md` ist nachgezogen
  (LOG, „Vierte Regelprüfung und Umbau"). **Offen:** die neue exe liegt
  noch nicht in `app\`.
- [ ] **Randfälle aus dem Gegenlesen des Umbaus** — vom 2026-12-23,
  keiner verletzt eine Regel, die meisten sind älter als der Umbau.
  Entschieden am 2026-12-24 (DECISIONS dieser Schicht → „Offene
  Randfälle"): „Plattenfehler beim Messen" und „hängt eine Seite beim
  Empfang" sind erledigt, die übrigen bleiben bekannter Stand und
  werden nicht gebaut. Die Liste, wie sie am 2026-12-23 stand: Während einer Fehlerpause wird „Stream
  läuft" nicht beachtet · bricht die Ereignisleitung in einer langen
  Wartezeit ab, gilt der schnelle Takt erst danach · eine Meldung spät
  im 2-s-Nachlauf wird mit abgeräumt · beim Start senden die Seiten
  kurz 0 Follower, wenn die Stream-Runde zuerst fertig ist · die
  verlorene Anmeldung erscheint offline bis zu 5 Minuten später · ein
  Plattenfehler beim Messen setzt „Twitch ok" auf falsch · im Probelauf
  kann ein Dateifehler einen Pfad mit fremder Stream-ID ins Protokoll
  schreiben · beim Beenden werden laufende Anfragen abgewartet ·
  `StreamRecorder.cs` liest Stream-ID und Dateipfad ohne Sperre, und
  eine gescheiterte Startzeile wird nicht nachgeholt · hängt eine Seite
  beim Empfang, steht nach der nächsten Sendung auch die Messung
  (`OverlayClients.cs`) · ein Titelwechsel kann eine Messlücke bis rund
  55 s erzeugen.
- [x] **Anzeige-Kleinigkeiten aus der vierten Regelprüfung** —
  entschieden am 2026-12-24 (DECISIONS dieser Schicht → „Offene
  Randfälle"): der erste Punkt ist mit a4 gebaut, das „LIVE"-Schild
  bleibt bewusst, wie es ist. Stand davor: das
  Fenster richtet sich nach Twitchs Liste, das HUD nach „auf Sendung";
  am Anfang und Ende eines Streams zeigen beide einige Minuten
  Verschiedenes (`app.js`) · fällt die Zentrale weg, bleibt das
  „LIVE"-Schild auf dem letzten Stand (`hud.html`). Notiert auf Isors
  Ja, nicht entschieden.
- [x] **Randfälle des dritten Prüflaufs** — entschieden am 2026-12-23
  (DECISIONS dieser Schicht → „Randfälle der dritten Regelprüfung"):
  zwei werden gebaut (die zwei Punkte direkt darüber), drei bleiben als
  bekannter Stand in `LEITPLANKEN.md`. Stand vor der Entscheidung:
  vom 2026-12-23 abends, die
  Punkte zu `StreamRecorder.cs` und `HubLog.cs` am Code nachgeprüft,
  nichts davon geändert. Der eine Fund
  („Maß halten", fester 30-s-Takt nach einem Fehler) ist am selben
  Abend behoben (DECISIONS dieser Schicht → „Nach der dritten
  Regelprüfung"), aber nicht auslösbar und deshalb ungeprobt.
  Eine Messzeile direkt nach einem Follow trägt die neue Follower-Zahl
  auf die Sekunde (`StreamRecorder.cs`, `Update`) · jede Runde fragt
  auch Follower und Ziele, die Twitch selbst meldet · ohne
  Ereignisleitung 30-s-Takt auch offline, und die Zugangsprüfung nach
  einem Fehler schon nach 5 statt 60 Minuten · ein hart beendeter
  Probelauf lässt fremde Daten im Wegwerf-Ordner, bis Streamwerk wieder
  startet · das Protokoll einer Nebenport-Instanz zählt seine zwei
  Starts je Port und kann lange liegen.
- [x] **Probe mit eigener Einstellungsdatei** — die Probe auf einem
  Nebenport teilt sich `settings.local.json` mit dem Hauptprogramm. Ein
  falscher Aufruf an die Probe ändert damit Isors Einstellungen; am
  2026-12-24 hat das nur die Rechteprüfung der App verhindert (LOG,
  „Übersicht und Reiter ‚Einstellungen'", Beinahe-Fehler). Erledigt am
  2026-12-24 mit `JsonStore.cs`: je Port eine eigene Datei (LOG,
  „Version 3.0, Fenster": die Probe schrieb nur `*.5511.local.json`).
- [ ] **Bau nach `app` nur bei geschlossenem Streamwerk** — ändern
  sich nur Seiten, läuft der Bau auch bei laufendem Programm durch und
  tauscht dessen Seiten (zweite Regelprüfung vom 2026-12-24). Bekannter
  Stand, nicht entschieden, ob der Bau das selbst verhindern soll.
- [ ] **Herkunft der Alert-Videos klären** — stammen sie aus dem
  gekauften Paket, dürfen sie in kein öffentliches Repo. Vor einer
  Veröffentlichung die Lizenz des Anbieters lesen (`LEITPLANKEN.md` →
  „Eigene oder lizenzierte Bilder").
- [ ] **Erster eigener Stream nach dem 23.12.** — zeigt, was sich nicht
  auslösen ließ: Start der Aufzeichnung über Twitchs Meldung, Ereignisse
  auf die Minute, stündliche Zugangsprüfung im Protokoll.
- [ ] **Echte Twitch-Meldung beobachten** — bisher nur über den
  Test-Schalter ausgelöst, noch kein echtes Ereignis gesehen.
- [ ] **Seitenfotos per Werkzeug mit Testdaten** — ein Skript, das
  die Seiten fotografiert und dabei nur erfundene Daten zeigt, etwa
  über einen Schalter in der Adresse, der Ticker und Zahlen mit
  Testwerten füllt. Jedes Foto für Vorlage, Prüfung oder Vergleich
  läuft darüber, nie mehr von Hand vom laufenden Fenster. Ohne
  Rückfrage aufgenommen, weil Wiederholungsfall (`Kern/STOERUNGEN.md`,
  „Zuschauer-Name erneut in Seitenfotos, Wiederholungsfall", 2026-12-24;
  davor „Zuschauer-Name in Vorlagen-Bildern auf der Platte",
  2026-12-23, Isors Ja vom selben Tag zur Vorgänger-Aufgabe
  „Vorlagen-Fotos nur mit Testdaten", die hierin aufgeht). Zu klären
  beim Bau: ob der Satz dazu in `LEITPLANKEN.md` bei „Keine Namen auf
  der Platte" ergänzt wird.
- [ ] **Prüfblatt des Generators in voller Größe** — `weihnachten_ebene.py`
  schreibt mit `--proof` zusätzlich ein Blatt, das jede Stelle, an der
  Schmuck auf einem Rahmen oder in einem lebenden Feld liegt, in voller
  Größe neben das Original stellt, dazu die Abweichungskarte. Angesehen
  wird dieses Blatt, bevor ein Abnahmebild an Isor geht. Ohne Rückfrage
  aufgenommen, weil Wiederholungsfall (`Kern/STOERUNGEN.md`,
  „Abnahmebild am verkleinerten Bild geprüft, Wiederholungsfall",
  2026-12-24).
- [ ] **Begriff „Fertig-Linie" ist doppelt belegt** — im Glossar meint
  er ein Datum je Pathmakers-Meilenstein, in `LEITPLANKEN.md` dieser
  Schicht eine Prüfliste. Befund vom 2026-12-23, beim Glossar-Nachzug
  bemerkt; einer der beiden braucht einen anderen Namen.
- [ ] **Version 3.0, Rest aus dem Nacht-Plan** — `HubHost` aufteilen ·
  Start ohne Netz (heute endet die Anmeldung dann als ungültig) ·
  Tests ohne fremde Pakete · `scene.html` und Stream-Liste sparsamer.
  Nicht gebaut wegen des Stillstands (`Kern/STOERUNGEN.md`,
  „Nacht-Auftrag stand sieben Stunden still").
- [x] **Version 3.0, offene Funde der Prüfrunde 2** — Fokus bleibt
  nach einem Klick nicht auf der Taste (Bühne, Kontrollpult) · Löschen
  nach Rückfrage kann ins Leere gehen · „Zeigen" kurz nach dem Tippen
  nimmt den alten Text · Bühne nutzt breite Fenster schlecht · Seite
  „Einstellungen" ist dünn (LOG, „Prüfrunde 2 und ihre Korrekturen").
  Erledigt am 2026-12-24 mit dem Umbau zu Version 3.5.
- [ ] **Version 3.5, bekannt und nicht behoben** — eine gelöschte
  Zähler-Kennung kann im selben Speichern neu vergeben werden
  (`HubStage.cs`) · steht die Zentrale, bleiben Schild und Abstimmung
  im Bild, bis sie wieder läuft · die Balken der Abstimmung springen
  statt zu gleiten · langer Zusatztext im kleinen Alert überlappt
  einen langen Namen · möglicher doppelter Alert-Ton, wenn in OBS zwei
  Browser-Quellen ihren Ton selbst spielen (in OBS nachsehen) · eine
  Taste aus dem Spiel gibt keinen Ton als Beweis, dass sie ankam ·
  nach „Titel senden" zeigt die Karte offline den neuen Titel nicht,
  und bei einem ungenauen Spielnamen nimmt Twitch den ersten Treffer,
  ohne dass das Fenster ihn nennt · kein Hinweis „Schild noch im Bild"
  nach einer Pause · verlorene Bilder zählen seit Stream-Beginn, die
  Warnung bleibt länger als das Problem · Seiten aus Version 3.0 laden
  sich beim Wechsel der Version nicht selbst neu, erst Seiten ab 3.5
  tun das (nach dem ersten Start von 3.5 die Browser-Quellen in OBS
  einmal aktualisieren). Befunde vom 2026-12-24 (LOG, „Version 3.5,
  Prüfrunde 1", „Prüfrunde 5", „Prüfrunde 7" und „Prüfrunde 9").
- [ ] **Regel „Bot ohne Spam", strenge Lesart gebaut** — seit Version
  3.5 schreibt eine Kanalpunkte-Belohnung nie in den Chat, ein Ablauf
  sendet höchstens 3 Chatzeilen, und ein Ablauf, den ein Chat-Wort
  oder eine Belohnung startet, schreibt gar nicht. Von Claude
  entschieden am 2026-12-24 (LOG, „Version 3.5, Prüfrunde 1" und
  „Prüfrunde 2"). **Offen:** Isors Blick, ob er das so will, und ob
  der Wortlaut in `LEITPLANKEN.md` das deutlicher sagen soll · seine
  Entscheidung, ob Zuschauer über eine Regel Titel, Abstimmung oder
  Vorhersage auslösen dürfen (heute ja, wenn er es so einrichtet).
- [ ] **Begriff „Bühne" ist doppelt belegt** — im Glossar meint er
  einen Pathmakers-Begriff, in Streamwerk die Ebene mit Bauchbinde,
  Laufschrift und Zählern. Befund vom 2026-12-24.
