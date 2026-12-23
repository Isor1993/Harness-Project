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
- [ ] **Alert-Regel je Meldungsart** — gebaut am 2026-12-23 abends
  (DECISIONS dieser Schicht → „2026-12-23 — Alert-Regel je Meldungsart,
  Bits in Stufen, Ton"; `HubSettings.cs`, `HubHost.cs`, `alerts.js`,
  `hud.css`, Reiter „Alerts" in `app.html` und `app.js`). Auf dem
  Nebenport geprobt, Beleg im LOG. Isors Test am 2026-12-23: passt, die
  Tabelle ist im Fenster, die Test-Knöpfe laufen (LOG, „Isors Test und
  Design-Runde"). Die Töne will er später durch eigene ersetzen (Punkt
  „Eigene Töne" unten). **Offen:** Bits ab 1000 und ab 2000 sind nicht
  ausgelöst worden · die letzte Korrektur (Tabelle scrollt im schmalen
  Fenster) ist ungeprobt.
- [ ] **Kleine Meldung in Start, Pause und Ende unter den Ticker** —
  entschieden am 2026-12-23 (DECISIONS dieser Schicht → „Platz ‚unten'
  sitzt bei den Quests, Chat rückt in die Mitte"): klein mit Platz
  „unten" bei 130/954, Mittel und Groß in diesen Szenen immer oben.
  Betrifft das Szenen-Layout in `alerts.html` und die Platzwahl in
  `alerts.js`. Gebaut am 2026-12-23, auf dem Nebenport in allen drei
  Szenen gemessen (LOG, „Fünf Blöcke gebaut"). **Offen:** Isors Blick
  in OBS.
- [ ] **HUD-Leiste: Chat und Quests tauschen** — entschieden am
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
  „Fünf Blöcke gebaut"). **Offen:** der Weg über Twitchs Meldungen
  „Stream läuft" und „Stream beendet", den zeigt erst ein eigener
  Stream.
- [ ] **Spalte „Animation" in der Regel-Tabelle** — entschieden am
  2026-12-23 (DECISIONS dieser Schicht → „Spalte ‚Animation' statt
  ‚Video', Haken nur wo er wirkt"). Betrifft den Reiter „Alerts" in
  `app.html` und `app.js`.
  Gebaut am 2026-12-23, auf dem Nebenport geprüft (LOG, „Fünf Blöcke
  gebaut"). **Offen:** Isors Blick ins Fenster.
- [ ] **Start-Reihenfolge absichern** — Isors Punkt vom 2026-12-23:
  Heute muss erst Streamwerk laufen, dann OBS. Claudes Lesart, in OBS
  nicht nachgestellt: Startet OBS zuerst, lädt die Browser-Quelle
  nichts und versucht es nicht erneut; die Wiederverbindung in
  `live.js` greift nur bei einer schon geladenen Seite. Wege für die
  Design-Runde: lokale Warte-Seite je Quelle, die auf die Zentrale
  wartet · Streamwerk startet OBS mit · Streamwerk lässt OBS über
  dessen Fernsteuerung neu laden. Noch nicht entworfen.
- [ ] **Eigene Töne** — Isors Wunsch vom 2026-12-23: die Töne aus dem
  gekauften Paket später durch eigene ersetzen. Wie sie entstehen, ist
  offen. Noch nicht entworfen.
- [ ] **Aufbau des Fensters** — Isors Vorgabe vom 2026-12-23: modern,
  übersichtlich, professionell, Reiter mit klarem Sinn; unten ein
  Trenner „Einstellungen" mit je einem Eintrag pro Bereich. Gilt auch
  für den Reiter „Aufbau": mehr als Kästen mit Pfeilen. Eigene
  Design-Runde; dazu ein Agent, der Vorbilder guter Bedienoberflächen
  sammelt. Für Grafiken und Töne steht bei Bedarf Isors ChatGPT-Abo
  bereit.
- [ ] **Reiter „Aufbau"** — vierter Bereich im Fenster: lebende Karte
  des Programms mit echten Dateinamen, eine Meldung läuft sichtbar durch
  die Stationen (DECISIONS dieser Schicht → „2026-12-23 — Reiter
  ‚Aufbau' als lebende Karte"). Muss die Regel „Nichts Geheimes im Bild"
  halten (`LEITPLANKEN.md`). Noch nicht entworfen.
- [ ] **Code-Runden** — Isor geht den Bestand mit Claude durch, eine
  Runde je Station der Karte, beginnend mit `HubHost.cs`.
- [ ] **Eigener Chat** — Chat als eigene Anzeige; bringt nebenbei die
  Chatter-Zahl für die Statistik. Braucht ein neues Leserecht. Noch
  nicht entworfen. Vorher das Original des Entwickler-Vertrags neu lesen
  (`LEITPLANKEN.md` → „Chat nur live").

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
  veraltet.
- [ ] **Stand im Stream-Fenster prüfen** — das Fenster zeigt die
  Regel-Tabelle im Reiter „Alerts" (Isors Bericht vom 2026-12-23: Ton,
  Platz, Größe, Lautstärke und Video-Haken sind da, die Test-Knöpfe
  laufen). **Offen:** ob „LIVE" bei 1476 für Isor passt.
- [ ] **Zwei getrennte Schleifen** — Stream-Schleife fragt im Takt den
  Stream und misst, Kanal-Schleife fragt Follower und Ziele nach einer
  Meldung und alle 5 Minuten (DECISIONS dieser Schicht → „Nach der
  vierten Regelprüfung: zwei getrennte Schleifen, Hauptprotokoll
  bleibt"). Betrifft `HubHost.cs` und `StreamRecorder.cs`. Gebaut am
  2026-12-23, auf dem Nebenport offline und im Beobachtungsmodus
  geprobt (LOG, „Vierte Regelprüfung und Umbau"). Vom zweiten Prüf-Agenten gegengelesen, sein
  Fund und zwei Randfälle sind behoben (DECISIONS dieser Schicht →
  „Nach dem Gegenlesen des Umbaus"). **Offen:** die neue exe liegt noch
  nicht in `app\`, dort läuft die Fassung von 19:34 mit einer Schleife
  · eine echte Meldung im eigenen Stream.
- [ ] **Alte Protokolle beim Start löschen** — nur Protokolle von
  Nebenports, die älter als 2 Tage sind (derselbe DECISIONS-Eintrag).
  Betrifft `HubLog.cs`. Gebaut am 2026-12-23, mit gealterten
  Probe-Dateien geprüft, der Satz in `LEITPLANKEN.md` ist nachgezogen
  (LOG, „Vierte Regelprüfung und Umbau"). **Offen:** die neue exe liegt
  noch nicht in `app\`.
- [ ] **Randfälle aus dem Gegenlesen des Umbaus** — vom 2026-12-23,
  keiner verletzt eine Regel, die meisten sind älter als der Umbau.
  Isor entscheidet je Punkt. Während einer Fehlerpause wird „Stream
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
- [ ] **Anzeige-Kleinigkeiten aus der vierten Regelprüfung** — das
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
- [ ] **Herkunft der Alert-Videos klären** — stammen sie aus dem
  gekauften Paket, dürfen sie in kein öffentliches Repo. Vor einer
  Veröffentlichung die Lizenz des Anbieters lesen (`LEITPLANKEN.md` →
  „Eigene oder lizenzierte Bilder").
- [ ] **Erster eigener Stream nach dem 23.12.** — zeigt, was sich nicht
  auslösen ließ: Start der Aufzeichnung über Twitchs Meldung, Ereignisse
  auf die Minute, stündliche Zugangsprüfung im Protokoll.
- [ ] **Echte Twitch-Meldung beobachten** — bisher nur über den
  Test-Schalter ausgelöst, noch kein echtes Ereignis gesehen.
- [ ] **Begriff „Fertig-Linie" ist doppelt belegt** — im Glossar meint
  er ein Datum je Pathmakers-Meilenstein, in `LEITPLANKEN.md` dieser
  Schicht eine Prüfliste. Befund vom 2026-12-23, beim Glossar-Nachzug
  bemerkt; einer der beiden braucht einen anderen Namen.
