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
- [ ] **Alert-Blatt mit Ton** — als Nächstes dran (DECISIONS dieser
  Schicht → „2026-12-23 — Eigenes Alert-Blatt mit Ton, OBS-Umbau").
  Schritte, je mit Isors Go:
  1. Eigene Seite nur für Alerts; `hud.html` und `scene.html` zeigen
     dann keine mehr (heute binden beide `alerts.js` ein).
  2. Ton-Ordner neben den Bildern, von Git ignoriert. Die Töne liegen im
     gekauften Paket im Eingang des Datenbaums (Ordner `Alert-Sounds`,
     sechs Töne als MP3 und WAV).
  3. Reiter „Alerts": je Meldungsart Tondatei oder „kein Ton",
     Gesamtlautstärke, Knopf „Probehören". Dauer und Größe gibt es schon.
  4. OBS-Umbau in der Szenensammlung „Streamwerk", bei geschlossenem
     OBS und nach einer Kopie von Sammlung und Profil ins Lösch-Archiv:
     Quelle „Streamwerk Alerts" je Szene direkt über „Twitch Alerts",
     mit Ton über OBS; „Twitch Alerts" nur ausblenden. Ausgabe
     1920×1080, Video-Bitrate 5800. Die Sammlung „Neuer Versuch" bleibt
     als Rückfall ohne Streamwerk unberührt.
  5. Dritter Lauf des Prüf-Agenten (`LEITPLANKEN.md`).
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

- [ ] **Ziel-Alerts laufen doppelt** — Twitch und Streamwerk melden
  dasselbe Ziel; eine der beiden Meldungen muss weichen. Erledigt sich
  mit dem Baustein „Alert-Blatt mit Ton"; bis dahin lassen sich die
  beiden Ziel-Meldungen im Reiter „Alerts" auf „aus" stellen.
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
