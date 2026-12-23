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
