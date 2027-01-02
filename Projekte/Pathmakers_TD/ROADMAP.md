# ROADMAP.md — Bauplan Pathmakers TD

Ownership: Nur was an Pathmakers TD als Nächstes designt oder gebaut
wird — Aufgaben und Verweise auf offene Fragen. Begründungen gehören in
die DECISIONS dieser Schicht, die Design-Absicht ins GDD; die Termine
besitzt `Uni/Semester_3/STUNDENPLAN.md`.
Format: `- [ ] **<Kürzel> · Titel** — Inhalt in Stichworten.` Abgehakt
wird mit Beleg (LOG-Eintrag oder Datei).

## Aufgaben

- [x] **G1 · Volles GDD** — **erledigt am 2026-10-17** (Beleg: die
  Einträge vom 2026-10-17 in `DECISIONS.md` und die gebaute Abgabe im
  Datenbaum unter `01_Uni\Semester_3\Arbeitsdateien`,
  `Kern/PFADE.md` → `DATENBAUM`). Ursprünglicher Zuschnitt: startet,
  sobald das Outbreak-GDD steht;
  Ziel für beide: Do/Fr 15./16.10. Eigene Layout-Runde (Kapitel stehen als
  Platzhalter in `GDD.md`), dann Punkt für Punkt befüllen, beginnend
  mit Pitch und Kern-Schleife aus dem „Entwurf". Die Fragenliste aus
  dem Freigabe-Feedback vom 2026-10-12 (`Uni/LOG.md`) dient als
  Prüfliste: Jede Frage soll das GDD beantworten oder bewusst
  ausschließen. Geht zusammen mit dem Outbreak-GDD an die Dozentin
  (`Uni/DECISIONS.md` → „2026-10-13 — Zwei Konzepte parallel bis zur
  Wahl der Dozentin").
  **Stand 2026-10-17:** Das GDD ist inhaltlich komplett — Durchgang
  aller sechs Kapitel (größter Fund: Wellenmodell auf „nur Sends"
  umgestellt, keine automatischen Wellen), Thema-Kapitel samt
  Turm-Entscheidung (Wächter-Figuren), Sackgassen-Regel geschlossen,
  alle Restkapitel gefüllt; offene Design-Fragen: keine; neun neue
  Einträge in `DECISIONS.md`. Gleichentags gebaut und versandt:
  Manuskript auf Abgabe-Konvention gebracht (Kommentar-Kopf,
  `#`-Kapitel, Abgabe-Ende-Marke, Quellenverzeichnis-Satz), .docx mit
  Titelteil gebaut, beide GDDs als PDF per Discord an die Dozentin.
  Die Konzept-Entscheidung ist am 2026-10-20 gefallen: Pathmakers TD
  wird das Semester-Spiel (`Uni/DECISIONS.md` → „2026-10-20 —
  Semester-Spiel: Pathmakers TD; It's D.O.T wird privates Projekt").
  Die Schicht ist damit die aktive; die Aufgaben darunter sind neu.
- [x] **P1 · Prototyp-Start** — **erledigt am 2026-10-20** (Beleg: die
  DECISIONS-Einträge vom 2026-10-20 und der Baustein-Abschnitt unten).
  Ursprünglicher Zuschnitt: zuerst eine Brainstorm-Runde zum
  Vorgehen und zum Schnitt der ersten Bausteine (Isor, 2026-10-20),
  danach der Blockout. Übernehmbar aus dem Its-DOT-Prototyp, weil
  Pathmakers ebenfalls vier Spieler über Relay braucht: Netz-Grundlage
  (NGO, Relay, Lobby mit Join-Code), die Menü-Kette und die
  Spielerfigur samt Kamera.
  **Stand 2026-10-20:** Die Brainstorm-Runde ist gelaufen — Netz von
  Anfang an, Reihenfolge und Schnitt stehen; der Blockout selbst ist
  jetzt Teil der Bausteine P-B1 und P-B3 unten.
- [x] **P2 · Playtests und Erkenntnis-PDF** — Testrunden über das
  echte Netz und das Abgabe-PDF des Prototyps (mind. 500 Wörter:
  ursprüngliche Idee, was ändern, was übernehmen —
  `Uni/Semester_3/VORJAHR_AUFGABEN.md` → „3 · Spieleprototyp").
  Bekommt fest die letzte Woche vor dem 27.11., nicht den Rest.
  Prüf-Merkposten aus der P-B2-Runde: Macht der Fern-Abbau Umbauten
  zu billig, und zögert das Bauen beim Nahbau spürbar? Letzteres ist
  der Auslöser für die Client-Vorhersage (DECISIONS → „2026-10-23 —
  Netz: Host als Buchhalter, Verkündung an alle, Vorhersage als
  Erweiterung").
  Neu aus dem P-B5-Test (Isor, 2026-11-08, Änderungswahrscheinlichkeit
  von ihm auf ~90 % geschätzt): Die Kampfphase kann sich am
  Karte-leer-Tor extrem ziehen (großes Feld, ~3-Minuten-Runden) —
  langweilen sich die anderen, obwohl Bauen und Senden währenddessen
  erlaubt sind? Reihenfolge der Stellschrauben, falls ja: erst
  Monster-Tempo / Ausschüttungs-Takt / Wegstrecken, erst danach der
  Modell-Umbau fester Wellentakt statt Karte-leer-Tor (wäre eine
  eigene Design-Runde, kippt den Beschluss vom 2026-10-16).
  Neu aus der P-B7-Runde (2026-11-15): Fühlt sich der Turm-Stopp
  während des Weg-Umbaus zäh an (Bau-Regel „Türme nur bei gültigem
  Weg", DECISIONS → „2026-11-15 — Turm in der Bau-Tabelle")? Und:
  Macht die kurze Reichweite den Krieger zu platzierungs-sensibel?
  Neu aus dem Refactor-Sichttest (Isor, 2026-11-21): Abriss während
  lebender Monster ist ein Exploit-Kandidat — Kacheln mitten in der
  Welle verkaufen bringt die Erstattung zurück, die Monster laufen
  ihre beim Spawn geplante Route trotzdem zu Ende. Lösungsrichtung
  (Isors Analyse): Abriss während der Kampfphase sperren, Bauen
  bleibt frei.
  **Stand 2026-11-27:** erledigt — Netztests gelaufen (Solo,
  Kachellegung DE–PH ~250 ms, Senden über Regionen) und
  Erkenntnis-PDF abgegeben. Die Prüf-Merkposten oben bleiben gültig
  und wandern in die Alpha-Messrunden.
- [x] **A1 · Pitch-Abgabe und Präsentation** — das GDD liegt fertig;
  nötig sind die Präsentationsfassung und der PDF-Export. Termine in
  `Uni/Semester_3/STUNDENPLAN.md`.
  **Stand 2026-11-27:** Folien gebaut und als PDF exportiert, Abgabe
  eingereicht; offen nur noch der Vortrag am 03.12.
  **Stand 2026-12-03:** Vortrag gehalten — A1 ist damit ganz durch;
  das Feedback steht als Rohmaterial beim G2-Punkt unten.
- [x] **G2 · GDD-Nachzug nach der Präsentation** — **erledigt am
  2026-12-17** (Beleg: LOG-Eintrag 2026-12-17, Upload durch Isor). Die
  Aufgabenstellung verlangt das GDD mit eingearbeitetem Feedback
  (`Uni/Semester_3/ASSIGNMENT_GAME_PITCH.md`). Einzuarbeiten sind die
  Zweck-Kette der Mechaniken und die im Discord-Durchgang vom
  2026-10-20 gegebenen Antworten (`Uni/LOG.md`); das Rohmaterial steht
  in `GDD.md` → „Entwurf", Eintrag vom 2026-10-20. Dazu das
  Vortrags-Feedback vom 03.12. (`GDD.md` → „Entwurf", Eintrag vom
  2026-12-03: Welle gegen eigenen oder gegnerischen Weg,
  Third-Person deutlicher) und das Dozentinnen-Feedback vom 04.12.
  (`GDD.md` → „Entwurf", Eintrag vom 2026-12-04: Überblick vor
  Tiefe, Struktur-Bündelung, überzeugte Formulierungen,
  Referenzen mit Bildmaterial). Dazu der
  Steuerungs-Nachzug: Steuerungs- und Kamera-Kapitel sowie der
  Vergleichs-Halbsatz („nicht aus der Befehlssicht") auf das
  Befehlsklick-Modell bringen (DECISIONS → „2026-10-21 — Steuerung:
  Befehlsklick statt Direktsteuerung").
  **Termin-Plan (Isor, 2026-12-13):** Final-Fassung von GDD und
  Präsentations-PDF am Mi 18.12.-Vorläufer **Mi 16.12. abends**
  überarbeiten und abgeben; Feedback bis dahin bei der Dozentin
  erbeten. Liegt es nicht vor, trägt das Rohmaterial vom
  03./04.12. die Abgabe.
  **Stand 2026-12-14:** Peer-Feedback (Alisa, erster Teil) liegt vor
  und steht als Rohmaterial in `GDD.md` → „Entwurf"; der
  Kapitel-Durchgang hat begonnen (Pitch: keine Änderung nötig;
  Kern-Schleife: Abbildung und Bildstil entschieden — `DECISIONS.md`,
  zwei Einträge vom 2026-12-14; Render-Strecke SVG→PNG steht). Offen:
  Bild final abnehmen und einbauen, Runden ab „Wirtschaft und
  Senden", Bildserie im Hausstil, Queue-Frage in der
  Steuerungs-Runde, .docx-Neubau samt Isors Word-Finish und
  PDF-Export, danach die Präsentation im selben Stil.
  **Stand 2026-12-15:** Kern-Schleife-Bild (Variante B) gebaut,
  abgenommen und eingebaut. Runde „Wirtschaft und Senden" durch —
  vier Abbildungen eingebaut (Währungen, Mine, Sendegebäude,
  Sende-Ring), Texte auf Isors Entscheid unverändert, die
  Zahlen ziehen erst mit den Meilenstein-GDD-Updates nach. Weg-Bau
  durch — drei Abbildungen (Bauen mit Geisterbild, Standardweg samt
  Layout-Beispiel, Weg-Sicherung) plus Minen-Querverweis im Text.
  Türme umgestellt auf Krieger/Magier/Druide/Archer samt
  Klassenbaum-Abbildung (DECISIONS 2026-12-15); der
  Bau-Regel-Halbsatz bleibt bewusst draußen (Playtest-Merkposten
  bei P2). Das Turm-Panels-Bild ist abgenommen und liegt im
  Datenbaum, aber noch nicht eingebaut — Isor liest das Kapitel
  erst noch einmal. Offen: Türme-Gegenlesen samt Panels-Einbau ·
  Check „Wellen und Gegner" · Welt-Struktur (Spielfeld-Bild) ·
  Steuerungs-Runde samt Queue-Frage · UI-Kapitel (HUD-Gesamtbild,
  dort auch der Kachel-Vorrat) · .docx-Neubau samt Word-Finish und
  PDF-Export · Präsentation.
  **Stand 2026-12-16:** Design-Runde Neugliederung gelaufen — das GDD
  wird im G2-Zug nach dem neuen Blockmodell komplett neu gegliedert
  (DECISIONS → „2026-12-16 — GDD-Neugliederung"; das Gerüst steht als
  Entwurf-Eintrag vom 2026-12-16 im GDD, das Regelwerk in
  `Kern/GDD_RULES.md` → „Aufbau"). Die offenen Kapitel-Runden und
  Bilder von oben laufen je Kapitel im Umbau (Runde → Text Block für
  Block → Bilder direkt danach); geschnitten wird an Kapitel-Grenzen
  nach Füllstand. Grobplan: Kopf-Block (Pitch bis Wirtschaft) →
  System-Block (Spieler bis Monster; Türme-Gegenlesen samt
  Panels-Einbau dort) → Schluss-Block samt .docx-Neubau, Word-Finish,
  PDF und Präsentation. Offizielle Abgabe Fr 18.12.; Ziel bleibt
  Mi 16.12. abends, die zwei Tage sind Reserve.
  **Stand 2026-12-16 (abends):** Kopf-Block durch — Pitch (drei
  Kernsätze + Anker-Satz), Spielwelt mit neuer Spielfeld-Abbildung
  (ersetzt Welt-Struktur und Thema/Aussehen/Story), Kern-Schleife
  mit Phasen-Vorschau, Wirtschaft mit vier Unterkapiteln samt
  Startwerten und Start-Arbeiter (DECISIONS 2026-12-16, zwei
  Einträge). Die Struktur dahinter steht in Gerüst-Reihenfolge:
  Senden-Material unredigiert in ein eigenes Kapitel geparkt,
  Spieler/Weg-Bau/Türme/Wellen zu Kapiteln hochgestuft, Alt-Titel
  bleiben bis zu ihren Runden. Offen: System-Block-Runden (Spieler
  samt Queue-Frage → Kacheln und Wegbau → Türme-Gegenlesen samt
  Panels-Einbau → Senden → Monster) · Schluss-Block samt UI-Kapitel
  (HUD-Gesamtbild, Kachel-Vorrat) und Kapitel-Reihenfolge ·
  Verweis-Durchgang · .docx-Neubau samt Word-Finish und PDF-Export ·
  Präsentation. Bild-Entwürfe vom 15.12. (Steuerung, HUD, Bosse)
  liegen in `Bildquellen\Entwurf_2026-12-15\`; zuerst die
  Wirtschafts-Kür-Bilder klären (Gold und Einkommen, Startwerte).
  **Stand 2026-12-16 (spät):** System-Block und UI durch — Spieler
  (Queue-Text geschärft statt sichtbarer Queue-Anzeige,
  Steuerungs-Bild eingebaut), Kacheln und Wegbau, Türme
  (Panels-Bild, Grundfigur einheitlich „Villager"), Senden, Monster
  (GDD_Monstertypen, Laufregeln gegen den Bau geprüft),
  Benutzeroberfläche (HUD-Bild mit fünf Slots und Zahnrad-Knopf);
  Wirtschafts-Kür-Bilder GDD_Einkommen und GDD_Startwerte eingebaut;
  Persistenz hinter die UI gezogen; zwei offene Design-Fragen
  geschlossen (vier DECISIONS-Einträge vom 2026-12-16). Offen:
  Referenzen-WC3-Sätze (K4) · Verweis-Durchgang als Schluss-Check ·
  .docx-Neubau samt Word-Finish und PDF-Export · Präsentation.
  **Stand 2026-12-16 (nachts):** alles gebaut — WC3-Sätze im
  Referenzen-Kapitel, Verweis-Durchgang ohne Korrektur, .docx samt
  Word-Finish und PDF (Deckblatt korrigiert, auch im Titelteil),
  neue Präsentation mit 19 Folien samt Referenzbildern (DECISIONS
  2026-12-16), beides in `4_GamePitch` abgelegt. Offen nur noch der
  Upload auf Canvas bis Fr 18.12. (Isor); danach G2 abhaken.
  **Stand 2026-12-17:** Quellenverzeichnis nach Harvard nachgezogen,
  hochgeladen (Isor). Kommt Feedback, wird hier neu angesetzt.
- [x] **P4 · Escape-Treppe und Mini-Ingame-Menü** — **erledigt am
  2026-12-05** (Beleg: LOG-Eintrag 2026-12-04/05; End-to-End-Test
  bestanden). Ursprünglicher Zuschnitt: erster
  Code-Schritt nach der Abgabe (DECISIONS → „2026-11-27 —
  Weiterarbeit"): Escape schließt erst offene Panels, bricht dann
  die laufende Aktion ab und öffnet sonst ein minimales Ingame-Menü
  (nur Resume und Exit; das volle Menü kommt zum Goldmaster). Davor
  eine Design-Runde für den Überblick. Dazu die bekannten Kanten aus
  dem Abgabetest vom 27.11.: NetworkVariable-vor-Spawn-Warnung im
  Sende-Weg · Join-Namen bei gleichzeitigem Beitritt · GameLog
  braucht Zeitstempel · Editor-Freeze im Multiplayer-Play beobachten
  (im Build gegentesten) · Compiler-Warnungen CS0168/CS0414 zur
  Goldmaster-Aufräumrunde. Optional bis So 30.11.: Build V0.0.006
  und Neu-Abgabe des Prototyps.
  **Stand 2026-12-04:** Die Design-Runde ist gelaufen (DECISIONS →
  „2026-12-04 — P4-Design-Runde"): Treppe bestätigt, Menü mit
  Resume · Options (ausgegraut) · Quit Game; Quit läuft über
  Schnappschuss → Netz trennen → Endszene → Hauptmenü. Die Endszene
  wird in P4 mitgebaut (aus dem Alpha-Zuschnitt vorgezogen, zeigt
  vorerst die Brett-Werte je Spieler). Bau-Reihenfolge: Menü-Panel →
  Escape-Treppe → Modal-Sperre → Endszene samt
  Schnappschuss-Container → Quit-Routine.
  **Stand 2026-12-05: erledigt** — alle fünf Bauteile gebaut und
  getestet (LOG-Eintrag 2026-12-04/05), der Alpha-Vorzug Endszene
  ist damit eingelöst. Nicht Teil des Baus und weiter offen: die
  gebündelten Abgabetest-Kanten vom 27.11. — umgezogen in die
  P3-Merkliste (Eintrag „Aus P4 übernommen"); der optionale Build
  V0.0.006 samt Neu-Abgabe ist mit dem Fenster (30.11.) verfallen,
  die eingereichte Fassung bleibt.
- [ ] **KI1 · KI-Spielwiese: HUD im Gilden-Look** — Nebenschiene in
  der Kopie (`Kern/PFADE.md` → `PROJEKT_PATHMAKERS_KI`), nie die
  Abgabe; die Alpha im echten Projekt hat Vorrang. Anordnung und
  Panels stehen seit dem 2026-12-27 („Update KI V 0.0003"). Offen:
  Isors Urteil zur letzten Probe · den Look aus der Probe als Grafiken
  in das Prefab `P_HUD` einbauen · Turm-Panels im selben Stil · freie
  Serifenschrift. Zielbild und Verworfenes: `DECISIONS.md` →
  „2026-12-27 — KI-Spielwiese: UI-Zielbild Gilden-Brett".
  Aus der Bestandsaufnahme der Kopie, **betrifft auch das Original**
  und wartet dort auf Isors Einordnung: Zifferntasten passen nicht zur
  Slot-Reihenfolge des GDD · Phase und Timer zeigen Rohwerte · kein
  HUD-Skript liest die Leben · Options-Knopf ohne Funktion.
  **Stand 2026-12-28:** Der Look ist eingebaut und solo im laufenden
  Spiel geprüft (alle Slots, Senden-Panel, Menü, Kachelkauf; Konsole
  ohne Fehler). Beleg: `Tools/build_hud_sprites.py` und
  `Assets/Editor/Tool_GuildHudLook.cs` im KI-Repo, Bilder dort unter
  `Docs/Reference/HUD_unity_*.png`. Schrift ist Gentium Book Basic (OFL),
  Phase und Timer sind in der Kopie lesbar („Build Phase", `0:09`). Offen:
  Isors Abnahme · Runde, Leben und Spielername sind weiter Platzhalter
  (kommen mit KI3).

  *KI2 bis KI7 stammen aus dem Senior-Gutachten der Kopie vom
  2026-12-28, von Claude eingetragen. Die Reihenfolge ist
  Claudes Vorschlag, entschieden ist sie nicht. Alle gelten nur der
  Kopie; ob ein Befund auch im Original angefasst wird, entscheidet Isor
  dort.*
- [ ] **KI2 · Zwei-Spieler-Test der Kopie** — Netcode 3.2 unter Unity 6.7
  lief noch nie zu zweit. Lobby, Laden, Bauen, Senden, Quit, zweite
  Partie. Verdachtsstelle: `ResourceHudUI` holt die Feldnummer nur
  einmal in `Start`.
- [ ] **KI3 · Sieg und Niederlage mit Rundenzähler** — null Leben haben
  keine Folge, `SeatState.Eliminated` wird nie geschrieben. Schiedsrichter
  auf dem Host; Runde und Leben ins HUD. Offen: aus dem Original
  übernehmen oder neu schreiben.
- [ ] **KI4 · Sauberer Ausgang** — Host-Abgang erreicht in der GameWorld
  niemanden (`SessionEnded` hört nur das Hauptmenü) · Sitzung beim Start
  sperren und bei jedem Ausgang verlassen · Schnappschuss vor dem
  Aufnehmen leeren · Ladebildschirm bleibt nach der Partie liegen.
- [ ] **KI5 · Rig-Objekt und Turm-Katalog** — parallele Listen je Feld
  durch eine Komponente `Rig` ersetzen, den fest verdrahteten Archer
  durch einen Katalog; danach Villager und vier Klassen.
- [ ] **KI6 · Senden komplett und ehrliche Rückmeldung** — Auswahl der 16
  Typen (15 liegen ungenutzt als Daten da) · Abriss in der Welle sperren ·
  Weg-Gültigkeit in die Turm-Vorschau · Ablehnungsgrund als HUD-Text ·
  Testwerte zurücksetzen (Startgold 1000). Isor entscheidet das
  Kopfgeld: Assets 80 %, GDD rund ein Fünftel.
- [ ] **KI7 · Mine mit Arbeitern** — ersetzt den Diamanten-Tropf.
- [ ] **KI8 · HUD-Leistung** *(Isors Zuruf im Anruf, 2026-12-28)* —
  Zähler und Uhr auf einen eigenen Unter-Canvas, damit das feste Holz
  nicht bei jeder Änderung neu berechnet wird · Raycast Target nur bei
  Anklickbarem (das Umbau-Werkzeug schaltet es bei den Zierteilen schon
  ab, der Rest ist gegenzuprüfen) · Vorschlag dazu: Sprite-Atlas für die
  HUD-Grafiken. Vorher und nachher messen (Profiler, Frame Debugger).
- [ ] **KI9 · Eigene Rollen-Dateien für die Studio-Agenten** *(Isors Zuruf
  im Anruf, 2026-12-29 — für später)* — heute starten die Agenten der
  Kopie jedes Mal frisch und bekommen ihre Rolle nur über den Auftrag.
  Idee: je Rolle (Designer, Entwickler, Tester) eine Datei unter
  `.claude/agents` im KI-Repo mit Rolle, Arbeitsweise, erlaubten
  Werkzeugen und Leseliste. Das Projektwissen bleibt allein in `Docs/`
  der Kopie. Claudes Vorschlag für den Anfang: eine Rolle ausprobieren,
  den Tester ohne Schreibrecht auf Spieldateien.

## Prototyp — Bausteine

Zuschnitt und Begründung: DECISIONS → „2026-10-20 — Prototyp-Schnitt:
Isors Reihenfolge, Wächter spät". Schätzungen von Isor, bewusst mit
Multiplayer-Aufschlag; P-B1 bis P-B7 füllen das Bau-Budget bis zum
27.11. komplett, nach P-B4 steht der Prüfpunkt zum Wächter-Vorziehen.

- [x] **P-B1 · Fundament im Netz** — **erledigt am 2026-10-22** (Beleg:
  LOG-Einträge vom 2026-10-20 bis 22, Zeiten und Gebautes in
  `ABGABE_NOTIZEN.md` → „P-B1 · Fundament im Netz"; Zwei-Instanzen-
  Test über Relay bestanden). Ursprünglicher Zuschnitt: Repo
  `Pathmakers-TD` samt
  Unity-Projekt `PathmakersTD`, NGO/Relay/Lobby und Menü-Kette
  übernehmen, Kachel-Boden als Testfläche, Figur mit Kamera als
  Owner-Movement (B1-Movement-Design aus `Projekte/Its_DOT/`).
  (~12–14 h)
  **Stand 2026-10-21:** Repo, Unity-Projekt, eigenes UGS-Projekt und
  die Übernahme aus Its-DOT stehen (LOG; Commits V 0.0001/0.0002),
  das Testarea-Gym ist mitübernommen. Offen: Spielerfigur samt
  Kamera — Steuerungsmodell neu entschieden (DECISIONS → „2026-10-21
  — Steuerung: Befehlsklick statt Direktsteuerung"): NavMeshAgent
  statt Owner-Movement-Motor. Die Figur-Design-Runde ist
  abgeschlossen (drei DECISIONS-Einträge vom 2026-10-21,
  Rest-Schätzung ~8–9 h). Tafeln: Status
  https://claude.ai/artifact/5JZCpkKe2MVnCC9R2ScuvJ · Steuerung
  https://claude.ai/artifact/DztjtxavWXmwrMP3YxZoET
- [x] **P-B2 · Weg-Bau** — **erledigt am 2026-10-29** (Beleg:
  LOG-Einträge 2026-10-23 bis 29, Zeiten und Gebautes in
  `ABGABE_NOTIZEN.md` → „P-B2 · Weg-Bau"; Relay-Test in beide
  Richtungen bestanden — Client baut und reißt ab). Ausnahme: der
  Zuschnitts-Punkt Weg-Zusammenhang ab Startpunkt ist nach P-B3
  verschoben (Isor, 2026-10-29) — die Prüfung braucht die
  Start-Marker, die erst P-B3 baut. Ursprünglicher Zuschnitt:
  Kachelraster, Geisterbild an der Maus,
  Figur läuft zur Baustelle, Kacheln legen und abbauen,
  Weg-Zusammenhang ab Startpunkt — netzsynchron. (~10–12 h; Ist
  17:26 getrackt)
  **Stand 2026-10-23:** Die Design-Runde ist abgeschlossen — vier
  DECISIONS-Einträge vom 2026-10-23 (Kachel-Grundlage, Bau-Erlebnis,
  Raster-Rig, Netz-Modell samt Skript-Zuschnitt). Bau-Reihenfolge:
  Grid lokal → Geisterbild und Leiste → Auftragskette → Netz →
  Abbau-Panel → Relay-Test.
  **Stand 2026-10-27:** Die lokale Strecke ist komplett — Grid, View,
  Geisterbild, Schalter, Leiste und Auftragskette gebaut und
  sichtgeprüft, erster End-to-End-Bau bestanden (Beleg: LOG, Einträge
  2026-10-23 bis 27). Offen: Netz-Block (PathGridNet), Abbau-Panel,
  Relay-Test.
  **Stand 2026-10-28:** Netz-Block gebaut — Szene nach dem
  Drei-Körbe-Modell geordnet, Gym-Testweg (Play ohne Menü), PathGridNet
  samt Kassen-Umbau, Solo-Test bestanden (Beleg: LOG 2026-10-28, drei
  DECISIONS-Einträge). Offen: Abbau-Panel (TileInfoPanelUI),
  Zwei-Instanzen-Relay-Test.
- [x] **P-B3 · Karte + Spawns** — **erledigt am 2026-10-31** (Beleg:
  LOG-Einträge 2026-10-29 bis 31, Zeiten und Gebautes in
  `ABGABE_NOTIZEN.md` → „P-B3 · Karte + Spawns"; 7:36 h getrackt bei
  7–8 h Schätzung, einen Tag vor dem Wochen-Soll; Menü-Weg führt in
  die GameWorld, Solo-Test bestanden). Ursprünglicher Zuschnitt:
  Blockout der echten Karte: vier
  Gebiete, Größe einstellen, Start- und Endpunkte. (~7–8 h)
  Erster Einrichtungs-Schritt bei Baustart: Multiplayer Play Mode
  aufsetzen, damit Mehr-Spieler-Tests ohne zweite Editor-Instanz
  laufen (Merkposten aus der P-B2-Netz-Runde, 2026-10-28).
  Aus P-B2 verschoben (Isor, 2026-10-29): die
  Weg-Zusammenhangs-Prüfung ab Startpunkt als Editor-Gizmo
  (Raster-Entscheid vom 2026-10-23) — sie braucht die Start-Marker
  dieser Karte.
  **Stand 2026-10-29:** Die Design-Runde ist abgeschlossen — drei
  DECISIONS-Einträge vom 2026-10-29 (Karten-Blockout, Spielstart,
  Verbindungsverlust). Bau-Zuschnitt in Reihenfolge: Multiplayer Play
  Mode → Prefab-Pass (HUD-Canvas) → Szene GameWorld (ein Terrain,
  Fluss-Senke samt NavMesh-Modifier, Zonen-Texturen) → vier
  Rig-Instanzen samt Start-/Ziel-Markern und Zusammenhangs-Gizmo →
  MatchSetup (Game-Id, Spawn, Kamera-Start) → Territory-Check im
  ClickCommandInput → Menü-Weg auf GameWorld (Lade-Timeout, wenn die
  Zeit reicht). Der Standardweg-Autobau ist an P-B4 abgegeben.
  **Stand 2026-10-30:** Karte steht — GameWorld gebaut und bemalt,
  NavMesh in vier Inseln (nach der Layer-Falle, LOG 2026-10-30),
  `Tool_MapLayout.cs` als Gizmo-Tafel, PathBuildingRig als Prefab mit
  vier Instanzen samt EnemySpawn-/EnemyDespawnPoint; der Schritt
  „Multiplayer Play Mode" war schon P-B1-Bestand. Dazu die Designrunde
  Monster-Lauf (DECISIONS 2026-10-30 — Wander-Modell, Rollback).
  Offen: das Zusammenhangs-Gizmo (`PathConnectivity.cs` liegt als
  Gerüst mit sechs TODOs, Isor tippt) → MatchSetup → Territory-Check →
  Menü-Weg.
  **Stand 2026-10-31:** Gizmo gebaut und in der GameWorld geprüft,
  GameWorld spielbar (Szenen-Umzug, Build-Liste, SceneBootstrap),
  Bau-Regel (nur bei vollem Weg), MatchSetup komplett (Brett,
  Losbeutel, Spawner nach Game-Id, Kasse und Controller per
  Try-Muster), ein BuildModeController statt vier, Panel-Ausstieg aus
  P3 vorgezogen — Belege im LOG (sieben Einträge vom 2026-10-31) und
  in den DECISIONS. Territory-Check beim Laufen durch das
  Insel-NavMesh erledigt (Fehlklick-Filter → P3). **Offen nur noch:
  der Menü-Weg auf GameWorld** (SceneId-Enum + SceneLoader-Asset +
  drei Menü-Stellen; dabei den PlayerId-Anker fürs Brett nachziehen,
  sobald der UGS-Weg ihn liefert). Bekannte Naht danach:
  `PathGridNet` adressiert genau ein Rig (ein Grid, eine View,
  rig-lokale Zellindizes in den RPCs) — Rig-Kennung im Brief oder ein
  Netz-Skript je Rig; bis dahin von Hand auf Rig_1 verdrahtet (Isor,
  2026-10-31: nach dem Baustein, wenn Zeit ist).
- [ ] **P-B3a · Spielstart-Anbauten** — zwei kleine Posten aus den
  Beschlüssen, baubar seit der Menü-Weg steht (2026-10-31), Kür neben
  P-B4, kein Blocker: der **Lade-Timeout** (Beschluss „Spielstart",
  2026-10-29: verliert ein Spieler beim Laden die Verbindung, warten
  die anderen bis zu einer Minute, dann startet das Spiel ohne ihn)
  und der **PlayerId-Anker** am MatchSetup-Brett (Rejoin-Vorsorge:
  host-seitige Zuordnung UGS-PlayerId → Game-Id, jetzt möglich, weil
  der UGS-Weg die Id liefert — im Gym gibt es sie weiterhin nicht).
- [x] **P-B4 · Gegner laufen** — **erledigt am 2026-11-08** (Beleg:
  LOG-Einträge 2026-11-02 bis 08, Zeiten und Gebautes in
  `ABGABE_NOTIZEN.md` → „P-B4"; Sichttests grün, Prüfpunkt entschieden —
  DECISIONS → „2026-11-08 — Prüfpunkt P-B4"). Ursprünglicher
  Zuschnitt: ein Gegnertyp, host-gesteuert:
  Wegpunkt-Folge nach dem Wander-Modell samt Gültigkeit und Rollback
  (DECISIONS 2026-10-30 — „Monster-Lauf"; ersetzt den alten Zuschnitt
  „Gabelung abwechselnd, gerade Linie am Wegende"), Leben-Abzug am
  Endpunkt. Danach der Prüfpunkt. (~10 h; beim Routing liefert Claude
  Herleitung und Formeln, Isor tippt — Werkzeug-Politik-Präzisierung
  vom 2026-11-07)
  Erster Schritt: der Standardweg-Autobau — die vorgegebene gerade
  Kachel-Linie vom Start- zum Ziel-Marker je Gebiet (aus der
  Karten-Runde vom 2026-10-29). **Stand 2026-11-02: erster Schritt
  fertig und abgenommen** — PathConnectivity als Weg-Kopf
  (GetEntryCell/GetExitCell), DefaultPathBuilder legt die Linie lokal,
  PathGrid sperrt die zwei End-Zellen gegen Abriss (DECISIONS
  2026-11-02 — „Standardweg: lokal gebaut" und „Kachel-Sperre");
  Wochen-Soll P-B4-Start damit erfüllt. **Stand 2026-11-03: die
  Sende-Kette V1 steht** — Designrunde „Gegner laufen" entschieden
  und gebaut (DECISIONS 2026-11-02/03 — „Host simuliert",
  „Steckbrief-Assets", „HUD-Panels", „Sende-Panel", „Sende-Brief"):
  Steckbrief-SO samt Grunt, Host-Läufer, Panel-Basis, Sendegebäude
  mit beiden Öffnungswegen, MonsterSpawner; Solo-Test bestanden —
  Knopf → Grunt läuft die Linie (LOG 2026-11-02/03, Zeiten in
  ABGABE_NOTIZEN → „P-B4"). **Stand 2026-11-04: Aufräum-Runde,
  Spawn-Fix, Rig-Naht und Doppeltest erledigt** — Ein-Panel-Regel und
  Türen-Regel in der Panel-Basis, Klick-Verteiler für P-B7 bestätigt,
  Spawn-Reise repariert (Warp-Brief), Rig-Naht Variante A gezogen;
  Multiplayer-Doppeltest bestanden (DECISIONS 2026-11-04, LOG).
  Dazwischen der Ordnungssystem-Durchgang (eigene DECISIONS-Einträge
  in Kern und Projekt). Offen, in dieser Reihenfolge: **Bühne
  fertigbauen** (ActiveUiMode Block 2+, DECISIONS → „Bühne statt
  Spezialfälle"; dabei die Alt-Spezialfälle löschen), dann Leben-Brett
  (Isors Entwurf zuerst: wo wohnen die Leben, wer meldet die Ankunft),
  Wander-Routing (Herleitung Claude, Isor tippt), dann der Prüfpunkt.
  Beim Baustein-Ende: das Mess-Log im PlayerSpawner entfernen.
  **Stand 2026-11-05/07: Bühne fertig, Leben-Brett fertig, Grid-Umbau,
  Routing-Design entschieden** — ActiveUiMode gebaut und Block 3
  durchgezogen (Panels und Werkzeug auf IUiMode, Alt-Spezialfälle
  gelöscht, Sichtprüfung sechs Punkte grün); LivesBoard als
  NetworkList-Brett samt Übergabe-Kette Spawner → Monster → Brett,
  Doppeltest grün (20 → 19 → 18 auf beiden Rechnern); PathGrid von
  bool auf CellContent (DECISIONS → „Zellinhalt statt Belegt-Bit";
  dabei den Abriss-Bug gefangen, der Entfernen wieder auf Tile
  setzte); `CanReachExit` fertig (Flutfüllung mit Sperrliste);
  Wander-Routing ausdesignt (DECISIONS → „Wander-Routing: Planen beim
  Spawn") und `WanderRouter`-Gerüst begonnen. **Offen, in dieser
  Reihenfolge:** WanderRouter fertig (NextArmIndex, dann die
  Strecken-Schleife — Herleitung Claude, Isor tippt), MonsterSpawner
  von der Zwei-Punkte-Linie auf die Router-Route umstellen,
  Sichtprüfungen (Gerade · Gabelung · Sackgasse · Ring · Klumpen),
  dann der Prüfpunkt. Beim Baustein-Ende außerdem: Auto-Save im
  Editor prüfen (Speichern-Teufel, Kern-STOERUNGEN 2026-11-07).
  **Stand 2026-11-08: fertig bis auf den Prüfpunkt** — WanderRouter
  komplett, erster Sichttest kippte die Lauf-Regel (Design-Befund:
  Abwechseln an jeder Gabelung erzeugt unlesbare Umwege), Umstieg
  auf Distanzfeld samt Dirty-Flag-Cache (DECISIONS → „Lauf-Regel");
  Sichttests grün (Umweg ignoriert, gleiche Arme splitten 50/50,
  Feld frischt nach Umbau), MonsterSpawner umgestellt, Höhen-Feature
  (DECISIONS → „Monster-Höhe"), Mess-Log raus, Auto-Save geprüft
  (gibt es nicht — bleibt bewusst bei Strg+S). Die alten Sichtfälle
  Sackgasse/Klumpen sind mit der neuen Regel strukturell erledigt
  (zahl-abwärts kann beides nicht betreten), explizit gefahren sind
  Umweg, gleiche Ringe und die Umbau-Gegenprobe. **Prüfpunkt
  entschieden am 2026-11-08: Plan halten** — Wächter nicht vorgezogen,
  Bau-Komfort als P-B6a eingeschoben (DECISIONS → „2026-11-08 —
  Prüfpunkt P-B4").
- [x] **P-B5 · Takt + Senden** — **erledigt am 2026-11-08** (Beleg:
  LOG-Eintrag 2026-11-08, Zeiten und Gebautes in `ABGABE_NOTIZEN.md`
  → „P-B5"; Tests bestanden: Solo-Selbstsenden, gegenseitiges Senden,
  Schnappschuss-Abgrenzung, HUD beidseitig; ~8 h nachgeschätzt bei
  5–6 h Schätzung — 4:47 getrackt, Tracking-Lücke erkannt und als
  Nachtrag vom 2026-11-17 in `ABGABE_NOTIZEN.md` dokumentiert).
  Ursprünglicher Zuschnitt: Timer mit Bereit-Knopf, Sende-Gebäude
  mit Warteschlange, Sends laufen mit dem Wellenstart, fester
  Sende-Ring. (~5–6 h)
  **Stand 2026-11-08:** Die Design-Runde ist abgeschlossen — sechs
  DECISIONS-Einträge vom 2026-11-08 (Rundentakt ohne Bereit-Knopf,
  Sende-Ring mit SeatState, Sende-Pool mit Schnappschuss, Einkommens-
  Uhr, Brett-Zugang, Ressourcen vorerst nur Gold). Der Bereit-Knopf
  aus dem Zuschnitt ist damit gestrichen. Bau-Reihenfolge: Enums +
  Brett-Erweiterung (SeatState, GetSendTarget, Instance) → GameClock →
  MonsterSpawner auf Pool + Schnappschuss → GameClockUI (Minimal-HUD).
- [x] **P-B5v · Design-Runde Ressourcen** — **erledigt am 2026-11-10**
  (Beleg: `DECISIONS.md`, vier Einträge vom 2026-11-10; GDD →
  „Entwurf", Nachtrag 2026-11-10). Ergebnis: Gold kämpft, Diamanten
  bauen aus; Sende-Pool je Typ als Bremse; Mine als Wirtschafts-Panel
  mit Arbeiter-Maximum; Tropf als Diamanten-Quelle in P-B6, P-B8
  behält Streichrecht; Startwerte als Richtwerte.
- [x] **P-B6 · Ressourcen** — **erledigt am 2026-11-14** (Beleg:
  LOG-Eintrag 2026-11-14; Gebautes in `ABGABE_NOTIZEN.md` → „P-B6";
  Tests auf Host und Client grün; Zeiten noch ungebucht, werden dort
  nachgetragen). Zuschnitt war: nach der Ressourcen-Runde
  (DECISIONS, Einträge vom 2026-11-10): Gold, Diamanten und Kacheln
  als Werte; Einkommens-Auszahlung auf der eigenen Uhr (Grundwert 0,
  Tick 30 s); Preise verdrahtet (Normal 25 / +5, Leiter 50–200 als
  Daten); der **Tropf** als vorläufige Diamanten-Quelle (1 Diamant je
  10 s, kalibriert wie „Mine mit einem Arbeiter"); Kachel-Kauf gegen
  Diamanten; Minimal-HUD. (~3–4 h, eher oberer Rand)
- [x] **P-B6a · Bau-Komfort** — **erledigt am 2026-11-14** (Beleg:
  LOG-Eintrag 2026-11-14; dazu kam auf Isors Ansage die
  **Kachel-Kasse** — Abbuchung beim Setzen, Erstattung beim Abriss,
  Client-Vorprüfung; DECISIONS → „Kachel-Kasse"). Zuschnitt war:
  vorgezogen von der P3-Merkliste
  (Prüfpunkt-Entscheid 2026-11-08, DECISIONS → „Prüfpunkt P-B4"):
  **Halte-Bauen** (bei gehaltener Maustaste über Kacheln ziehen,
  Geisterbilder zeigen die Reihe, Loslassen baut) und der
  **Abriss-Modus als drittes Werkzeug** (Einzelklick reißt ab;
  Shift-Halten für Reihen als Kür). V1 ohne Luxus: Halten-und-Ziehen
  plus Abriss-Knopf reicht. Zweck: jede Testrunde bis zur Abgabe baut
  und reißt Wege — das Werkzeug verzinst sich sofort. (~2–3 h)
- [x] **P-B6b · Weg-Wächter und Rollback** — **erledigt am
  2026-11-14**, eingeschoben auf Isors Erinnerung an den
  Rollback-Beschluss (DECISIONS → „Rollback V1"; Beleg: LOG-Eintrag
  2026-11-14): Gültigkeits-Färbung je Gebiet nach jedem
  Legen/Entfernen, Rollback „Last known good" beim Wellenstart samt
  Kassen-Ausgleich, Gerade-Linie-Regel im WanderRouter erstmals
  implementiert (vorher schlafender Crash bei kaputtem Weg). V1 ohne
  Turm-Erstattung; benannte Lücke: vor der ersten Welle kein
  Rückfallpunkt. Die Turm-Erstattung kommt mit P-B7. **Beides
  geschlossen am 2026-12-27** (DECISIONS → „Rollback: Turm weicht mit
  Erstattung, früher Rückfallpunkt").
- [x] **P-B7 · Erster Wächter** — **erledigt am 2026-11-17** (Beleg:
  LOG-Eintrag 2026-11-15/17; Gebautes, Zeiten und Erkenntnisse in
  `ABGABE_NOTIZEN.md` → „P-B7"; Solo-Tests grün: Platzieren mit
  Gold-Abzug, Schuss-Takt, Kill samt Kopfgeld, Abriss mit 70 %;
  Steckbrief-Werte sind Testwerte, Balancing in P2/M5; Build
  V 0.0.005 für den 18.11. verabredet). Zuschnitt war: Pfeilturm:
  über die Figur platzieren, Ziel in Reichweite, schießen, Monster
  sterben, Gold fließt — der Spaß-Test der Abgabe. (~8–10 h) Aus der
  P-B2-Runde
  dazu: Die Design-Runde entscheidet die Panel-Form am Wächter-Platz
  (alle vier sofort oder Sockel-Upgrade) und die Preisaufteilung
  zwischen Platz und Wahl (DECISIONS → „2026-10-23 — Bau-Erlebnis:
  Kategorie-Leiste und Objekt-Panel"). Seit dem CellContent-Umbau
  (2026-11-07) außerdem: Schreibt der Wächter seine Zelle als
  `CellContent.Tower` in die Bau-Tabelle? Der Enum-Wert ist
  vorgemerkt, sein erster Schreiber kommt hier. Aus der
  Ressourcen-Runde (2026-11-10) dazu: Die P-B7-Design-Runde
  entscheidet auch das Kopfgeld je Monster und die Turmpreise.
  **Stand 2026-11-15:** Die Design-Runde ist abgeschlossen — vier
  DECISIONS-Einträge vom 2026-11-15 (Wächter-Modell: Grundfigur
  mit Spezialisierung am stehenden Turm · Adventure-Namen samt
  Krieger als Nahkreis-Fläche · Preisleiter 50/75/100/150 und
  Kopfgeld-20-%-Regel · Tower in der Bau-Tabelle samt Bau-Regel
  „Türme nur bei gültigem Weg"). Zuschnitt damit präzisiert: P-B7
  baut die **Grundfigur** (Dorfschütze — platzieren bei gültigem
  Weg, `CellContent.Tower`, schießen, Kopfgeld Normal 5, Preis 50);
  Richtungswahl und Stufen kommen mit Alpha/Beta. Die in P-B6b
  angekündigte Turm-Erstattung im Rollback **entfällt ersatzlos**
  (Bau-Regel verhindert den Konfliktfall konstruktiv).
- [x] **P-B8 · Mine + Arbeiter** — **gestrichen am 2026-11-18**
  (Streichrecht gezogen, DECISIONS → „2026-11-18 — P-B8 gestrichen:
  der Tropf trägt den Prototyp"): Der Tropf bleibt die
  Diamanten-Quelle der Abgabe; die echte Mine kommt im
  Alpha-Durchgang, dann gleich im Pendel-Modell (DECISIONS →
  „2026-11-18 — Mine im Zielbild"). Ursprünglicher Zuschnitt:
  Streichkandidat, faktisch Alpha-Material; ersetzt den Tropf aus
  P-B6 durch das echte Minen-Gebäude: Arbeiter kaufen und upgraden
  (Maximalgrenze), Kachel-Kauf-Panel. Notlösung seit der
  Ressourcen-Runde (DECISIONS, „2026-11-10 — P-B8-Zweiteilung"):
  Tropf bleibt, Kacheln kauft ein schlichter Knopf gegen Diamanten.
  (~7–8 h)
- [ ] **P3 · Polish-Merkliste** — gesammelt beim Bauen, fällig
  frühestens mit den Messrunden: Szenen-Hygiene Testarea (die
  Szenendatei trägt einen verwaisten BuildModeController-Datenblock
  ohne GameObject — im Editor unsichtbar, beim Umbau vom 2026-10-31
  übrig geblieben; bei Gelegenheit ausräumen); Fehlklick-Filter beim
  Laufbefehl (Klick ins fremde Gebiet läuft heute ans Ufer, spawnt den
  Ring am unerreichbaren Punkt und storniert die Bau-Warteschlange —
  die harte Grenze erledigt das Insel-NavMesh, das hier ist nur
  Spielgefühl; Kandidat: Ziel vorab per NavMesh-Pfadprüfung ablehnen,
  2026-10-31); Menü-Branding tauschen (trägt noch
  das Isor's-Tower-Logo aus der Übernahme-Kette); Wand-Klick-Filter
  (der Klick-Strahl ignoriert Wände und trifft den Boden dahinter);
  Tick-Rate und Interpolation messen (Latenz,
  `Knowledge/Unity/netzwerk-latenz-anatomie.md`; benannte Ausbaustufe,
  falls die Messung rot wird: deterministische Läufer per
  Route-Playback statt Dauer-Positionssync — Route und Tempo beim
  Spawn, Korrektur nur bei Umbau-Ereignissen; Türme-Unterricht
  2026-12-01); Settings-Anbindung
  der Schalter (Edge-Pan, Freiflug-Grenze, Kamera-Dauerfolgen als
  Option); Spieler-Optik für lose Vorratskacheln (V1 lässt verbunden
  und lose bewusst gleich aussehen — DECISIONS → „2026-10-23 —
  Raster: Zellgröße als Wert, Rig als Prefab"); Halte-Bauen (Platzieren
  bei gehaltener Maustaste, gedrosselt nach dem Halte-Intervall-Muster
  des ClickCommandInput); Klick-Marker auf Kacheln (der Ring spawnt am
  Boden und verschwindet im Kachelinneren — Varianten: Lift als
  Inspector-Wert oder Kacheln in die Ground-Maske, zusammen mit P-B4
  entscheiden); Nummern auf den Queue-Geistern (DECISIONS nennt
  nummerierte Geisterbilder, V1 läuft ohne); Abriss-Modus als drittes
  Werkzeug (viele Kacheln schnell wegreißen, Zuschnitt offen);
  Rechtsklick im Bau-Modus legt das Werkzeug weg (gebaut am
  2027-01-02); Linksklick im Bau-Modus auf ein liegendes Objekt verlässt
  den Modus und öffnet dessen Panel (drei Spielgefühl-Merkposten aus
  der Abbau-Runde, 2026-10-29); UI-Ausgestaltung als eigene große
  Design-Runde nach der Kernmechanik (Upgrades, Panel-Inhalte mit Bild
  und Werten, Hover-Infos, Anordnung, Skill-Icon-Sprache samt
  Slot-Reihen je Klasse (Panel-Muster aus dem G2-Bilddurchgang,
  DECISIONS 2026-12-15) — Karten-Runde 2026-10-29; dabei
  eine Benennungsregel für Canvas-/HUD-Objekte festlegen und in die
  CODE_GUIDELINES geben — Lücke bemerkt beim GameClock-HUD,
  2026-11-08; Interims-Konvention: Objekt heißt wie sein
  Skript-Feld, PascalCase mit Typ-Suffix);
  Optik-Phase samt Asset-Liste (Welt verschönern, Monster- und
  Wächter-Figuren, Gebäude für Mine und Senden — evtl. eines für
  beide —, Bäume, Detail-Texturen; Gebiete optisch unterscheidbar
  machen — Karten-Runde 2026-10-29); Eintritts-/Austritts-Zelle:
  Panel und Upgrades ja oder nein — im Playtest entscheiden; Regel:
  verhalten sie sich anders als normale Kacheln, müssen sie auch
  anders aussehen (Portal-Optik), sonst normale Kachel mit
  Schloss-Symbol im Panel; nur der Abriss bleibt immer tabu
  (Sperre vom 2026-11-02); `CollectReachableCells`: Erreicht-Liste von
  List auf HashSet umstellen (O(1)-Contains statt Listensuche —
  Feinschliff aus der CanReachExit-Runde, 2026-11-07); Player-Standhöhe
  klären (der Player steht auf Kachelhöhe, der Ground liegt einen Tick
  tiefer — wie steht er auf Boden gegen Kachel? Merkposten aus der
  Prefab-Eichung, 2026-11-08); Spur-Versatz beim Monster-Lauf (je
  Monster ein fester seitlicher Versatz von etwa ±0,3 Kachelbreiten,
  rein kosmetisch gegen das Übereinanderlaufen — Überlappung selbst
  ist akzeptiert, DECISIONS → „Sende-Pool", 2026-11-08). **Neu aus
  der großen Design-Runde (2026-11-18, Zielbild in den
  GDD-Entwurf-Einträgen):** Floating-Text-/Effekt-System
  (systemübergreifend: +Gold beim Kill, +Diamanten bei
  Arbeiter-Ankunft, Verkauf/Level-Up); Technik-Wahl Partikel-System
  oder VFX Graph für die Effekte; Click-Sounds und
  Schuss-Animationen; Live-Kamera im Tower-Panel (Render Texture
  auf einen Showroom-Spot, nur bei offenem Panel — Fallback
  statisches Bild); Escape-/Ingame-Menü (Leave, Settings-Zugriff);
  Name-Tags über Figur oder Gebiet; Minimap (Isors Wunsch,
  Zeitfrage); Richtungspfeile als Solo-Lernhilfe (nur Solo, wie
  die Tutorial-Tooltips); Wellen-Zähler im HUD (Monster
  gesamt/übrig aus dem Wellenstart-Schnappschuss). **Aus P4
  übernommen (2026-12-05) — die Abgabetest-Kanten vom 27.11.:**
  NetworkVariable-vor-Spawn-Warnung im Sende-Weg · Join-Namen bei
  gleichzeitigem Beitritt · GameLog braucht Zeitstempel ·
  Editor-Freeze im Multiplayer-Play beobachten (im Build
  gegentesten); die Compiler-Warnungen CS0168/CS0414 bleiben bei
  der Goldmaster-Aufräumrunde (M5).
- [ ] **P-R · Refactor-Merkliste** — angelegt am 2026-11-15
  (DECISIONS → „2026-11-15 — Fertig bauen vor Refactoring").
  Die Vorstufe ist **erledigt am 2026-11-18**: Die große
  Design-Runde ist gelaufen (13 Topics, Ergebnisse als
  Entwurf-Einträge vom 2026-11-18 im GDD; Wächter-Frage
  entschieden — DECISIONS → „2026-11-18 — Wächter-Architektur").
  Neuer Termin (Isors Entscheid, 2026-11-18): Der Refactor startet
  **sofort**, nicht erst im Alpha-Pass — Klasse für Klasse
  gemeinsam durchgehen (die ausgemachte Rückerober-Runde), den
  Bestand aufs Zielbild bringen, die 16 Monster als Kapseln
  einziehen; der Build daraus ist die Abgabe vom 27.11., Fenster
  bis ~24./25.11., dann Abgabe-Fabrik (DECISIONS → „2026-11-18 —
  Große Design-Runde"). Posten:
  **Neu aus der Design-Runde (2026-11-18):** Wächter auf
  Basisklasse „Sucher" + Austeil-Verhalten umbauen (Strategy,
  DECISIONS-Eintrag); Verhaltens-Schnittstelle am Monster-Steckbrief
  für Boss-Skills; Statistik-Sammelstelle je Spieler (Zähler laufen
  ab dem Refactor mit); Wellenende-Kriterium tauschbar halten
  (Karte-leer-Tor gegen festen Takt); Diamanten-Quelle als
  austauschbare Komponente (Tropf → Pendel-Lieferung); Turm-/
  Monster-Werte formelfähig in den Steckbriefen (Skalierung je
  Level). Bestand:
  rigId/gameId/„rig" vereinheitlichen (drei Namen für dieselbe
  Nummer, quer durch BuildModeController, PathGridNet und
  MatchSetup); die Path*-Namensfamilie entzerren (PathGrid ·
  PathGridNet · PathTileView · PathConnectivity sind beim Lesen
  schwer auseinanderzuhalten); dichte Methoden-Bodies mit
  Hilfsmethoden lesbarer machen (Kandidat: WanderRouter.BuildRoute —
  Kachel-Lauf und Wegpunkt-Umwandlung trennen); die drei
  Werkzeug-Bools des BuildModeController zu einem Werkzeug-Zustand
  zusammenfassen (der dritte kam mit dem P-B7-Turm-Werkzeug,
  Fattening-Befund vom 2026-11-15); weitere Posten
  kommen beim Bauen dazu.
  **Stand 2026-11-21, Block 1 durch** (`REFACTOR_LOG.md`): der
  Methoden-Dichte-Kandidat BuildRoute ist erledigt (geteilt in
  CollectRouteCells/ConvertToSurfaceWaypoints); die Path*-Familie
  ist weitgehend entzerrt (PathGrid → BuildGrid, PathTileView →
  TileView, WanderRouter → RoutePlanner; offen nur noch PathGridNet,
  fällig in Block 2); rigId/gameId wartet auf Block 2, die
  Werkzeug-Bools auf Block 3.
  **Neu aus Block 2 (2026-11-21):** GameLog-Endabnahme am Rundenende —
  die Klasse gemeinsam durchgehen, danach entscheidet Isor, ob sie
  als verstanden gilt oder als KI-generiert deklariert wird.
  **Stand 2026-11-21, Block 2 durch** (`REFACTOR_LOG.md`): die
  Path*-Familie ist fertig entzerrt (PathGridNet →
  BuildGridNetMessenger; PathConnectivity bleibt gewollt);
  rigId/gameId ist entschieden (Wort: rigId) und in Messenger,
  MatchSetup und PlayerSpawner abgetragen — Rest je
  Block-Durchgang, TowerNet → TowerNetMessenger fällig in Block 6.
  Nächster Block: 3 · Bau-Werkzeug mit den Werkzeug-Bools und den
  vorderen Tor-Logs.
  **Neu aus Block 3 (2026-11-22):** Demolish entfernt auch Türme —
  Remove-Brief im TowerNetMessenger plus Turm-Layer im
  Demolish-Frame des BuildModeController; fällig in Block 6
  (Isors wiederholter Wunsch, als Feature bewusst aus dem
  Block-3-Refactor herausgehalten). Der Rename TowerNet →
  TowerNetMessenger ist vorgezogen und durch (2026-11-22, mit dem
  Instance-Entscheid); dafür neu für Block 6: der TowerNetMessenger
  hat noch keine einzige GameLog-Zeile — alle Abweisungen stumm,
  Stufen-Hausregel dort nachziehen.
  **Neu aus Block 4 (2026-11-22):** Der Territorial-Check im
  ClickCommandInput (IsValidDestination-Stub) ist mit P-B3 nie
  entstanden — der Code-Kommentar zeigte auf den längst erledigten
  Baustein. Entscheidung vertagt (Feature-Stopp 20.11.): Isors
  NavMesh-Argument — der Fluss trennt die Gebiete im NavMesh, Rüber-
  laufen geht ohnehin nicht — entschärft den Fall; offen bleibt nur,
  dass ein Fehlklick auf Feindgebiet die eigene Bau-Queue cancelt
  und die Figur ans Ufer schickt. Design-Frage für die Alpha.
  Dazu Kamera-Feintuning: Bounds am 22.11. grob eingestellt (für
  den Sichttest), Winkel und Grenzwerte später sauber einstellen.
  **Neu aus Block 5 (2026-11-22):** Die Rollen-Frage der Monster ist
  offen (Einheitstempo ist Platzhalter, DECISIONS 2026-11-22) —
  Isors Ideen für die zweite Achse: Fähigkeiten evtl. für alle
  Typen, unsichtbare Monster, fliegende Monster samt Idee
  „upgradebare Spezialkachel als Flugroute" (selbst als unsicher
  markiert); Referenzen WMW und Legion TD; Monster-Route bewusst
  nicht. Design-Frage für die Alpha. Dazu offen: konkrete
  MonsterSkill-Verhalten, echte Monster-Namen, Send-UI für 16 Typen.
  **Idee für später, genauer (Isor, 2027-01-02):** Der Ghost, oder
  Monster dieser Art, ist vielleicht unsichtbar. Ein spezieller Turm,
  ein Turm-Upgrade oder eine Kachel macht solche Monster in ihrer
  Reichweite automatisch sichtbar, und zwar für alle. Nicht für die
  Alpha eingeplant.
  **Stand 2026-12-10:** Block 6 (Türme) noch nicht gestartet; er
  läuft als Solo-Experiment — Isor baut, Claude plant visuell und
  hilft gestuft auf Zuruf (DECISIONS → „2026-12-07 — Block 6 im
  Solo-Modus").
  **Stand 2026-12-12, Block 6 Muster-Phase durch** (`REFACTOR_LOG.md`
  → Block 6): TowerBase, Obertyp TowerAttackStrategy und der
  SingleTarget-Erbe gebaut, VillageArcher ersetzt und gelöscht,
  Sichttest grün. Arbeitsmodell nachjustiert: Muster gemeinsam,
  Wiederholungen solo (DECISIONS → „2026-12-12"). Offen als
  Solo-Messstrecke: Area/MultiShot/Slow, GameLog-Zeilen im
  TowerNetMessenger, Demolish-Türme, Fragerunde.
  **Stand 2026-12-12 abends:** Area und Chain fertig — MultiShot
  wurde dabei zu Chain (DECISIONS → „2026-12-12 — Chain statt
  MultiShot"). Offen: Slow (vorher Tempo-Naht am Monster),
  GameLog-Zeilen im TowerNetMessenger, Demolish-Türme, Fragerunde
  (Wiedervorlage dort: Position-gegen-Richtung, Wächter-Kette).
  **Stand 2026-12-13:** Der Status-Effekt-Unterbau für Slow steht —
  Erb-Säulen auf beiden Ebenen (`MonsterStatusEffect`/`SlowEffect`,
  `StatusEffectDefinition`/`SlowEffectDefinition` samt Asset;
  DECISIONS 2026-12-13, Protokoll im `REFACTOR_LOG.md`). Offen:
  Monster-Anbau (Effekt-Liste, Annahme mit Stack-Regel,
  Tempo-Rechnung), `SlowAttackStrategy`, Sichttest (Asset-Dauer
  vorher auf 2 s) — danach GameLog-Zeilen im TowerNetMessenger,
  Demolish-Türme, Fragerunde.
  **Stand 2026-12-19:** Einstiegspunkt ist die Effekt-Schleife in
  `Monster.Update()`: Der Startindex greift einen Platz hinter die
  Liste, deshalb läuft mit diesem Stand kein Monster. Die Asset-Dauer
  steht schon auf 2 s. Nach der Fragerunde kommt die Gefühlsrunde mit
  allen vier Angriffsarten (Strategie im Asset des VillageArcher
  tauschen, er ist der einzige baubare Turm).
  **Stand 2026-12-27, Block 6 im Code zu** (`REFACTOR_LOG.md` →
  2026-12-27): Slow fertig und im Spiel bestätigt; statt einer
  `SlowAttackStrategy` gibt es die On-Hit-Liste am Turm-Steckbrief
  (DECISIONS 2026-12-27). Der Hinweis zum Startindex vom 2026-12-19
  war überholt, die Schleife stimmte. Log-Zeilen im TowerNetMessenger
  und Abriss von Türmen gebaut. Offen: Gefühlsrunde mit drei
  Angriffsarten (mit und ohne Slow), Fragerunde.
  **Reihenfolge bis 04.01.** (Isor, DECISIONS 2026-12-27): 1 Fehler
  aus dem Gutachten (erledigt) · 2 Türme abreißen, Log-Zeilen
  (erledigt) · 3 Sieg und Niederlage samt Endszene · 4 Turm-Katalog im
  Netzweg (Befund B4), vier Turm-Rollen, Auswahl im Panel · 5 alle
  Monster-Typen sendbar · 6 Mine mit pendelnden Arbeitern · 7 HUD und
  Panels funktional · 8 Turm-Stufen, Monster-Rollen · 9
  Spielgefühl-Kanten, Lade-Timeout · 10 Vier-Spieler-Test, Build an
  die Tester.
  **Gutachten:** B1, B2, B5, B6 behoben; B3, B4, B7 bis B19 noch nicht
  durchgegangen (`_HARNESS_Pathmakers_Gutachten.md`).
  **Merkposten:** Dreimal „Screen position out of view frustum (nan)"
  beim Start aus `Camera.ScreenPointToRay`, ohne Folgen · Frage für
  den Tester-Fragebogen: Wirkt der Rollback fair?
  **Stand 2026-12-28, Schritt 3 begonnen** (DECISIONS, zwei Einträge
  vom 2026-12-28): Design-Runde durch. Gebaut und im Solo-Test
  bestätigt: Rundenzähler in der `GameClock`, `TryEliminateSeat` und
  `CountSeats` im `MatchSetup`, Ereignis `LivesChanged` an der
  `LivesBoard`, `MatchReferee` (Null erkennen, Platz ausscheiden
  lassen, Platz ausrechnen und loggen). Zu prüfen: Der `MatchReferee`
  muss am GameNetwork-Objekt beider Szenen hängen (GameWorld und
  Testarea). Offen, in dieser Reihenfolge: Platz und Runde je Feld als
  Brett-Werte speichern · Schwelle prüfen, Partie-Zustand „beendet" ·
  Feld-Abbau (Monster, Kolonne, Sends, Kacheln, Türme, Figur,
  Türsteher am Host) · Partie-Ende auf jedem Rechner samt
  Schnappschuss mit Ausgeschiedenen · Popup und Endszene mit Platz und
  Runde · Verlassen als Ausscheiden. **Zwei Entscheidungen von Isor
  stehen aus:** Rig-Objekt vor dem Feld-Abbau (B3) · Verbindungsverlust:
  Beschluss vom 2026-10-29 behalten oder ablösen. Merkposten: Die
  Systemliste `SYSTEME.md` kennt die Ordner Towers und Diagnostic noch
  nicht; die Artifact-Seite „System · Pathmakers-Karte" steht auf dem
  Stand von Mitte November.
  **Stand 2026-12-28 (nachmittags), Regel-Kern und Ausgang stehen**
  (DECISIONS, zwei weitere Einträge vom 2026-12-28; LOG): Gebaut und im
  Solo bestätigt sind das Ergebnis-Brett im `MatchReferee` (Platz und
  Runde je Feld), Schwelle und Partie-Zustand, das Ereignis
  `MatchFinished`, der Schnappschuss mit Ausgeschiedenen, die
  Endszenen-Zeile mit Platz und Runde und `MatchExit` (Quit und
  Partie-Ende, der Host geht zuletzt). Gebaut, aber nur im Mehrspieler
  prüfbar: die Sieger-Zeile. Der Prüfpunkt von oben ist geklärt: Die
  Testarea hat keine Bretter, der `MatchReferee` gehört nur in die
  GameWorld. **Offen:** Rest der Endszene (Überschrift „Gewonnen",
  Sortierung nach Platz, Endrunde) · Popup für den Verlierer, wenn die
  Partie weiterläuft · Verlassen als Ausscheiden (wartet auf Isors
  Entscheidung zum Verbindungsverlust) · Feld-Abbau (wartet auf Isors
  Entscheidung zum Rig-Objekt, B3) · `MatchExit` in der Testarea ans
  GameNetwork-Objekt hängen, bis dahin schreibt der Quit-Knopf im Gym
  einen Fehler. Claudes Vorschlag zur Reihenfolge, von Isor nicht
  entschieden: Endszene und Popup vor dem Feld-Abbau, weil sie an
  keiner offenen Entscheidung hängen.
  **Mehrspieler-Test ganz am Schluss** (Isor, 2026-12-28): Partie läuft
  nach dem ersten Ausscheiden weiter · endet beim letzten Aktiven ·
  Platz und Runde kommen bei den Gästen an · die Sieger-Zeile stimmt ·
  die Gäste wechseln von selbst in die Endszene und sehen alle Plätze ·
  der Host geht zuletzt.
  **Merkposten für die Refactor-Liste** (Isor, 2026-12-28): Hat der
  `MatchReferee` zu viele Aufgaben? · `MatchSnapshot.Capture` bekommt
  fünf Dinge übergeben, Kandidat für ein Bündel-Objekt. Dazu ein
  Befund: Im Arbeitsbaum des Unity-Repos ist `Oswald Bold SDF.asset`
  nach den Testläufen verändert (rund 1.500 Zeilen), ohne dass jemand
  die Schrift angefasst hat.
  **Stand 2026-12-29, StatsBoard steht, beide Entscheidungen gefallen**
  (DECISIONS, drei Einträge vom 2026-12-29; LOG): Verbindungsverlust
  zählt als Ausscheiden, das Rig-Objekt kommt schmal vor dem
  Feld-Abbau. Gebaut: `StatsBoard` samt sieben Meldestellen, in der
  GameWorld verdrahtet, ein Kill läuft ohne Fehler durch. **Die
  Testarea ruht** (Isor): `MatchExit` wird dort nicht mehr angehängt,
  der Quit-Fehler im Gym bleibt als bekannte Kante. **Offen, in dieser
  Reihenfolge:** `MatchSnapshot` holt die sechs Zähler und die
  Endrunde ab · Endszene mit „Game Results" und Tabelle, nach Platz
  sortiert (Details zu Endrunde, „playing"-Zeilen und Spielername von
  Isor noch zu bestätigen) · Popup für den Verlierer · Komponente
  `Rig`, dabei `gameId` zu `rigId` in `LivesBoard` und `ResourceBoard`
  · Feld-Abbau mit einer benannten Stelle für den späteren
  Partikel-Effekt · Abgang und Verbindungsverlust als Ausscheiden ·
  Mehrspieler-Test. **Merkposten für die Refactor-Liste:**
  `InitializeMonster` hat acht Parameter, Kandidat für ein
  Bündel-Objekt · der breite Rig-Weg (Türme, Send-Pool und letzter
  guter Weg ziehen ans Rig) · der Name `rigId` selbst, falls Isor ein
  besseres Wort findet. Befund: `Oswald Bold SDF.asset` ist im
  Arbeitsbaum erneut verändert.
  **Stand 2026-12-29 (abends), die Kette ist geschrieben, der
  Mehrspieler-Test fehlt** (DECISIONS, vier weitere Einträge vom
  2026-12-29; LOG): Gebaut und im Solo bestätigt sind Schnappschuss
  mit Zählern und Endrunde, die Endszenen-Zeile, die Komponente `Rig`
  samt der einen Liste im `MatchSetup`, `gameId` zu `rigId` und der
  Feld-Abbau (Kacheln per `game.log`, Türme, Monster und Figur nach
  Isors Beobachtung). Gebaut, aber nur mit zwei oder drei Spielern
  prüfbar: Sortierung nach Platz und „still playing" · Popup
  `DefeatPanelUI` · Türsteher · Kolonnen-Stopp · Abgang und
  Verbindungsverlust als Ausscheiden. **Zuerst, vor allem Neuen**
  (Isor, 2026-12-29): gemeinsamer Durchgang durch alles, was Claude an
  diesem Abend schrieb; jede Änderung trägt eine Kopfzeile vom 29.12.
  in ihrer Datei. **Offen:** Mehrspieler-Test (die Liste von oben,
  dazu die fünf Punkte dieses Stands) · die 40 Warnungen der
  Unity-Konsole lesen · Startreihe beim Abbau stehen lassen oder
  nicht (Isor) · neue HUD-Anzeigen für Gold, Diamanten, Kacheln,
  Income, Phase und Runde samt Knopf zum Kachel-Kauf, die alten sind
  abgeschaltet · `SendBuilding._gameId` zu `rigId` mit
  `FormerlySerializedAs` · Profilname im Schnappschuss · echte
  Tabelle in der Endszene · die Namen `AlteHUD` und `NeueHUD` (Isor).
  Bekannte Kanten: Der Host-Abgang mitten in der Partie wertet
  nichts · die Testarea läuft ohne Rigs nicht mehr · die zwei
  Einmal-Werkzeuge `Tool_BuildDefeatPanel` und `Tool_BuildRigs` haben
  ihren Dienst getan und können ins Archiv · die KI-Kopie und das
  Original teilen sich Port 7777, es kann nur eines hosten. Der
  Abgabe-Abschnitt zu Sieg und Niederlage ist nicht geschrieben.
  **Stand 2026-12-30, Durchgang erledigt, HUD-Gerüst steht, das
  Sende-Panel ist bei Etappe 4 von 6** (DECISIONS, drei Einträge vom
  2026-12-30; LOG): Erledigt sind der Durchgang durch den 29.12. und
  `SendBuilding._gameId` zu `_rigId` (von Hand, ohne
  `FormerlySerializedAs`). **Der Mehrspieler-Test ist vertagt, bis
  alles für die Alpha steht** (Isor). Er umfasst dann drei Läufe (zwei
  Spieler · drei Spieler mit Ausscheiden mitten in der Welle · Abgang
  und Quit samt „still playing", Türsteher, Sende-Ziel, Sortierung)
  und vier Prüfpunkte aus dem Durchgang: spätes Monster nach dem
  Abbau · Kacheln kommen zurück · die Uhr hängt · das Popup blitzt.
  **Sende-Panel, zweite Session am 2026-12-30: Etappe 3 von 6
  fertig** (LOG; DECISIONS, zwei weitere Einträge vom 2026-12-30).
  Erledigt: Layout (Raster 4 × 4, Karte mit Bildplatz,
  Vorrat-Platzhalter, Preis und Münze) · Etappe 3 Klick sendet · der
  X-Knopf · Schließen per Klick daneben, als gemeinsamer
  `PanelBlocker` für alle Info-Panels.
  **Seit dem Abend des 2026-12-30 auch fertig: Etappe 4 von 6**, die
  Hover-Infobox samt Datenblatt-Feldern (DECISIONS, „Infobox des
  Sende-Panels").
  **Offen in dieser Reihenfolge:** kleines Monsterbild auf der Karte
  aus `Icon` füllen (`MonsterIcon`, Feld und eine Zeile in `Setup`) ·
  Etappe 5 Ausgrauen · Etappe 6
  Vorrat als eigenes Brett am Host · Namen, Texte und Bilder für die
  16 Monster-Assets und ein Bild des Sendegebäudes · Effekt-Zeile der
  Infobox, sobald es die erste Fähigkeit gibt · das Einmal-Werkzeug
  `Tool_BuildSendInfoBox` nach dem Feinschliff ins Archiv ·
  `SendBuildingPanelUI` von der `P_HUD`-Wurzel aufs Panel · die alte
  Methode `SendGruntOnClick` entfernen (hängt nur noch am
  ausgeschalteten `Button_Send`) · Münz-Sprite ins `CoinIcon`.
  **Merkposten Sende-Panel:** Die Aufteilung ist eine Startfassung
  (Isor unsicher, Look offen) · der Hinweistext „Sends to …" später
  vielleicht als Tutorial-Tipp im Solospiel · das Objekt `TileBar` im
  Prefab ist die Titelleiste und sollte `TitleBar` heißen.
  **Danach** (Isors Tagesplan): Mine mit pendelnden Arbeitern ·
  Turm-Katalog · die HUD-Anzeigen, neu dabei Profilname und Leben.
  **Vor dem Tester-Build zurückstellen:** Startleben im `LivesBoard`
  stehen als Testwert auf 3. **Merkposten für die Refactor-Liste:**
  `MatchReferee` mischt Inspector-Felder und `Instance` ·
  `LobbyPlayerSpawner` und `PlayerSpawner` auf Dopplung prüfen. Das
  Einmal-Werkzeug `Tool_BuildHudSkeleton` hat seinen Dienst getan und
  kann ins Archiv. Nicht eingeordnet: Stream-Notiz vom 2026-12-28
  (Silvester- und Geburtstags-Layouts).
  **Stand 2026-12-30 (abends), das Sende-Panel ist fertig: alle
  sechs Etappen gebaut und im Solo bestätigt** (LOG; DECISIONS, zwei
  Einträge vom 2026-12-30 zu Ausgrauen und Sende-Vorrat). Neu sind
  das Monsterbild auf der Karte, Etappe 5 und Etappe 6 mit der Klasse
  `SendStockBoard`. Nur am Host geprüft; ob Vorrat und Ausgrauen bei
  einem Gast ankommen, gehört in den Mehrspieler-Test.
  **Reste am Sende-Panel:** Namen, Texte und Bilder für die 16
  Monster-Assets (nur `SO_Monster_04` trägt ein Bild) und ein Bild
  des Sendegebäudes · Effekt-Zeile der Infobox · `SendGruntOnClick`
  samt dem ausgeschalteten `Button_Send` entfernen · Münz-Sprite ins
  `CoinIcon` · `TileBar` zu `TitleBar` · `SendBuildingPanelUI` von
  der `P_HUD`-Wurzel aufs Panel · `Tool_BuildSendInfoBox` ins Archiv.
  **Merkposten:** Bei leerem Vorrat graut die Karte nicht aus, im
  Spieltest noch einmal ansehen (Isor) · sollen Bosse langsamer
  nachfüllen (Isor) · der Nachfüll-Takt steht in der Szene als
  Testwert auf 3 statt 5 Sekunden, vor dem Tester-Build
  zurückstellen · wenn Turm- und Minen-Panel denselben Aufbau
  bekommen (Titel, großes Bild, Beschreibung, Karten), ein
  gemeinsames Basis-Prefab mit Varianten prüfen, entschieden wird am
  zweiten Panel (Isors Frage) · der Abgabe-Abschnitt zum Sende-Panel
  ist nicht geschrieben.
  **Danach** (Isors Tagesplan, unverändert): Mine mit pendelnden
  Arbeitern · Turm-Katalog · die HUD-Anzeigen.
  **Neu beim HUD-Bau (Isor, 2027-01-01):** `IngameMenuPanelUI.IsOpen`
  ist static und damit ein Wert für die ganze Klasse, aber nichts
  stellt sicher, dass es nur ein Menü-Panel in der Szene gibt. Prüfung
  in `Awake` nachrüsten: Ein zweites Panel meldet sich im GameLog. Ob
  es sich dabei auch selbst entfernt, ist offen.
- [ ] **P-T · Cheat-Tool für Playtests** — **Version 1 gebaut am
  2027-01-01** (`Tool_TestWindow`, DECISIONS → „2027-01-01 —
  Testfenster für Spieltests, von der KI geschrieben"). Offen: die
  Änderungs-Knöpfe im Spiel prüfen · Entscheid, ob `GameClock` ein
  „Bauphase überspringen" bekommt. Ursprünglicher Auftrag: Editor-Tool, das den
  Spielstand zum Testen beeinflusst (Runde setzen, Tiles und Gold
  geben, Ähnliches). Entschieden am 2026-11-21: wird KI-geschrieben
  (deklariert, Werkzeug-Politik); bewusst **ohne Termin** — nichts
  für die laufende Refactor-Runde, Zuschnitt wird beim Anpacken
  entschieden.
- [ ] **P-D1 · Buchungszeitpunkt und Schuss-Deko** — Design-Merkposten
  aus dem Türme-Unterricht (2026-12-01), fällig mit den
  Schuss-Animationen, spätestens in der Alpha: **eine** Buchungsregel
  für alle Türme — Sofort-Buchung (heutiger Stand, kein Overkill)
  gegen Einschlag-Buchung mit Flugzeit als Steckbrief-Wert (Buchung
  und Optik fallen zusammen, an die Animationsdauer koppelbar; Preis:
  Overkill plus Flugzeit-Timer je Schuss). Isor tendiert zum
  Einschlag; Entscheid erst mit echten Animationen im Playtest. Dazu
  die Bau-Regeln der Deko, wenn sie kommt: Geschosse sind lokales
  Theater je Rechner (kein NetworkObject je Schuss), aus einem
  Objekt-Pool statt Dauer-Instantiate; host-seitig
  `OverlapSphereNonAlloc`, sobald die Turmzahl wächst.
- [ ] **P-O1 · Monster-Pooling** — Merkposten von Isor (2026-12-27),
  fällig mit der technischen Politur Richtung Goldmaster: Monster
  wiederverwenden statt je Spawn neu erzeugen (in den Pool zurück,
  Position setzen, Komponenten an- und abschalten). Zuerst messen, ob
  das Spawnen bei vielen Monstern überhaupt bremst. Zu klären: der
  NGO-Weg für gepoolte Netz-Objekte, und was ein Monster beim
  Wiederverwenden zurücksetzen muss (`MonsterState` auf Alive,
  Effekt-Liste leeren, Leben, Wegpunkt-Index).
- [ ] **P-O2 · Effekte sichtbar machen** — Merkposten aus dem
  Slow-Baustein (2026-12-27), fällig mit der Optik-Phase: Ein
  verlangsamtes Monster braucht ein Zeichen, am besten mit ablesbarer
  Stapelzahl. Die Effekt-Liste lebt nur auf dem Host; für die Anzeige
  auf den Gästen muss eine kleine Information übers Netz (etwa die
  Stapelzahl als NetworkVariable am Monster).
- [ ] **P-O3 · Turm-Vorschau und Abriss-Optik** — Isors Zielbild
  (2026-12-27). **Gebaut am 2026-12-27:** Beim Abreißen färbt sich der
  echte Turm (`TowerBase.SetDemolishMark`, MaterialPropertyBlock).
  Dazu die Vorschau beim Platzieren: `TileGhost` heißt jetzt
  `BuildGhost` und dient Kacheln wie Türmen, das Vorschau-Prefab steht
  als Feld im Turm-Steckbrief (kein switch), getestet. Die
  Markierungen wartender Bauaufträge (`BuildOrderQueue`) zeigen bei
  Turm-Aufträgen die Turm-Vorschau; von Isor im Spiel bestätigt
  (2026-12-27). **Offen, Optik-Phase:**
  Hervorheben statt Einfärben (etwa Umriss) und ein Auflöse-Effekt,
  wenn der Turm abgerissen wird.
- [ ] **P-O4 · Effekte an den HUD-Anzeigen** — Isors Liste aus der
  Design-Runde vom 2026-12-30, fällig mit der Optik-Phase: Katsching
  und Münz-Partikel bei der Einkommens-Auszahlung · ein Herz, das
  bricht und fällt, bei Lebensverlust · Flüssigkeit im Wellen-Balken.
  Voraussetzung aus der Alpha: Jede Anzeige meldet ihre Wertänderung,
  Ton und Effekt hängen sich nur an (DECISIONS → „2026-12-30 — HUD:
  Belegung der Zonen").
- [ ] **P-A1 · Alpha-Bau ab dem 31.12.** — Auftrag aus der
  Design-Runde vom 2026-12-30 (spät), in der nichts gebaut und nichts
  im Projekt geändert wurde; alle Entwürfe stehen in DECISIONS, acht
  Einträge vom 2026-12-30 ab „Alpha-Zuschnitt". **Reihenfolge
  (Isor):**
  0 Basis-Prefabs aus dem Sende-Panel gewinnen, das Sende-Panel wird
  die erste Variante ·
  1 Mine komplett: Uhr am Host, Ereignis „abgeliefert" mit
  Gutschrift, pendelnde Figur, Warteschlange und Maximum, Minen-Panel,
  Traglast, Kachel-Kauf, Arbeiter-Kapsel ·
  2 Turm-Katalog (Befund B4), alle Klassen mit ihren Stufen,
  Turm-Panel ·
  3 HUD: Kapseln, Wellen-Balken samt Summe übers Netz, Leiste mit den
  Gebäude-Slots ·
  4 Kamera-Fahrt ·
  danach Audio-Anschluss, Platzhalter-Assets, Mehrspieler-Test,
  Tester-Build, GDD-Update und Präsentation.
  **Stand 2026-12-31:** Schritt 0 ist fertig, im Solo bestätigt
  (LOG-Eintrag 2026-12-31; DECISIONS → „2026-12-31 — Panel-Basis:
  `P_PanelBase` samt `DetailsView`"). Karte, Wert, Kapsel und Slot als
  Bausteine entstehen, wenn das erste Teil sie braucht. Als Nächstes
  Schritt 1, die Mine.
  **Stand 2026-12-31, abends (V 0.0034):** Der Umbau vor der Mine ist
  fertig, alle sechs Host-Anfragen prüfen den Absender. Von der Mine
  stehen `MineBoard`, `MineClock`, `MinerSpawner` und `MinerView`: Der
  erste Miner läuft und liefert (DECISIONS → „2026-12-31 — Mine: vier
  Klassen, `Miner` statt Worker"). **Kaufen, Host-Seite:**
  fertig und im Solo bestätigt (V 0.0035).
  **Traglast-Upgrade, Host-Seite:** fertig und im Solo bestätigt
  (V 0.0036).
  **Kachel-Kauf:** in den `MineNetMessenger` umgezogen, Tropf weg, im
  Solo bestätigt (V 0.0037).
  **Sende-Vorrat:** eigene Nachfüll-Zeit je Platz (V 0.0038).
  **Minen-Panel:** gebaut und im Solo bestätigt (V 0.0039).
  **Leiste:** schaltet Panels direkt um, dasselbe Symbol schließt, im
  Solo bestätigt (V 0.0040).
  **Klick auf Gebäude:** `BuildingSelector` für Sende-Gebäude und Mine,
  beide im Spielfeld-Prefab, im Solo bestätigt (V 0.0041).
  **Damit ist Schritt 1 gebaut.** Offen daran: „Add 500
  Diamonds" am `MineNetMessenger` entfernen, sobald das Testfenster
  geprüft ist (die drei anderen Test-Einträge sind seit dem 01.01.
  weg) · Mehrspieler-Test für Umbau, Mine und Panel mit
  Isors Freundin am nächsten Abend (Isor, 2027-01-01, nachts; Isor
  bündelt solche Tests sonst ans Ende) · ▲ beim Drüberfahren
  (DECISIONS 2026-12-30) · Bilder und Symbole.
  Für „fertig" fehlt außerdem der Mine-Abschnitt in
  `ABGABE_NOTIZEN.md` (Zeiten und Entscheidungen stehen in LOG und
  DECISIONS), nach dem Mehrspieler-Test.
  **Schritt 3, das HUD,** kam vor Schritt 2 (Isor,
  DECISIONS 2027-01-01): Top Right (**gebaut am 01.01.**, im Solo
  bestätigt) · Bottom und Top Left (**gebaut am 01.01.**, V 0.0043, im
  Solo bestätigt) · Top Center (**gebaut am 01.01.**, V 0.0044, im Spiel
  bestätigt). Entwürfe: DECISIONS, Einträge vom 2027-01-01.
  **Damit ist Schritt 3 gebaut.** Dazu die Kachel-Sperre während der
  Welle (V 0.0045, im Spiel bestätigt; DECISIONS 2027-01-01).
  **Schritt 2, die Türme, läuft.** Gebaut am 2027-01-02 und im Solo
  bestätigt: Katalog, fünf Steckbriefe, `TowerSpawner`, Verzeichnis im
  `Rig`, Messenger-Umbau, Namen über den Türmen (DECISIONS 2027-01-02).
  Ebenso gebaut und im Solo bestätigt: Ausbilden am Host, Stufen 1 bis
  5 als Tabelle (Testwerte) und Sell mit 70 % vom gesamten Wert.
  Ebenso das Turm-Panel mit beiden Ansichten und Skill-Slots sowie die
  Turm-Befunde A2, M7, L5, L6 und N9 (V 0.0048). **Damit ist Schritt 2
  gebaut.** Offen an den Türmen: echte Werte (Monster-Runde), Bilder von
  Türmen und Skills, der Test mit Gast.
  **Die Monster sind umgebaut** (2027-01-02, V 0.0050, im Solo
  bestätigt): Werte, Texte, Prefabs, Katalog und Messenger (DECISIONS
  2027-01-02). Offen: Bilder (der Pumpkin zeigt ein Häkchen), Boss-Skills
  für später, der Test mit Gast.
  **Kommentar-Durchsicht erledigt (2027-01-02, V 0.0051):** siehe LOG.
  Nebenfunde der Agenten, nur gelesen, nicht gespielt und noch nicht
  entschieden. Nächste Session: zusammen mit dem Gutachten nacheinander
  durchgehen, das meiste soll weg.
  - `LoadingCanvas`: Jede Rückkehr ins Menü legt wohl einen zweiten an
    (`ALPHA_PRUEFLISTE.md`, 4c).
  - `MatchExit` verlässt die Online-Sitzung nicht (Gutachten M4).
  - `ChainAttackStrategy`: Ein Sprung prüft nicht, ob das Monster noch
    lebt, und kann an einem gerade besiegten verpuffen.
  - `MinerSpawner`: Findet er das Rig nicht, versucht er es jeden Frame
    neu und schreibt jedes Mal eine Fehlerzeile.
  - `TileView`: Je Kachel entsteht eine Material-Kopie, die beim
    Entfernen liegen bleibt.
  - `IngameMenuPanelUI`: schaltet seine Eingabe an, aber nie ab.
  - `TowerPanel.FormatValue`: dunkles Grün und Rot; Dreieck und
    Vorzeichen tragen die Bedeutung mit.
  - `ClickCommandInput.IsValidDestination` gibt immer true zurück; der
    Gebiets-Check beim Laufen fehlt noch.
  - Aufräumen: `StartGame` im `MainMenuController` ruft niemand, der
    Test-Haken „Add 500 Diamonds" in `MineNetMessenger`, unbenutzte
    `using` in `TowerClassCard` und `WaveBoard`, fehlende Summaries an
    mehreren Methoden.
  - Lageplan: Die Fußzeile (`vorlage.html`) nennt noch Testpreise, die
    Turm-Bilder rechnen noch mit 1000 Gold.
  **Vor dem Build für So 03.01., offen aus dem Gutachten vom
  2027-01-01 (Claudes Reihenfolge, von Isor noch nicht bestätigt):**
  Probe-Build · K1 „Play Alone" nach Online-Match · K2 Host geht, Gast
  hängt · M3 Nachzügler sperren · M1 erste Bauphase länger · L1 Fehler
  ins GameLog · L10 Maus-Regler ausblenden · Vorrat füllt alle 3 statt
  5 s nach (Testwert) · Einmal-Werkzeug aus `Assets/Editor` nehmen.
  Der letzte Build ist V0.0.005 vom 27.11.2026.
  **Ablauf bis zum Test (Isor, 2027-01-02):** erst alles fertig bauen,
  dann Probe-Build, Fehler suchen, beheben und refactoren, polieren
  wenn Zeit ist, dann Test übers Internet mit einem Freund am
  So 03.01. mittags. Kamera-Fahrt und Audio-Anschluss erst nach dem
  Tester-Build ist Claudes Vorschlag, nicht entschieden.
  Offen am HUD: echte Symbole und Look · Match-Ende mit dem neuen HUD
  prüfen · mit Gast prüfen: Kaufen, Abbrechen, Income, Name, Leben,
  Warten ohne Timer, Balken auf dem richtigen Feld, Kachel-Sperre je
  Feld · schönere Anzeige der Kachel-Sperre, falls Isor eine Idee hat ·
  Abriss-Knopf im `TilePanel` während der Welle sperren · GDD-Update: Die
  Leiste hat keinen Laufbefehl mehr, dafür Mine; Kapitel „HUD" und
  „Steuerung" · Statistik auf der Tab-Taste steht im GDD, ist für die
  Alpha aber nicht eingeplant.
  Ziel Fr 01.01.; Türme bis Sa 02.01.; So 03.01. Kleinigkeiten,
  Kamera-Fahrt und Audio-Anschluss, abends Tester-Build; Mo 04.01.
  verschicken. Test zu zweit mit Isors Freundin am
  So 03.01. vor dem Build (Isor, 2027-01-01). Ab Montag offen:
  Platzhalter, Refactor-Runde oder gemischt.
  Feste Termine dazwischen: Mo 04.01. und Di 05.01. Unterricht von
  16:00 bis 18:30 im englischen Kurs (Isor). Do 07.01. ist frei (Isor, Kalender).
  Präsentation: gehalten Do 14.01., 15:30 vor Ort. Zu klären (Isor,
  Canvas): ob das PDF schon zur Abgabe am 08.01. gehört, wie im
  Vorjahr (`Uni/Semester_3/VORJAHR_AUFGABEN.md`).
  **Türme, im Code nachgelesen am 2027-01-01 (Claude, auf Isors
  Zuruf):** Da sind Bauen, Abreißen mit 70 %, Zielwahl, Feuertakt und
  das Verhalten aller vier Klassen: Krieger `SingleTarget`, Magier
  `AreaTarget`, Druide `SingleTarget` mit `SlowEffect`, Archer `Chain`.
  Katalog, Steckbriefe, Ausbilden, Stufen und Sell sind seit dem
  2027-01-02 gebaut. Das Panel ebenso (V 0.0048). Die
  Schätzung dazu war 7 bis 9 h statt 10 bis 12 h, geeicht an den
  Käufen und am Panel der Mine.
  **Monster ausarbeiten (Merkposten Isor, 2027-01-01; bis auf Bilder
  und Boss-Skills erledigt am 2027-01-02):** Alle 16
  Steckbriefe sind da und sendbar, mit Leben, Preis, Einkommen und
  Kopfgeld nach Formel. Es fehlen: Namen und Beschreibungen (vier Namen,
  nur Testtexte) · Bilder (eines da) · die Unterschiede, denn alle
  laufen mit Tempo 2, die Rollen-Frage soll laut DECISIONS 2026-11-22
  die Alpha entscheiden · die vier Boss-Skills (`MonsterSkill` ist nur
  die Naht, keine Umsetzung). Zuerst das Design mit Isor, dann Werte
  eintragen, dann die Skills.
  **Spielwerte gehören in diese Runde (Isor, 2027-01-01):** Alles, was
  heute eingetragen ist, sind Testwerte, auch der Archer-Schaden 1,
  3 Start-Leben und 1000 Start-Gold. Echte Werte gibt es noch nicht.
  Der Turm-Schritt baut deshalb mit Testwerten.
  **Gutachten vom 2027-01-01:** `_HARNESS_Pathmakers_Gutachten_2027-01-01.md`,
  noch nicht mit Isor durchgegangen. Vor dem ersten Boss-Skill M6 lesen.
  **Idee (Isor):** Kacheln mit Shift im Fünferblock kaufen; die Anfrage
  bekäme dann eine Anzahl, die der Host prüfen muss.
  **Für den Animations-Schritt:** Tempo und Abstand der Mine
  feinstellen. Dort auch beurteilen, ob sich überlappende Miner stören:
  Im Test am 2026-12-31 lief Miner 2 fast genau in Miner 1 (0,3 s
  Abstand), und beim Entgegenkommen laufen sie durcheinander durch.
  Isor will das erst mit echten Figuren entscheiden, nicht an Kapseln.
  Der Vorschlag mit festen Startplätzen steht in DECISIONS →
  „2026-12-30 — Mine: Pendel aus der Host-Uhr".
  **Zum Lade-Timeout dazu (gemessen 2026-12-31, Solo im Editor):** Alle
  Uhren stellen sich beim Spawn, und die Server-Zeit springt danach um
  rund 6 s nach vorn. Die erste Bauphase dauerte 4 statt 10 s, der
  erste Miner lieferte sofort statt nach 5,5 s; danach stimmen alle
  Takte. Vermutlich die Ladezeit der Szene, nicht belegt. Betrifft
  `GameClock`, `ResourceBoard`, `SendStockBoard` und `MineBoard`. Zu
  lösen an einer Stelle: Uhren erst starten, wenn alle geladen haben.
  **Beim Anfassen mitnehmen:** `MatchExit` sucht fünf Boards in der
  Szene statt per Inspector-Feld · der Name `rigId` stört Isor,
  Vorschlag `seatId`, Entscheid offen · die Variable `now` in
  `GameClock`, `ResourceBoard` und `SendStockBoard` wird
  `currentServerTime` (Isor) · ein ausgeschiedener Sitz bekommt weiter
  Lieferungen (gehört zu Befund F9).
  **Kleine Reste aus Schritt 0:** Titel des Sende-Panels steht noch als
  „SendBuilding" in der Basis, und `Default Name` am `SendPanel` steht
  seit dem Umbau ebenfalls ohne Leerzeichen (Prefab und Szene) ·
  Feldnamen `_tileInfoPanelUI`, `_towerInfoPanelUI` und
  `_sendBuildingPanelUI` tragen noch die alten Namen (Verweise in der
  Szene, deshalb gesondert) · `TilePanel` und `TowerPanel` stehen noch
  nicht auf der Basis · die Einmal-Werkzeuge `Tool_BuildHudSkeleton`
  und `Tool_BuildSendInfoBox` suchen Namen, die es nicht mehr gibt.
  **Zuerst im Original-Code nachlesen** (nur dort, nicht in der
  KI-Kopie): wie Turm und Steckbrief zusammenhängen und welche
  Klassen es gibt · wo der Kachel-Kauf sitzt · ob das Escape-Menü ein
  eigenes Fenster ist · woher der Spielername kommt · die
  Canvas-Scaler-Einstellung in `P_HUD` · ob das Kamera-Skript mit
  einem Zielpunkt arbeitet.
  **Schätzung (Claude, geeicht am Sende-Panel mit rund einem Tag):**
  Basis und Mine 9 h · Turm-Katalog und Turm-Panel 10 bis 12 h · HUD
  6 bis 8 h · Kamera 3 h · Audio-Anschluss 2 h · Platzhalter 6 bis
  8 h · Mehrspieler-Test samt Fehlern 6 bis 8 h · Tester-Build und
  Fragebogen 2 h; zusammen 44 bis 52 h, dazu GDD-Update und
  Präsentation 6 bis 8 h. Dagegen stehen bis zum 06.01. rund 52 h
  (31.12. bis 03.01. und 06.01. je etwa 8 h, 04. und 05.01. je etwa
  6 h wegen Unterricht ab 19:00). Der Tester-Build liegt damit eher
  am 05. oder 06.01. als am 03.01.
  **Gemessen (Grindstone, Isors Angabe am 2026-12-30):** 137,5 h
  gesamt, der 30.12. allein 11:00 h in sechs Slices. Am 31.12.
  kamen 8 h 26 dazu, zusammen rund 146 h; mit dem 01.01. bis
  20:11 (5 h 52) rund 152 h; mit dem 02.01. bis 20:11 (6 h 50)
  rund 159 h. Das GDD plant bis einschließlich Alpha 200 h ohne Reserve.
  **Fragebogen-Merkposten:** Soll das Turm-Panel nach dem
  Ausbilden offen bleiben und gleich die neue Klasse zeigen, oder
  zugehen? (Isor, 2027-01-02; heute bleibt es offen, entschieden wird
  nach den Antworten, Ende Alpha oder Beta) · Sell sofort gefunden · Sterne statt
  „Level" · Auswählen und Train richtig oder lieber ein Klick · fehlt
  an den Diamanten eine Füllung bis zur nächsten Lieferung, wie beim
  Income (in der Alpha weggelassen, Isor 2027-01-01) · Balancing (Klassen zu
  stark oder zu schwach, Preise) · Reihenfolge der 16 Monster:
  Alle auflisten, die Tester geben jedem eine Nummer, vom niedrigsten
  bis zum höchsten (Isor, 2027-01-02).
  **GDD-Update-Merkposten:** Sell beim Villager · Train-Knopf · Leben
  nach links · Wellen-Balken statt Phasen-Feld samt neuem Wert
  Wellen-Leben · Einkommen mit Ladebalken · sechs Slots statt fünf ·
  Arbeiter-Anzeige · Tab-Statistik (gegebenenfalls zu den
  Erweiterungen) · HUD-Abbildung neu · Audio in der Alpha nur als
  Code-Anschluss · „Plan gegen Wirklichkeit" mit den gemessenen
  Stunden · ein Boss kostet am Kristall 2 Leben (Isor, 2027-01-02;
  das GDD nennt für jedes Monster eins).
  **Vorarbeit Assets:** die KI-Spielwiese nach ihren geladenen
  Assets fragen (Name, Quelle, Lizenz, Ablageort), Einträge in
  `ASSETS.md`.
  **Eigene Session, nach der Alpha, ab 09.01. (Isor,
  2027-01-01):** Steam-Anmeldung; zuerst
  die aktuellen Steam-Seiten lesen, die Daten trägt Isor selbst ein.

## Meilenstein-Plan (Fertig-Linien und Inhalte)

Begründung: DECISIONS → „2026-10-29 — Meilenstein-Plan: immer eine
Version voraus" und „2026-10-30 — Meilenstein-Etappen". Die offiziellen
Termine besitzt `Uni/Semester_3/STUNDENPLAN.md`. Regel: **Fertig heißt
rund eine Woche vor der Abgabe** (die Fertig-Linien samt
Inhalts-Milestones gehen so ins Pitch-GDD — sie sind die verlangten
Pufferzeiten); intern gilt zusätzlich die private Ambition „immer eine
Version voraus". Der Wochenplan dazu wird sonntags aufgestellt und
lebt oben auf der Status-Tafel.

- [ ] **M1 · Spieleprototyp + Game Pitch** — fertig **Fr 20.11.**
  (Feature-Stopp; gilt nicht für Core-Loop-Essentielles), Abgabe
  Fr 27.11., Präsentation Do 03.12.
  Systeme: P-B3 → P-B7; P-B8 ist gestrichen (2026-11-18,
  Streichrecht). Wochen-Soll: P-B3 + P-B4-Start bis So 02.11. · P-B4
  samt Prüfpunkt + P-B5-Start bis So 08.11. · P-B5 + P-B6, P-B7-Start
  bis So 15.11. · P-B7 bis ~Di 17.11. · 18.11. große Design-Runde
  (gelaufen), danach **Prototyp-Refactor** Klasse für Klasse samt
  16 Kapsel-Monstern bis ~Mo/Di 24./25.11. (DECISIONS →
  „2026-11-18 — Große Design-Runde").
  Restwoche bis 27.11. = Abgabe-Fabrik: Playtests übers echte Netz,
  Erkenntnis-PDF (≥500 Wörter), G2-GDD-Nachzug samt Zeitplan-Kapitel,
  Pitch-Slides (Teil der Abgabe), spielbarer Build, aufgeräumte
  Projektdateien; Probe-Pitch vor dem 03.12.
  **Stand 2026-11-27:** Abgabe eingereicht (Zip, GDD-PDF,
  Pitch-PDF); offen nur noch Probe-Pitch und Vortrag am 03.12.
- [x] **M2 · Projektplanung (benotet)** — **abgegeben am 2026-12-17**
  (Beleg: LOG-Eintrag 2026-12-17). Fertig **Fr 11.12.**, Abgabe
  Fr 18.12. Reine Doku-Etappe (parallel läuft der Alpha-Bau): das GDD
  wird als PDF benotet („sinnvollen Projektplan erstellen");
  Pitch-Feedback vom 03.12. einarbeiten, Zeitplan auf Ist-Stand,
  dazu der feste Abschnitt **„Plan gegen Wirklichkeit"** — Schätzung
  gegen Grindstone-Messung je Baustein samt Kalibrierungs-Satz.
- [ ] **M3 · Alpha** — fertig **Sa 26.12.** (Isors Wahl: zwei Wochen
  Puffer, Rest-Ferien gehören der Optik), Abgabe Fr 08.01.,
  Präsentation Do 14.01.
  **Stand 2026-12-19:** Fertig-Linie auf **Mi 06.01.** verschoben, als
  Richtung; Reihenfolge und Tage stehen in `PLAN.md` → „Alpha
  Pathmakers TD" (DECISIONS → „2026-12-19 — Alpha-Plan als
  Richtung"). Das GDD zieht mit dem Alpha-Update nach.
  **Befunde aus dem Code (2026-12-19):** Leben auf null löst nichts
  aus, `SeatState.Eliminated` hat noch keinen Schreiber ·
  `MatchSnapshot.Capture` nimmt nur aktive Plätze auf, Ausgeschiedene
  fehlten also in der Endszene · kein HUD zeigt die Leben · das
  Sende-Panel schickt nur Typ 0 von 16 · Diamanten kommen noch vom
  Tropf · im Projekt liegt nur Musik, kein Spielsound.
  Systeme: Win-/Lose-Condition simpel (Leben null → raus, letzter
  gewinnt, zurück ins Menü — Statistiken/Spielerprofil bewusst nicht
  im GDD), Einkommens-Schleife rund, Lade-Timeout, Vier-Spieler-
  Härtetest, Refactor-Pass. Erste Spur (Vorjahres-Anforderung):
  Minimal-Audio (Bau-Sound, Klick) + genau ein echtes Asset als
  Pipeline-Test; Minimal-HUD deckt „erste GUI" ab.
  Paket: Build, Ist-Soll-Präsentation, GDD-Update (Änderungen
  markiert).
  **Beim GDD-Update ausprobieren (Isor, 2026-12-17):** Blocksatz statt
  linksbündig. Die Dozentin findet ihn schöner, Stilfrage ohne
  Punktabzug. Isors Einwand aus einem früheren Versuch waren zu große
  Wortabstände. Gegenmittel ist die automatische Silbentrennung. Erst
  ansehen, dann entscheiden.
- [ ] **M4 · Beta** — fertig **Do 22.01.**, Abgabe Fr 29.01.,
  Präsentation Do 04.02. Bauzeit: die Ferien (27.12.–22.01.).
  UI-Design-Runde zuerst, dann Umsetzung + Menü-Branding raus. Assets
  integrieren (fertige freie Packs laut GDD): Welt, die Modelle für
  die 16 Monster-Typen (Quaternius u. a.; die Typen existieren seit
  dem Prototyp-Refactor als Kapseln — DECISIONS → „2026-11-18 —
  16 Monster-Typen noch dieses Semester"), Wächter-Figuren
  (Bug Knight), Gebäude, Gebiets-Kennzeichnung per Zahl. Alle vier Wächter-Rollen gebaut; die Stufen
  je Wächter sind Wert-Ausbauten über das Objekt-Panel (Stufenzahl
  seit dem 2026-11-18 offen, Formel-Skalierung als Kandidat —
  DECISIONS → „2026-11-18 — Turm-Stufen"; der G2-Nachzug passt die
  Drei-Stufen-Zusage des Abgabetexts an). Die vorgemerkte
  Wächter-Runde ist **entschieden am 2026-11-18** in der großen
  Design-Runde: Basisklasse „Sucher" plus Austeil-Verhalten als
  Strategy, umgesetzt wird sie im vorgezogenen Prototyp-Refactor
  (DECISIONS → „2026-11-18 — Wächter-Architektur"; Isors
  Naht-Skizze Sucher/Austeiler vom 2026-11-15 hat sich bestätigt).
  Sound-Grundvertonung aus freien
  Bibliotheken — der Game-Audio-Unterricht (ab 18.01.) liefert den
  Feinschliff. Fremde Tester — **konkretisiert am 2026-12-10:**
  Anfang Januar geht ein Build an alle Tester samt Fragebogen, die
  Fragen aus den P2-Prüf-Merkposten; die Antworten steuern die
  Feel-Justierung (DECISIONS → „2026-12-10 — Ferien-Pensum").
  Paket wie M3.
  **Feature, spätestens hier (Isor, 2027-01-02):** Mit Shift mehrere
  Türme vom gleichen Typ auswählen; das Turm-Panel gilt dann für alle
  ausgewählten, damit man sie zusammen hochstufen kann. Zu klären, wenn
  es gebaut wird: verschiedene Stufen in einer Auswahl, zu wenig Gold
  für alle.
- [ ] **M5 · Goldmaster** — fertig **Do 05.02.**, Abgabe Fr 12.02.,
  Präsentation Do 18.02. Nichts Neues mehr: Balancing-Messrunden
  (zwölf Stufen-Wertesätze, Preise, Startvorräte, Einkommen; dazu die
  P2-Prüf-Merkposten), Polish nach der P3-Merkliste (Einkaufszettel,
  keine Pflicht), Code-Aufräum-Pass (Conventions — wird benotet),
  finale GDD-Fassung — der GDD-Struktur-Umbau vom 2026-12-15 ist am
  2026-12-16 in den G2-Nachzug vorgezogen (DECISIONS → „2026-12-16 —
  GDD-Neugliederung"). Kein Trailer (Isor, 2026-10-30: gehört nicht
  zum Semesterprojekt). Rejoin-Stretch: Entscheidung am 05.02.-Stand,
  keinen Tag früher (DECISIONS → Verbindungsverlust).
- [ ] **M6 · Reflexion + Portfolio** — Reflexion fertig Mo 16.02.
  (Abgabe 19.02., ≥1000 Wörter; erst Isors Bericht, dann Text;
  Rohmaterial: Lern-Log, ABGABE_NOTIZEN). Portfolio fertig So 21.02.
  (Abgabe 26.02. — trägt die Modulnote; letzter Betreuungstermin
  25.02. liegt davor).
