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
- [ ] **Alert-Blatt mit Ton** — in Arbeit (DECISIONS dieser Schicht →
  „2026-12-23 — Eigenes Alert-Blatt mit Ton, OBS-Umbau"). Stand je
  Schritt, Beleg: LOG, drei Einträge vom 2026-12-23 abends.
  1. Erledigt: eigene Seite `alerts.html`, `hud.html` und `scene.html`
     zeigen keine Alerts mehr.
  2. Erledigt: Ton-Ordner `overlay\assets\sounds` mit sechs MP3, von
     Git ausgenommen. Die Töne „Donation" und „Host" haben keine eigene
     Meldungsart und sind frei zuzuordnen.
  3. **Offen, nicht mehr einzeln bauen:** Der Ton geht im Baustein
     „Alert-Regel je Meldungsart" auf (unten). Bis dahin sind die
     Streamwerk-Alerts stumm.
  4. Erledigt und vorgezogen: OBS-Umbau der Sammlung „Streamwerk"
     (DECISIONS → „OBS-Umbau vorgezogen, per Skript über das Terminal").
     Die Sammlung „Neuer Versuch" ist unberührt.
  5. **Offen:** dritter Lauf des Prüf-Agenten (`LEITPLANKEN.md`), nach
     dem Ton. Ebenso offen aus der Fertig-Linie: Isors Durchgang.
- [ ] **Alert-Regel je Meldungsart** — als Nächstes dran, **erst
  Design-Runde, dann bauen** (Isors Wünsche vom 2026-12-23 abends). Je
  Meldungsart eine Regel statt verstreuter Einstellungen: Größe · Platz
  oben oder unten, getrennt von der Größe · Ton oder kein Ton ·
  Lautstärke · Animation. Bits in Stufen nach Menge: ab 100 klein oben,
  ab 1000 mittel, ab 2000 groß. Isor zu „groß": nur einen Tick größer
  als die Abos; heute ist es knapp die dreifache Fläche. Vorschlag von
  Claude für den Ton, noch ohne Isors Ja: Tonliste aus dem Ordner
  lesen, Gesamtlautstärke, „Probehören" je Zeile ohne Alert im Stream.
- [ ] **HUD-Leiste: Chat und Quests tauschen** — Isors Vorschlag vom
  2026-12-23: Chat in die Mitte neben die Kamera, Quests und Follower
  nach links. Claudes Einschätzung: sinnvoll, beide Felder sind fast
  gleich breit. Zieht nach sich: drei Positionen in `hud.css`, die
  Chat-Quelle in OBS in Zocken und Dev, und die Frage, wo die kleine
  Meldung dann sitzt. Noch nicht entschieden.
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
- [ ] **Stand im Stream-Fenster prüfen** — ob das Streamwerk-Fenster
  die Auswahl „mittlerer Alert" zeigt oder noch die alte Fassung aus
  dem Zwischenspeicher (dann einmal Strg+F5), und ob „LIVE" bei 1476
  für Isor passt.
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
