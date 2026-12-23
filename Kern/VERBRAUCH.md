# VERBRAUCH.md — Verbrauchs-Messreihe

Ownership: Nur die Verbrauchs-Messreihe der Sessions — je Session eine
Zeile mit den gemessenen Kontext-Daten der App, als Rohmaterial für das
Harness-Update im März 2027. Nicht hier: Dateigrößen (liegen vollständig
in der Git-History und werden bei Bedarf per Skript frisch gemessen) und
Schlussfolgerungen (gehören in DECISIONS, sobald entschieden wird).
Format: Tabellenzeile je Session, nach Datum aufsteigend — Datum · Typ
des letzten Abschnitts · Kontext beim Ende-Schritt (Tokens von
Fenstergröße, Prozent) · Fixkosten (Summe der
Nicht-Nachrichten-Kategorien: Systemprompt, Werkzeuge, Memory, Skills) ·
größte Lese-Posten der Session als Namen, ohne geschätzte Token-Zahlen ·
Modell und Aufwand der Hauptsession · Agenten (Anzahl je Modell, sonst
„keine") · Schnitt (Prozent, bei dem Isor die Marke gemeldet hat, sonst
„nicht gemeldet") · Qualität (nur Isors eigener Eindruck, wörtlich knapp;
ohne Meldung „—"). Die vier letzten Spalten gibt es seit 2026-12-21
(`Kern/DECISIONS.md`); ältere Zeilen tragen dort „—".
Zahlen nur aus den Verbrauchsdaten der App — gemessen, nicht geschätzt.
Eingetragen wird die Zeile im Ablauf von `/harness:ende`
(`Kern/WORKFLOW.md`).

| Datum | Typ | Kontext beim Ende-Schritt | Fixkosten | Größte Lese-Posten | Modell · Aufwand | Agenten | Schnitt | Qualität |
|---|---|---|---|---|---|---|---|---|
| 2026-12-16 | Brainstorm/Design | 269.414 von 400.000 (67 %) | 67.317 | GDD Pathmakers komplett · ROADMAP Pathmakers · WORKFLOW · DOC_RULES · INDEX + PLAN · Chronik-Enden (2 × DECISIONS, STOERUNGEN) | — | — | — | — |
| 2026-12-16 | Development | 147.558 von 400.000 (37 % — nach Auto-Kompaktierung, Spitze davor gemessen 321.255 = 80 %) | 66.595 | GDD Pathmakers komplett · WORKFLOW + INDEX + PLAN · ROADMAP Pathmakers · DECISIONS-Auszüge · 3 Spielfeld-Renders samt Sichtprüfung · Chronik-Enden | — | — | — | — |
| 2026-12-16 | Development | 155.565 von 500.000 (31 % — nach Auto-Kompaktierung, Spitze davor nicht gemessen; Fenster per /autocompact auf 500.000 erweitert) | 66.666 | GDD-Kapitel in Abnahme-Runden · 8 Bild-Renders samt Sichtprüfung · WORKFLOW + INDEX + PLAN · ROADMAP + DECISIONS Pathmakers · Chronik-Enden | — | — | — | — |
| 2026-12-16 | Development | 288.484 von 400.000 (72 %) | 65.750 | Pitch-Folien als Bilder (alte 15 + neue 19 samt Sichtprüfung) · GDD-Bilder-Übersicht · Referenzbild-Kandidaten · PDF-Text des GDD samt Wortabgleich · WORKFLOW + INDEX + PLAN · ROADMAP Pathmakers · DECISIONS-Auszüge · DOCX_RULES · Chronik-Enden | — | — | — | — |
| 2026-12-17 | Development | 324.957 von 400.000 (81 % — nach einer Auto-Kompaktierung im Session-Verlauf) | 65.684 | GDD Pathmakers in Teilen (Übersetzungsvorlage) · 17 englische Bilder samt Sichtprüfung in voller Größe · Harvard-Leitfaden + TDD-Quellen Semester 2 · Seiten-Renders der beiden PDFs · WORKFLOW-Auszüge · Chronik-Enden | — | — | — | — |
| 2026-12-22 | Brainstorm/Design (angenommen, nicht bestätigt; ab dem Abend Entwicklung an Streamwerk) | 359.695 von 400.000 (90 % — nach einer Auto-Kompaktierung im Session-Verlauf) | 78.017 | Overlay-Entwürfe samt Sichtprüfung · OBS-Bildschirmfotos (Fernsteuerung) · Browser-Vorschauen · Streamwerk-Quelltext beim Schreiben · Werkzeug-Schemata Computer-Steuerung · WORKFLOW-Auszüge + PLAN · Chronik-Enden | Fable 5.2 · mittel | keine | 86 % | — |
| 2026-12-23 | Development | 339.072 von 400.000 (85 % — nach mehreren Auto-Kompaktierungen im Session-Verlauf, dieselbe Session wie die Zeile vom 22.12.) | 67.841 | Streamwerk-Quelltext beim Umschreiben (HubHost, TwitchEvents, TwitchAuth, MainWindow) · zwei Prüf-Agenten-Berichte · Twitch-Entwickler-Vertrag und Doku · Diagramm-Leitfaden des Zeichenwerkzeugs · OBS-Szenensammlung · WORKFLOW-Auszüge + PLAN · Chronik-Enden | Fable 5.2 · hoch | 2 × Opus (Prüf-Agent), 2 × Abruf-Agent, 1 × Agent zum Vertrag am Vormittag | 68 % | — |
| 2026-12-23 | Development | 382.014 von 500.000 (76 % — gemessen bei Isors Schnitt-Meldung, vor den Ende-Schritten; neue Session am Abend, keine Kompaktierung) | 85.649 | Leseordnung (WORKFLOW ganz, INDEX, PLAN) · Streamwerk-Overlay-Dateien und HubSettings beim Umschreiben · Bildschirmfotos aus OBS und der Browser-Vorschau · Werkzeug-Schemata der Computer-Steuerung samt Anleitung · Diagramm-Leitfaden des Zeichenwerkzeugs · `.gitignore` von Streamwerk ganz · ein Agenten-Bericht · Chronik-Enden | Fable 5.2 · hoch | 1 × Sonnet (OBS-Bestand lesen) | 76 % | — |
| 2026-12-23 | Development (davor kurz Brainstorm/Design) | 362.542 von 500.000 (73 % — gemessen beim Ende-Schritt; dritte Session des Tages, am Abend) | 68.236 | Leseordnung (WORKFLOW ganz, INDEX, PLAN) · Leitfaden des Zeichenwerkzeugs (zwei Module) · Streamwerk-Quelltext (HubHost ganz, app.js, app.css, hud.css, scene.html) · `.gitignore` von Streamwerk ganz (ungewollt mitgelesen) · Git-Stände der zurückgeholten Doku (ROADMAP ganz, Zusätze von DECISIONS und LOG) · Bildschirmfotos der Browser-Vorschau · ein Prüf-Agenten-Bericht · Chronik-Enden | Fable 5.2 · hoch | 1 × Sonnet (Prüf-Agent) | nicht gemeldet | — |
| 2026-12-23 | Development (davor Brainstorm/Design) | 405.415 von 500.000 (81 % — gemessen bei Isors Schnitt-Meldung, vor den Ende-Schritten; vierte Session des Tages, keine Kompaktierung) | 70.577 | Leseordnung (WORKFLOW ganz, INDEX, PLAN) · Streamwerk ROADMAP und LEITPLANKEN ganz · Streamwerk-Quelltext (HubHost in großen Teilen mehrfach, Overlay-Seiten, StreamRecorder, HubLog) · `.gitignore` von Streamwerk ganz (ungewollt, erneut) · Kopf und Ende dieser Datei mit langen Zeilen (ungewollt) · Leitfaden des Zeichenwerkzeugs · Bildschirmfotos der Browser-Vorschau · zwei Prüf-Agenten-Berichte · DOC_RULES in Teilen · Chronik-Enden | Fable 5.2 · hoch | 2 × Sonnet (Prüf-Agent) | 81 % | — |
