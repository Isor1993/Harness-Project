# LOG.md — Chronik Streamwerk

Ownership: Nur was wann passiert ist — datierte Ereignisse, älteste
oben. Eine **Chronik**: Einträge werden nie geändert oder gekürzt, nur
ergänzt. Was als Nächstes kommt, steht in der ROADMAP dieser Schicht;
warum Streamwerk so gebaut ist, in den DECISIONS; die Lern-Rubriken
stehen in `Kern/LERNLOG.md`.
Format: Ereignisse als `- JJJJ-MM-TT — Ereignis (1–3 Sätze)`.

- 2026-12-22 — Streamwerk gebaut bis V 0.0003, noch ohne eigene Schicht:
  Zentrale, Quest-HUD, Szenen, Alerts und Kontrollpult. Der Bericht
  dazu steht im STREAMLOG unter „2026-12-22 (abends) — Streamwerk:
  eigenes System statt Twitch-Widgets".
- 2026-12-22 — Schicht angelegt, nachts in einer neuen Session:
  DECISIONS, ROADMAP und LOG unter `Projekte/Streamwerk/`, Marke
  `PROJEKT_STREAMWERK` in `Kern/PFADE.md`. Die offenen Code-Punkte aus
  dem STREAMLOG sind in die ROADMAP dieser Schicht übernommen.
- 2026-12-22 — Statistik-Sammler und eigenes Fenster gebaut, in
  derselben Session: Die Zentrale schreibt je Stream eine Messdatei und
  läuft jetzt als `Streamwerk.exe` mit eigenem Fenster. Beides als
  zweite Instanz auf einem Nebenport geprobt, Isors laufende Zentrale
  blieb dabei unberührt; der erste eigene Start und der erste eigene
  Stream stehen aus (ROADMAP dieser Schicht).
- 2026-12-22 — Umstieg und neue Oberfläche, kurz vor Mitternacht: Isors
  alte Zentrale auf sein Ja beendet, Streamwerk läuft seither aus der
  exe. Dazu die Oberfläche mit Seitenleiste (Übersicht, Streams, Alerts)
  und die erste Fassung der Auswertung gebaut; alle Seiten im Browser
  durchgesehen, OBS meldete sich mit sechs Overlay-Seiten an.
- 2026-12-23 — Last gemessen und Entwickler-Vertrag gelesen: Streamwerk
  braucht im Leerlauf 0,05 % der CPU und rund 290 MB. Zwei Stellen
  rechtlich bereinigt (keine Namen mehr in Dateien, Testmodus als
  Wegwerf-Ordner), Probe-Bau ohne Fehler, noch nicht gelaufen. Die
  Probe-Datei des fremden Streams liegt im Lösch-Archiv. Isor hat
  Streamwerk um 09:50 erstmals selbst gestartet.
- 2026-12-23 — Erste Regelprüfung und Behebung, mittags: Der
  Prüf-Agent meldete neun Funde, der wichtigste ein möglicher Absturz
  bei hängender Twitch-Abfrage. Die Funde 1 bis 8 sind auf Isors Ja
  behoben (DECISIONS dieser Schicht), `LEITPLANKEN.md` trägt neu die
  Regel „Zugang stündlich prüfen". Bau ohne Warnung, Probe auf dem
  Nebenport, Türkontrolle mit neun Anfragen geprüft, Streamwerk läuft
  seit 13:44 mit dem Neubau. Der zweite Prüflauf fand keinen Weg eines
  Namens auf die Platte, meldete aber zehn weitere Punkte; sie liegen
  bei Isor, geändert ist dazu nichts. Nebenbei nachgelesen: OBS sendet
  1280×720 mit 6000 kbps.
- 2026-12-23 — Zweite Behebungsrunde, früher Nachmittag: Neun Punkte
  des zweiten Prüflaufs auf Isors Ja behoben (DECISIONS dieser
  Schicht). Bau ohne Warnung, Probe auf dem Nebenport, Aufräumen alter
  Probe-Dateien mit erfundenen Dateien geprüft, Streamwerk läuft seit
  14:14 mit dem Neubau. Nicht auslösbar und deshalb ungeprüft: hängende
  Abfrage, entzogene Anmeldung, stündliche Prüfung. Offen bei Isor: der
  Weg für Alert-Ton und Alert-Einstellungen.
- 2026-12-23 — Ereigniszeiten auf die Minute, nachmittags: Isors
  Entscheidung zum letzten Fund umgesetzt, Bau ohne Warnung, Streamwerk
  neu gestartet. Ungeprüft bis zum ersten echten Ereignis in einem
  eigenen Stream. Nebenbei geklärt: Twitchs Meldung „Bitrate zu hoch"
  passt zu 6000 kbps Video plus 160 kbps Ton; ein Test mit 5700 ist
  vorgeschlagen, nicht gemacht.
- 2026-12-23 — Meldungen statt Abfragen, nachmittags: Isors Vorschlag
  umgesetzt (DECISIONS dieser Schicht → „Twitch meldet, Streamwerk
  fragt nur noch das Nötige"). Bau ohne Warnung; in der Probe nahm
  Twitch alle zwölf Abos an, das Hauptfenster wechselte 5 Sekunden nach
  dem Start auf den 5-Minuten-Takt. Ungeprüft bis zum ersten eigenen
  Stream: ob die Meldung „Stream läuft" die Aufzeichnung rechtzeitig
  startet. Isor hat zuvor um 15:50 die Test-Knöpfe durchgedrückt.
- 2026-12-23 — Schnitt vor dem nächsten Baustein, später Nachmittag:
  OBS-Aufbau gelesen und mit Isor geklärt, wer was entscheidet. Der
  Baustein „Alert-Blatt mit Ton" steht mit allen Entscheidungen in der
  ROADMAP dieser Schicht, gebaut ist davon nichts. Isor schneidet die
  Session bei 68 % Kontext.
- 2026-12-23 — Alert-Blatt und OBS-Umbau, abends: Schritte 1, 2 und 4
  des Bausteins gebaut. Eigene Seite `alerts.html`, auf dem Nebenport
  geprobt; Ton-Ordner mit sechs MP3 aus dem gekauften Paket, von Git
  ausgenommen; OBS-Sammlung „Streamwerk" per Skript umgebaut und in OBS
  je Szene geprüft, Ausgabe 1920×1080 bei 5800 kbps. OBS hat die
  Sammlung um 17:19 selbst gespeichert, der Umbau stand darin.
- 2026-12-23 — Zwischenspeicher-Fehler gefunden und behoben, abends:
  OBS zeigte zweimal einen alten Stand (erst das „LIVE"-Schild, dann
  die Alert-Logik), obwohl die Zentrale den neuen auslieferte. Isor
  fand den zweiten Fall beim Durchdrücken der Test-Knöpfe: Abo und Bits
  kamen klein unten statt mittel oben. Behoben mit „no-cache" in der
  Zentrale und einmal „Cache aktualisieren" an der Quelle in OBS; die
  Probe im frischen Browser hatte den Fehler nicht gezeigt.
- 2026-12-23 — Drei Alert-Stufen und Kamera-Rahmen, abends: Stufe
  „mittel" gebaut, Aufteilung nach Isor, auf dem Nebenport und in OBS
  geprüft. Abzeichen am Kamera-Rahmen entfernt, „LIVE" bei 1476 links
  im Rahmen. Streamwerk zweimal neu gebaut und neu gestartet, zuletzt
  17:28, jeweils ohne Warnung. Offen geblieben: Schritt 3 (Ton) und
  Schritt 5 (Prüf-Agent). Isor schneidet die Session bei 76 % Kontext.
- 2026-12-23 — Abend-Doku zurückgeholt, abends: Im Harness-Repo hatte
  der Commit „Update V 0.0131" die Doku des Abends wieder entfernt
  (sieben Dateien, Stand danach zeilengleich mit 0.0130). Auf Isors Ja
  aus dem Commit davor zurückgeholt, nichts committet.
- 2026-12-23 — Alert-Regel je Meldungsart und Ton, abends: Auf Isors
  „mach so, wie du denkst" entschieden und gebaut (DECISIONS dieser
  Schicht). Bau ohne Warnung. Auf dem Nebenport per Bildschirmfoto
  geprüft: alle drei Größen oben und unten, Bits mit 50 und 150, Stil
  „Figur", Szene „Start", Regel-Tabelle im Fenster. Gemessen: der Ton
  startet mit der gewählten Datei bei 80 % und ist 1 s nach dem Ende
  der Meldung still. Töne über die Tabelle zugeordnet, exe nach `app\`
  veröffentlicht. Streamwerk und OBS waren die ganze Zeit aus, der Ton
  in OBS ist also ungeprüft. Beim Test lief ein Ton einmal rund 5 s
  über Isors PC-Ausgabe.
- 2026-12-23 — Dritte Regelprüfung, abends: Der Prüf-Agent las den
  ganzen Bestand gegen `LEITPLANKEN.md`: ein Fund bei „Maß halten",
  fünf Randfälle, zwölf Regeln halten, die Herkunft der Bilder war
  nicht prüfbar. Fund und zwei Randfälle am Code nachgeprüft. Geändert
  ist nichts, die Punkte stehen in der ROADMAP dieser Schicht.
- 2026-12-23 — Fund „Maß halten" behoben, abends: Auf Isors Ja wartet
  die Zentrale nach einer gescheiterten Runde den laufenden Takt
  (DECISIONS dieser Schicht). Bau ohne Fehler, exe nach `app\`
  veröffentlicht um 18:32. Nicht gestartet und nicht geprobt: OBS lief
  inzwischen, und der Fehlerfall lässt sich nicht gezielt auslösen.
- 2026-12-23 — Isors Test und Design-Runde, abends: Isor hat
  Alert-Regel und Ton geprüft: Regel-Tabelle im Fenster, Test-Knöpfe
  laufen, Ton in OBS gehört. Seine zwei Funde: Die kleine Meldung deckt
  in Start, Pause und Ende das Bild, und „LIVE" steht auch offline im
  Bild. Daraus und aus den Randfällen der dritten Regelprüfung vier
  Einträge in den DECISIONS dieser Schicht, zwei neue bekannte Stände
  in `LEITPLANKEN.md`. Am Code nichts geändert. Danach Wechsel des
  Abschnitts zu Development.
- 2026-12-23 — Fünf Blöcke gebaut, abends: Kleine Meldung in Start,
  Pause und Ende unter dem Ticker (gemessen 130 bis 830, 954 bis 1038),
  Mittel und Groß dort immer oben. „LIVE"-Schild folgt der neuen Angabe
  „auf Sendung": offline unsichtbar, im Beobachtungsmodus sichtbar.
  Spalte „Animation" mit Haken nur bei „Ziel gestartet" und „Ziel
  erreicht". Zwei Sorten Runden: vier Messzeilen im Abstand von 30,2 s,
  die Ereignis-Runde 5 s nach dem Start schrieb keine. Alte Protokolle:
  eine drei Tage alte Probe-Datei war nach dem Start weg, eine frische
  blieb. Chat und Quests getauscht (Quests 24 bis 724, Chat 748 bis
  1438), Chat-Quelle in Zocken und Dev per Skript von 50/882 nach
  774/882. Bau jedes Mal ohne Warnung, exe nach `app\` veröffentlicht.
  Isor hatte Streamwerk und OBS dafür geschlossen. Ungeprüft: alles in
  OBS selbst und die Wege über echte Twitch-Meldungen.
- 2026-12-23 — Vierte Regelprüfung und Umbau, abends: Der Prüf-Agent
  las die fünf Blöcke gegen `LEITPLANKEN.md`: kein Fund, elf Regeln
  halten, aber zwei Fehler und mehrere Randfälle in der neuen
  Runden-Schleife und im Löschen der Protokolle; am Code nachgeprüft.
  Auf Isors Wahl umgebaut zu zwei getrennten Schleifen (DECISIONS
  dieser Schicht). Bau ohne Warnung. Probe auf dem Nebenport: im
  Beobachtungsmodus Messzeilen bei 0, 33,4 und 63,6 s (die Meldung
  „Leitung steht" weckte die Stream-Schleife einmal), die erste ohne
  Follower-Zahl, weil die Kanal-Schleife noch nicht geantwortet hatte;
  offline wechselte der Takt 3 s nach dem Start von 30 auf 300 s. Zwei
  drei Tage alte Nebenport-Protokolle waren nach dem Start weg, das
  gleich alte Vorgänger-Protokoll der Hauptinstanz blieb. Drei Sätze in
  `LEITPLANKEN.md` nachgezogen. Isors Streamwerk lief währenddessen mit
  der exe von 19:34, die neue liegt noch nicht in `app\`.
- 2026-12-23 — Gegenlesen des Umbaus, abends: Ein zweiter Prüf-Agent
  las die zwei Schleifen: ein Fund bei „Maß halten", dreizehn
  Randfälle, sonst hält der Umbau. Auf Isors Ja drei Stellen behoben
  (DECISIONS dieser Schicht), Bau ohne Warnung. Probe auf dem Nebenport:
  Zustand kommt an, ein drei Tage altes Nebenport-Protokoll war nach
  dem Start weg, eine gleich alte Datei ohne Portnummer blieb. Isors
  Streamwerk lief bis zum Session-Ende, in `app\` liegt deshalb weiter
  die exe von 19:34.
- 2026-12-23 — Neue exe und Isors Blick, gegen 21:00 in einer neuen
  Session: Streamwerk regulär geschlossen, exe mit den zwei Schleifen
  nach `app\` veröffentlicht (Bau ohne Warnung) und neu gestartet; im
  Protokoll steht der Takt der Stream-Schleife, sechs Seiten verbanden
  sich von selbst wieder. Isors Blick in OBS und ins Fenster: Chat im
  Rahmen, kleine Meldung unter dem Ticker, Spalte „Animation" samt
  Scrollen im schmalen Fenster und das „LIVE"-Schild passen. Die
  Bits-Stufen ab 1000 und ab 2000 hatte er um 20:09 selbst ausgelöst
  (Test-Bits 1111 und 2222 im Protokoll), auch sie passen.
- 2026-12-23 — OBS-Fernsteuerung Stufe 1, gegen 21:30: `ObsRemote.cs`
  neu, Anschluss in `HubHost.cs`, `OverlayClients.cs`, `StreamState.cs`,
  `live.js`, `app.html`, `app.js` (DECISIONS dieser Schicht). Bau ohne
  Warnung. Probe auf dem Nebenport: bei ausgeschalteter Fernsteuerung
  meldet der Status „off". Danach auf Isors Ja OBS geschlossen, den
  Schalter in OBS' Einstellungsdatei per Skript eingeschaltet
  (Passwortschutz blieb an), exe nach `app\` veröffentlicht. Echter
  Fall: OBS um 21:31:39 zuerst gestartet, die Probe-Instanz verband
  sich um 21:31:42 und las die Szene „Ende"; Streamwerk um 21:32:12
  gestartet, verbunden um 21:32:13, um 21:32:19 sechs Quellen neu
  geladen, danach 6 Overlays verbunden und kein weiteres Neuladen. Die
  Zentrale belegte danach 37 MB. Ungeprüft: Passwort abgelehnt, in OBS
  beendete Sitzung, eine Quelle, die leer bleibt.
- 2026-12-23 — Neutrales Gutachten, gegen 21:00 bis 21:30: Ein
  unabhängiger Agent las den ganzen Code ohne Claudes Urteil: kein
  Verstoß gegen `LEITPLANKEN.md`, acht Fehler-Punkte, zehn
  Entwurfs-Schwächen, fünf Nähte für das Ziel „Steuerzentrale". Die
  Befunde stehen in `_HARNESS_Streamwerk_Gutachten.md` in der
  Repo-Wurzel, mit dem Stand der Nachprüfung je Punkt. Entschieden ist
  dazu noch nichts.
- 2026-12-23 — Erstes Viererpaket aus dem Gutachten gebaut, gegen
  21:40: auf Isors Wahl alle vier. Alert-Leitung als eigene Zeile im
  Fenster (`TwitchEvents.cs`, `HubHost.cs`, `StreamState.cs`,
  `app.html`, `app.js`). Alert-Schlange läuft nach einem Fehler weiter
  und nimmt nur bekannte Arten (`alerts.js`). Ein abgelaufener
  Countdown wird beim Start verworfen (`HubHost.cs`). Ein Schreibfehler
  der Stream-Datei bleibt im Recorder und wird getrennt gemeldet
  (`StreamRecorder.cs`). Bau ohne Warnung. Probe auf dem Nebenport im
  Beobachtungsmodus: Alert-Leitung „steht" nach 3 s; Stream-Datei 32 s
  gesperrt, währenddessen „Twitch ok" weiter wahr und „Statistik wird
  nicht geschrieben" gemeldet, danach wieder gut, eine Messzeile
  verloren. Im Browser: nach einer unbekannten Art und nach einer
  absichtlich zerstörten Meldung erschien die nächste Meldung. Nicht
  auslösbar und ungeprobt: der verworfene Countdown. exe nach `app\`
  veröffentlicht und um 21:42 gestartet; OBS lief weiter, keine Quelle
  wurde neu geladen.
- 2026-12-23 — Regelprüfung der OBS-Fernsteuerung, bis gegen 21:45:
  Der Prüf-Agent las Stufe 1 gegen `LEITPLANKEN.md`: kein
  Regelverstoß, keine Verklemmung, kein Weg für das Passwort nach
  außen. Ein Fund mittleren Gewichts (eine Vorschau oder ein
  Browser-Tab mit derselben Seite verdeckt eine leere OBS-Quelle) und
  sechs kleine. Am Code noch nichts dazu geändert.
- 2026-12-23 — Vier Punkte der Regelprüfung behoben, gegen 21:50: auf
  Isors Wahl. Eine Seite meldet sich nur noch, wenn sie in OBS läuft
  (`window.obsstudio`), und nur solche Seiten zählen als Overlay und
  als „verbunden" (`live.js`, `OverlayClients.cs`, `HubHost.cs`); die
  Kennung „Fenster" in `app.html` entfällt damit. Der Neulade-Zähler
  überlebt Verbindungsabbrüche, eine abgelehnte Anfrage bricht die
  Runde nicht mehr ab, jeder Fehlerweg schreibt eine Protokollzeile,
  neuer Zustand „gestört" (`ObsRemote.cs`, `app.js`). Satz zum
  OBS-Passwort in `LEITPLANKEN.md` bei „Schlüssel geheim". Bau ohne
  Warnung. Echter Fall erneut: OBS um 21:48:13 zuerst, Streamwerk um
  21:48:36, um 21:48:42 sechs Quellen neu geladen, danach 6 Overlays.
  Gegenprobe: HUD zusätzlich in einem Browser-Tab geöffnet, die Seite
  verband sich, die Zahl blieb bei 6, kein weiteres Neuladen. Nicht auf
  dem Nebenport geprobt, weil der Weg nur mit OBS-Quellen des eigenen
  Ports läuft; Isor war offline. Ungeprobt bleiben „gestört",
  abgelehntes Passwort und beendete Sitzung.
- 2026-12-23 — **Weihnachtsversion: entworfen, Generator für die
  Schmuck-Ebene gebaut (Block 1 von 5).** Entwurf: fünf Knowledge-Seiten
  (OBS fernsteuern · Seite erkennt OBS · lokale Schnittstelle sperren ·
  Bild-Differenz als Schmuck-Ebene · Aufträge an ein Bildwerkzeug),
  Vorlagen-Fotos des Layouts, Aufträge 21 bis 23, ChatGPT-Ergebnisse
  einsortiert (`06_Stream\Grafik`). Bau: `weihnachten_ebene.py` in
  `06_Stream\Grafik\Werkzeuge` erzeugt `Weihnachten_Ebene_Szene_v1.png`
  und `Weihnachten_Ebene_HUD_v1.png`. Drei Sorten Pixel: festes Stück
  (deckend, Löcher gefüllt), dünne Linie (so durchsichtig wie gemalt),
  Lichtschein (hellt nur auf, im Grünkanal gemessen). Rahmenlinien
  bleiben bei der Seite; Schnee darf von oben und von der Seite in ein
  lebendes Feld hängen. **Geprüft:** gegen das ChatGPT-Bild gerechnet
  (Abweichung über 45 nur an Rahmenlinien und im großen Bildrahmen, beides
  gewollt), Ausschnitte in voller Größe neben dem Original, HUD über
  gelbem Testgrund. Drei Rückmeldungen von Isor eingearbeitet: Flecken
  (fehlender Lichtschein, Loch im Hut), abgeschnittener Schnee am
  Quest-Feld, gelbe Strichreste unter dem Schnee in der Startszene.
  Ursache der Strichreste: ChatGPT zeichnet die Oberkanten der Felder
  rund 3 Pixel tiefer als die Seite. Farbtests dagegen haben Lämpchen
  und Schleife beschädigt und wurden zurückgenommen; es gilt eine feste
  Regel (im Streifen an der Oberkante jedes Felds darf nur Schnee in
  der Ebene stehen). **Nicht geprüft:** in der Seite, in OBS, Szenen Pause und
  Ende. Am Streamwerk-Code ist noch nichts geändert.
- 2026-12-24 — **Weihnachtsversion: Blöcke 2 bis 4 gebaut, in der
  Nacht bis gegen 00:45.** Zentrale: Einstellung `Look` (`HubSettings.cs`,
  Log-Zeile in `HubHost.cs`). Seiten: `look.js` neu, Ebene, Stücke,
  Licht- und Schneekästen in `scene.html` und `hud.html`, Regeln in
  `hud.css`, Schalter „Overlay" in `app.html` und `app.js`. Look-Ordner
  `overlay\assets\looks\christmas` (2,0 MB, vom Generator geschrieben,
  dazu `look.css` von Hand). **Geprüft:** Bau mit 0 Warnungen; Probe
  auf Port 5511: „christmas" wird angenommen, ein unbekannter Wert fällt
  auf „normal", die Seiten zeigen den Look pixelgleich zur Vorschau
  über die Adresse, die Karte „Overlay" zeigt die Wahl; die
  Einstellungsdatei danach bytegleich zurückgespielt, Probe beendet.
  Normaler Look auf allen vier Seiten gegen die Fotos von vor dem
  Umbau: 0 abweichende Pixel. Bewegung im echten Browser gemessen:
  Lampen im Wechsel, Kugeln und Schneemann drehen, 70 Flocken.
  **Nicht geprüft:** in OBS, Last in OBS, die neue Fassung im Ordner
  `app` (Isors Fenster lief die ganze Zeit mit der alten). Ab dem
  Schalter ohne Erklärteil gebaut, auf Isors Ansage („mach einfach").
- 2026-12-24 — **Regelprüfung des Looks, gegen 01:00.** Prüf-Agent
  gegen `LEITPLANKEN.md`: kein Verstoß. Fünf Hinweise, vier behoben:
  Look-Namen aus Adresse, Speicher und Zentrale gehen nur noch als
  schlichte Namen durch (sie werden Teil einer Datei-Adresse) ·
  ausgeschnittene Stücke bleiben unsichtbar, bis ihre Stil-Datei sie
  gesetzt hat, und `look.js` läuft in `scene.html` vor dem Skript der
  Seite (kein Aufblitzen von Stück oder Bild) · Kommentar in
  `HubSettings.cs` berichtigt · das Geschenk am großen Bildrahmen war
  links gerade abgeschnitten, es wird jetzt über drei enge Kästen
  gehalten. Nicht behoben, weil nur mit einer alten Fassung der Zentrale
  möglich: Der Schalter meldet „Gespeichert", obwohl die alte Zentrale
  den Look verwirft. Danach alle vier Seiten neu fotografiert und am
  Bild geprüft.
- 2026-12-24 — **Lichtflächen des Looks verkleinert, gegen 01:20.**
  Die drei Kästen für Lampenschein und Laterne waren je so groß wie das
  ganze Bild. Der Generator gibt ihnen jetzt Platz und Größe ihrer
  Lampen (`scene.css`, `hud.css` im Look-Ordner), die Regel in
  `overlay\hud.css` legt keine Größe mehr fest. Im HUD belegen die
  drei Kästen zusammen noch 3,8 % der früheren Fläche. **Geprüft** im
  echten Browser: Maße und laufende Animation ausgelesen, Lampen und
  Laterne leuchten an ihren Plätzen, die zwei Lampengruppen stehen
  gegenläufig. **Nicht geprüft:** die Last in OBS, vorher wie nachher.
