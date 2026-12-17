# ROADMAP.md — Baureihenfolge Harness

Ownership: Nur was am Harness als Nächstes gebaut wird. Was gerade dran
ist, steht in `PLAN.md`; was fertig ist, in `Kern/LOG.md`; warum es so
entschieden wurde, in `Kern/DECISIONS.md`.
Format: `- [ ] **Titel** — ein bis drei Sätze, was zu tun ist und warum.`
Kein Datum, keine Tagesplanung — das ist Sache von `PLAN.md`.

**Erledigtes steht nicht hier, sondern im LOG der Schicht.** Ein
abgehakter Punkt hat seinen Beleg dort; ihn zusätzlich hier stehen zu
lassen heißt, ihn bei jeder Arbeit an dieser Schicht mitzulesen.

<!-- nicht ausliefern -->
*Für dieses Projekt:* Am 2026-08-27 wurde die Regel oben zum ersten Mal
angewandt — rund 220 Zeilen abgehakter Punkte sind rausgeflogen. Vorher
wurde gegengeprüft, ob jeder Haken im LOG belegt ist: Drei waren es
nicht und wurden zum 2026-08-25 nachgetragen (`Kern/LOG.md`, Vermerk
„Nachgetragen am 2026-08-27").
<!-- /nicht ausliefern -->

## Als Nächstes

- [ ] **SessionStart-Hook-Ausfall nachgehen** — Der Hook lief vom
  2026-12-11 bis zum 2026-12-16 neunmal in Folge nicht (zuletzt
  viermal am 2026-12-16),
  obwohl sein Eintrag deckungsgleich mit der Vorlage ist (Prüfung 6:
  jeweils 0 Funde); die Rückfallebene griff jedes Mal
  (`Kern/STOERUNGEN.md`, neun Einträge). Der Ausführung in der Desktop-App
  nachgehen — etwa den Hook testweise eine Marker-Datei schreiben
  lassen, damit „lief nicht" von „Ausgabe kam nicht an"
  unterscheidbar wird. Aufgenommen auf Isors Ja vom 2026-12-13.
  Dazu auf Isors Ja vom 2026-12-16: den Hook-Eintrag und die Vorlage
  (`Kern/Vorlagen/`) testweise von `python` auf `py` umstellen — auf
  diesem Rechner ist `python` nur der Store-Alias (Exit 49), was
  einen stillen Abbruch des Hooks erklären würde.
  Neuer Befund vom 2026-12-16 (neunter Fall): Python 3.14 steht nicht
  im PATH und hatte kein pywin32 (Isor hat es nachinstalliert). Prüfen,
  ob Python mit PATH-Eintrag neu eingerichtet oder der Hook auf `py`
  umgestellt wird, und ob `abgabe_bauen.py` pywin32 vor dem Bau
  abfragt statt mittendrin abzubrechen.
- [ ] **Glossar-Gegenlesen** — 71 Kurzformen gegen ihre
  Besitzerdateien halten, danach
  `python Kern/Werkzeuge/pruefen.py --glossar-ok`. Die
  Hinweis-Listen des Skripts sind seit dem Glossar-Eintrag vom
  2026-12-16 weg (das Glossar ist dadurch jünger als die Besitzer);
  hier der letzte Stand vom 2026-12-16: `Kern/DECISIONS.md` (Paket,
  Kontrollzentrum, Schaufenster-Repo) · `Kern/LERNLOG.md` (Lern-Log) ·
  Isor-Tower-ROADMAP (Fab) · Its D.O.T: DECISIONS (It's D.O.T), GDD
  (Herzobjekt), ROADMAP (Testarea) · Lane-Defender-DECISIONS (Szene,
  Zustandsautomat, Ein-Puffer-Rendering, Gelieferter Baustein,
  Zeichen-Schleife, Balance-Datei) · Model-Viewer-DECISIONS (RAII,
  Uniform, Tiefenpuffer, UV, Grundhelligkeit, Cubemap, Z-Fighting,
  Unlit-Shader) · Pathmakers: DECISIONS (27 Kurzformen von
  Client-Vorhersage bis Schnappschuss), GDD (Pathmakers TD, Send,
  Wächter) · `Kern/STOERUNGEN.md` (Störung) · `Uni/DECISIONS.md`
  (Stack-Entscheidung, Frontloading, Fertig-vor-fällig) ·
  `Kern/WORKFLOW.md` (15 Kurzformen von Session bis Revier).
  Geparkt am 2026-12-16, damit die Auswahl nicht verloren geht —
  sonst müssten alle 104 Kurzformen gegengelesen werden.
- [ ] **Kommentar-Pass als fester Review-Schritt festschreiben** — In
  `Kern/CODE_GUIDELINES.md` (Abschnitt „Kommentare & Datei-Header"
  bzw. Review-Gate) ergänzen: Nach jeder Tipp-Runde und jedem
  Datei-Umzug läuft ungefragt Claudes Kommentar-Pass — Datei-Köpfe,
  Summaries, sichtbare Texte —, bevor weitergebaut wird. Anlass:
  Zweimal am 2026-09-13 mussten die Köpfe neuer Dateien angemahnt
  werden (`Kern/STOERUNGEN.md`, Eintrag samt Wiederholungs-Vermerk).
- [ ] **Die Handgriffe vor Punkt 4 in `CLAUDE.md` nennen** — nämlich:
  den Session-Titel nicht anfassen, und Typ und Modus fragen. Beide
  Regeln stehen in `Kern/WORKFLOW.md` und damit an Punkt 4 der
  Leseordnung; am 2026-08-27 sind beide daran gescheitert, dass vor
  Punkt 4 gehandelt wurde (`Kern/STOERUNGEN.md`, zwei Einträge desselben
  Tages). Die Leseordnung umzustellen wäre der teurere Weg — dann müsste
  `WORKFLOW.md` vor `INDEX.md` und `PLAN.md` gelesen werden.
- [ ] **Regel gegen ungeprüfte Angaben über Fremdsoftware** — In
  `CLAUDE.md` aufnehmen: Vor einer versionsabhängigen Aussage über die
  Engine, ein Paket oder ein Werkzeug erst im Projekt oder in der Doku
  nachsehen;
  wo das nicht geht, die Unsicherheit benennen statt sie zu glätten. Für
  Diagramme gibt es die Regel bereits („erst die Quelle lesen"), für
  Behauptungen im Gespräch nicht — am 2026-08-28 kosteten drei davon eine
  Suche nach einem Schalter, den es gar nicht mehr gibt
  (`Kern/STOERUNGEN.md`).
  **Erweitert am 2026-10-28 (Isors Zuruf):** je Projekt eine kleine
  Versionsliste (Engine, zentrale Pakete) in der Projekt-Schicht, die
  Claude beim Session-Start gegen seinen Wissensstand hält. Anlass:
  zweimal am selben Tag veralteter Netcode-Rat (StartHost-Timing,
  ServerRpc-Attribut statt des universellen [Rpc] seit NGO 2.7),
  obwohl die `manifest.json` die Version trug. Zuschnitt beim nächsten
  Harness-Update entscheiden.
- [ ] **Regler „Wer schreibt" und „Entwurf vor Gerüst" zusammenführen** —
  In `Kern/WORKFLOW.md` klären, was mit „Entwurf vor Gerüst" geschieht,
  wenn der Regler auf *Claude* steht: Die Regel begründet sich damit,
  dass Isor das Anfangen vor einer leeren Datei übt — und das entfällt
  dann. Im selben Zug entscheiden, ob die am 2026-08-28 entstandene
  Aufteilung nach Code-Sorte (Bibliotheks-Anbindung und Wegwerf-Code →
  Claude, Entscheidungstragendes und selbst Entworfenes → Isor) eine
  dritte Reglerstufe wird, statt mündliche Absprache zu bleiben
  (`Kern/STOERUNGEN.md`, 2026-08-28).
- [ ] **Unbeantworteter Themenvorschlag gilt als abgelehnt** — In
  `Kern/WORKFLOW.md` bei „Der geerbte Titel" ergänzen: Bleibt Claudes
  Themenvorschlag ohne Antwort, ist das **keine** Zustimmung. Der geerbte
  Titel bleibt dann bis zum Session-Ende stehen, gepflegt wird nur die
  Klammer. Anlass: dritter Fall desselben Musters am 2026-08-28
  (`Kern/STOERUNGEN.md`) — die Regel benennt den Fall „keine Antwort"
  bisher nicht, und das Umbenennen fasst immer den ganzen Titel an, nie
  die Klammer allein.
- [ ] **Datei-Befunde nur aus der Originalquelle** — In `CLAUDE.md`
  aufnehmen: Bevor Claude einen Befund an einer Datei meldet (kaputte
  Zeichen, fehlende Zeilen), liest er die Stelle in der Datei selbst
  gegen — nie nur in einer Such- oder Diff-Anzeige, die die Darstellung
  verfälschen kann. Anlass: Fehlalarm „`\` statt `//`" am 2026-08-30
  (`Kern/STOERUNGEN.md`); dieselbe Linie wie der Ownership-Vorfall vom
  2026-08-21 („Befund braucht Beleg").
- [ ] **Pflege-Fälligkeiten als Hinweis in `pruefen.py`** — Gegenmittel
  zur Störung vom 2026-09-11 (`Kern/STOERUNGEN.md`): ein Hinweis (`?`,
  kein Fund), wenn der letzte Pflegetag-Eintrag in `Kern/LOG.md` älter
  als sieben Tage ist, und einer, wenn die Harness-Version in `CLAUDE.md`
  nicht die Version im Stand von `⚙️ System · Harness` im
  `ARTIFACT_INDEX.md` ist. Beides steht in Dateien; den veröffentlichten
  Bestand selbst sieht das Skript weiterhin nicht, der bleibt Sache des
  Pflegetags.
- [x] **Lern-Log einführen** — eine laufend geführte Aufzeichnung
  darüber, was Isor selbst geschafft hat, wo Gerüste oder Hilfe nötig
  waren und welche Fehler auftraten; die Zeugnisse
  (`Kern/ASSESSMENT_RULES.md`) sollen daraus lesen statt aus Erinnerung
  (Isor, 2026-08-30). Erst das Führen bauen, die Auswertung bewusst
  später. Offen für den Design-Abschnitt: Ablageort und Eintragsform,
  vor allem aber der Auslöser — Kandidaten sind die Doku-Pflicht und das
  Review-Gate; die größte Gefahr ist eine Pflicht, die einschläft.
  **Erledigt am 2026-09-04:** `Kern/LERNLOG.md` angelegt und rückwirkend
  erstbefüllt; geführt wird laufend, die Doku-Pflicht fragt als Netz nach
  (fünfte Immer-Frage in `WORKFLOW.md`); die Auslieferung lässt die Datei
  weg (Packliste + `ausliefern.py`); die Zeugnis-Belegpflicht liest sie
  als Quelle 7. Begründungen in `Kern/DECISIONS.md`. Die Auswertung
  passiert im Zeugnis — bewusst kein eigener Bau.
- [ ] **Zeugnis in zwei Zuschnitte teilen** — Isors Wunsch vom
  2026-09-04: eine Fassung nur zur Person (wie er programmiert, wo Hilfe
  nötig ist, wo er besser wurde) und eine volle mit Projektstand und
  Notenbild. Entschieden wird nach dem nächsten vollen Zeugnis — dann
  liegt ein Erfahrungswert vor, wie stark sich die beiden Hälften
  wirklich trennen.
- [ ] **Zeile „Setzt voraus:" im DECISIONS-Format** — In
  `Kern/DOC_RULES.md` eine vierte, **optionale** Zeile neben Was, Warum und
  Verworfen vorsehen: die Bedingung, unter der eine Entscheidung gilt und
  die selbst nicht entschieden wurde. Optional, weil die meisten
  Entscheidungen keine haben und eine Pflichtzeile mit „keine" zugemüllt
  würde. Anlass: Eine Entscheidung vom 2026-08-27 schrieb ihre Folge auf und
  ließ die Voraussetzung weg; eine Session plante einen Tag darauf
  (`Kern/STOERUNGEN.md`, 2026-08-28).

- [ ] **Doku-Pflicht „Abgabe-Abschnitt" an die Existenz des
  Abgabedokuments binden** — Die Development-Zeile der Doku-Pflicht und
  der Baustein-Begriff in `Kern/WORKFLOW.md` verlangen den Abgabetext
  auch dann, wenn es das Abgabedokument des Semesters noch gar nicht
  gibt; so entstand am 2026-09-06 ein PLAN-Auftrag ins Leere
  (`Kern/STOERUNGEN.md`). Ergänzung der Art „sobald es das
  Abgabedokument gibt — bis dahin sichern die TDD_NOTES die Fakten".

- [ ] **Session-Typ „Art" ausarbeiten** — `Kern/WORKFLOW.md` führt ihn
  seit dem 2026-07-17 als geplant und nie benutzt („Prompts für
  Bildgenerierung und Concept-Art"). Am 2026-09-06 lief die erste
  Art-Arbeit tatsächlich — als Brainstorm/Design-Abschnitt, weil es den
  Typ nicht gibt —, und `Kern/ART_RULES.md` beantwortet seither das
  *Verfahren*. Offen bleibt der **Typ**: eine Zeile in der
  Doku-Pflicht-Tabelle, und die Entscheidung, ob er überhaupt einer sein
  muss oder ob Brainstorm/Design mit den ART_RULES genügt. Belegt ist
  bisher nur, dass Design-Abschnitt plus ART_RULES getragen haben.

- [ ] **Epic C++ Coding Standard destillieren** — den Standard aus der
  Quelle in `Kern/CODE_GUIDELINES.md` → „C++ · Unreal — Epic C++ Coding
  Standard (vorgegeben)" einmal ganz durchgehen und das Arbeitsdestillat
  dort eintragen, wie es fürs Konsolenprojekt schon steht. Fällig vor
  dem ersten eigenen Unreal-Code (Unterrichtsblock des Moduls 5-101);
  angestoßen von Isor am 2026-09-08 — die Vorgabe ist Epics, nicht
  unsere.

- [x] **Dritte C++-Umgebung in `CODE_GUIDELINES.md` aufnehmen** — die
  Tabelle „C++ — welche Konvention wo gilt" führt nur Konsolenprojekt
  und Unreal; der 3D-Model-Viewer (OpenGL, Aufgabe 2 des Moduls 5-101)
  fehlt, obwohl er die dritte eigenständige C++-Umgebung des Semesters
  ist. Von Isor am 2026-09-08 über die Frage gefunden, ob der Viewer
  nicht ebenfalls ein Konsolenprojekt sei. Was der Aufgabentext hergibt
  (`Uni/Semester_3/VORJAHR_AUFGABEN.md`): „einheitliche
  Coding-Convention" steht als Feedbackelement bei Aufgabe 1 und
  Aufgabe 7, bei Aufgabe 2 dagegen nur „Code kommentiert und lesbar" —
  ausdrücklich verlangt ist die SAE-Konvention dort also nicht.
  Eingetragen wird erst nach der Rückfrage beim Dozenten
  (Unterricht am 2026-09-10), nicht auf diese Auslegung hin.
  **Erledigt am 2026-09-10:** Dozenten-Auskunft im Unterricht — die
  SAE-Konvention gilt auch für den Model-Viewer, wie fürs
  Konsolenprojekt; die Tabelle führt ihn jetzt als drittes Ziel.
  Belege: `Kern/LOG.md` (Eintrag), `Uni/LOG.md` (Auskunft).

- [ ] **Kommentar-Nachpflege ans Review anhängen** — Die Arbeitsteilung
  „Header, Summaries und Kommentare ergänzt Claude automatisch beim
  Review" (`Kern/CODE_GUIDELINES.md`, seit 2026-07-18) hat keinen
  Prüfpunkt: Das Review-Gate greift nur **vor** dem Coden, und am
  2026-09-11 wurde die Regel übergangen, bis Isor sie einforderte
  (`Kern/STOERUNGEN.md`). Als festen Punkt nach Coden/Review verankern,
  damit die Regel im Format liegt statt im Gedächtnis.

- [ ] **Glossar-Wächter: Besitzer pfadgenau prüfen** — Prüfung 5 in
  `Kern/Werkzeuge/pruefen.py` vergleicht die Zeitstempel aller
  namensgleichen Dateien im Bestand, nennt in der Meldung aber den
  Besitzer aus der Glossar-Zeile — wer die `DECISIONS.md` einer
  Schicht anfasst, bekommt so Hinweise, die auf fremde Schichten
  zeigen. Trägt die Besitzer-Spalte einen Pfad, pfadgenau
  vergleichen; der Namens-Fallback bleibt für Einträge ohne Pfad.
  Anlass: `Kern/STOERUNGEN.md`, 2026-09-19.

- [ ] **Glossar gegen die jüngeren Besitzerdateien gegenlesen** — Rund
  24 Kurzformen aus sieben Dateien (CODE_GUIDELINES, `Kern/PFADE.md`,
  Isor-Tower-ROADMAP, Lane-Defender- und Model-Viewer-DECISIONS,
  STOERUNGEN, Uni-DECISIONS) standen am 2026-10-16 als
  Gegenlese-Hinweis an; der neue Glossar-Eintrag „Herzobjekt" aus
  derselben Sicherung hat den Zeitstempel erneuert und die Hinweise
  verdeckt — gegengelesen ist davon nur „Lern-Log". Die Kurzformen
  einmal gegen ihre Besitzerdateien halten, danach
  `pruefen.py --glossar-ok`. *(Erneut verdeckt am 2026-10-30 durch den
  Eintrag „Fertig-Linie"; der Stand vom Session-Start nannte 9
  Hinweise mit 25 Kurzformen — zusätzlich zur Liste oben inzwischen
  auch die Pathmakers-DECISIONS: Client-Vorhersage, Rig,
  Brief/Durchsage, Gym.)* *(Stand 2026-10-31: Beim Sichern wurden die
  fünf angezeigten Gruppen gegengelesen und quittiert — Its_DOT,
  Lane_Defender, Model_Viewer, Pathmakers, Uni. Offen aus der
  10-16-Liste bleiben CODE_GUIDELINES, `Kern/PFADE.md`,
  Isor-Tower-ROADMAP und STOERUNGEN; deren Hinweise sind durch den
  neuen Zeitstempel weiter verdeckt.)* *(Erneut verdeckt am 2026-11-27
  durch die Einträge Paket, Kontrollzentrum und Schaufenster-Repo; der
  Lauf davor nannte 10 Hinweise mit 47 Kurzformen — zusätzlich zu den
  Listen oben: Isor-Tower-ROADMAP (Fab), Its-DOT-DECISIONS, -GDD und
  -ROADMAP, Lane-Defender- und Model-Viewer-DECISIONS,
  Pathmakers-DECISIONS und -GDD, Uni-DECISIONS.)*

- [ ] **Park-Regel um das Wortlaut-Gebot ergänzen** — In
  `Kern/WORKFLOW.md` (Typ Development) heißt es, Architektur-Fragen
  „werden notiert und in den nächsten Design-Abschnitt gegeben" —
  ohne zu sagen, dass der **Wortlaut** der Frage aufgeschrieben
  gehört und wohin. So parkte der M2-Design-Abschnitt eine
  Spawn-Frage nur als Zeiger, und ihr Inhalt war beim M3-Design
  verloren. Die Regel um beides ergänzen: Wortlaut-Pflicht, Ablageort
  die ROADMAP der Schicht (dort findet der Design-Abschnitt sie
  wieder). Anlass: `Kern/STOERUNGEN.md`, 2026-09-27.

- [ ] **Steuer-Modul: Lohnsteuerjahresausgleich mit dem Harness** —
  Isors Zuruf vom 2026-10-01: Der Harness bekommt eine Regelstrecke,
  die den privaten Lohnsteuerjahresausgleich über Elster begleitet —
  erst der Ausgleich für das Steuerjahr 2025 als Testlauf, dann 2026;
  später eine Erweiterung für ein Kleingewerbe, falls ein Spiel
  verkauft wird. Die Datenschutz-Grenze wird vor dem ersten Einsatz
  festgelegt: keine Steuer-ID und keine echten personenbezogenen Daten
  in den Chat, nur Kostenkategorien, Belegstruktur und
  Formular-Verständnis — getippt wird in Elster von Isor. Anlass: Der
  Steuerberater fürs frühere Gewerbe war unverhältnismäßig teuer.

- [ ] **Commit-Lieferform festschreiben** — In `Kern/WORKFLOW.md`
  („Session-Ende") die Lieferform des Commit-Vorschlags vollständig
  benennen: je berührtem Repo eine Datei `COMMIT_<Repo>_V<Nummer>.txt`,
  abgelegt außerhalb der Repos (Session-Ordner), im Chat als Datei
  angehängt. Heute sagt die Regel nur „als Datei zum Kopieren" — ohne
  Ablageort und Benennung; so landeten die Texte am 2026-10-06 in den
  Repo-Wurzeln und hingen am 2026-10-07 ohne Repo-Zuordnung im Chat
  (`Kern/STOERUNGEN.md`, beide Einträge; Isors Ja vom 2026-10-07).
- [ ] **Agenten nur lesend einsetzen** — In `Kern/WORKFLOW.md`
  (Arbeitsteilung) festschreiben: Agenten prüfen, suchen und bereiten
  Befunde vor; alles, was schreibt oder veröffentlicht, macht die
  Hauptsession mit Isors direkter Freigabe. Am 2026-10-07 wurden sieben
  delegierte Schreibschritte von der Rechteprüfung gesperrt, weil die
  Freigabe nur über Claude kam (`Kern/STOERUNGEN.md`; Isors Ja vom
  2026-10-07).
- [ ] **Jüngste Korrektur zuerst** — In `Kern/ARTIFACT_RULES.md` („Wann
  geschaut wird", gründliche Prüfung) ergänzen: Bei Zahlen auf einer
  Seite in der führenden Quelle zuerst nach späteren Korrekturen suchen,
  dann rechnen. Die Durchsicht vom 23./24.08. übersah so die
  Poisson-Korrektur vom 08.08. (`Kern/STOERUNGEN.md`; Isors Ja vom
  2026-10-07).
- [ ] **VS-Reload-Regel festschreiben** — In `Kern/CODE_GUIDELINES.md`
  bei der Arbeitsteilung ergänzen: Ändert Claude eine Datei, die in
  Visual Studio geöffnet ist, wird vor dem nächsten Build der
  Reload-Dialog bestätigt oder der Tab vorher geschlossen — sonst
  schreibt der ältere VS-Puffer die Änderungen beim Build ungesehen
  zurück. Am 2026-10-07 verschwanden so zwei Experiment-Einbauten
  (`Kern/STOERUNGEN.md`; Isors Ja vom 2026-10-07).
- [ ] **Abgeleitetes erst bestätigen, dann aufschreiben** — Regel
  festschreiben (Ort beim Bau wählen, z. B. `Kern/WORKFLOW.md` oder
  Claudes Gedächtnis): Was Claude aus Skizzen, Bildern oder Andeutungen
  über den Spielaufbau ableitet, bestätigt Isor, bevor es in eine Datei
  wandert — Code-Kommentar wie Harness-Dokument. Am 2026-10-10 standen
  so vertauschte Welten in einem Datei-Header und einer ROADMAP
  (`Kern/STOERUNGEN.md`; Isors Ja vom 2026-10-11).
- [ ] **Erst Isors Bericht, dann der Text** — Regel festschreiben (Ort
  beim Bau wählen, z. B. `Kern/WORKFLOW.md` bei der Doku-Pflicht oder
  `CLAUDE.md`): Soll ein Text Isors **Urteil** wiedergeben — Reflexion,
  Teamarbeit, Präsentation, Standortbestimmung —, holt Claude zuerst
  seinen Bericht ein und schreibt erst danach; Repo-Fakten ergänzen
  Zahlen und Belege, sie ersetzen den Bericht nicht. Am 2026-10-15
  entstand so ein vollständiger Abgabetext mit fremden Urteilen, der
  drei Korrekturrunden kostete (`Kern/STOERUNGEN.md`; Isors Ja vom
  2026-10-15).
- [ ] **Bei ausbleibender Antwort auf Typ und Modus einmal nachfassen**
  — `Kern/WORKFLOW.md` regelt in „Typ, Modus und Regler" und „Der
  geerbte Titel", dass gefragt wird, aber nicht, was gilt, wenn keine
  Antwort kommt. Eine fehlende Antwort ist eine offene Frage und kein
  stillschweigendes Weiter: Claude fasst einmal nach, bevor der
  Abschnitt weiterläuft. Anlass ist der Vorfall vom 2026-10-20
  (`Kern/STOERUNGEN.md`) — ein ganzer Abschnitt lief ohne gesetzten Typ
  und behielt dabei die geerbte Klammer `zu`, die Arbeit für
  abgeschlossen erklärte.
- [ ] **Harness-Ausbau Anfang 2027: Stream-Schicht und
  Gewerbe-Planungsphase** — Zum Studio-Start (Gewerbe Anfang 2027,
  Stream-Start um den März; führendes Doku ist `06_Stream\STREAMLOG.md`
  im Datenbaum, `Kern/PFADE.md` → `DATENBAUM`) bekommt der Harness eine
  Stream-Schicht und die nächste Version. In dieselbe Planungsphase
  gehören die Equipment-Merkliste (Standmikro vor Kamera; die
  Zwei-PC-Streaming-Frage mit dem jetzigen Rechner als Kandidat) und
  die Selbstständigkeits-Fragen (Rechtsform, Krankenversicherung,
  Rente) — bewusst nicht früher. Das Steuer-Modul hat seinen eigenen
  Punkt oben. (Isors Reflexion vom 2026-10-27.)
- [ ] **Tafel-Nachzug als feste Zeile der Doku-Pflicht** — In
  `Kern/WORKFLOW.md` (Doku-Pflicht, Immer-Punkte) aufnehmen: Trägt
  eine Artifact-Seite im `ARTIFACT_INDEX.md` eine Nachzieh-Zusage
  („bei jedem Sichern"), wird sie beim Sichern geprüft und
  nachgezogen. Heute steht die Zusage nur im Verzeichnis, das beim
  Sichern nicht gelesen wird — so fiel der Nachzug am 28. und 29.10.
  zweimal aus (`Kern/STOERUNGEN.md`, 2026-10-30; Isors Ja vom
  2026-10-30).
- [ ] **Review-Gate auch vor Claude-geschriebenen Stücken** — Das Gate
  in `Kern/CODE_GUIDELINES.md` greift gelebt nur vor Isors Bausteinen;
  am 2026-10-31 bekamen zwei Claude-geschriebene Skripte Fehlerlogs
  ohne die `#if UNITY_EDITOR`-Kapselung, obwohl die Regel in den
  Guidelines steht — gefunden erst durch Isors Checkup-Auftrag
  (`Kern/STOERUNGEN.md`, 2026-10-31; Isors Ja vom selben Tag).
  Festschreiben, dass das Gate vor jedem Code-Stück gilt, egal wer
  tippt; Zuschnitt beim nächsten Harness-Update.

Was im Betrieb nicht trägt, kommt als Störung in `Kern/STOERUNGEN.md`
und wird von dort aus zu einem Punkt hier — genau dafür fragt die
Doku-Pflicht in `Kern/WORKFLOW.md` nach beidem im selben Zug.

<!-- nicht ausliefern -->
*Für dieses Projekt:* Der Harness ist gebaut. Seit dem 2026-08-27 wird
er benutzt statt gebaut — die Testphase läuft (`PLAN.md`).
<!-- /nicht ausliefern -->

## Harness-Ausbau — die Pakete

Beschlossen am 2026-11-26 (`Kern/DECISIONS.md` → „2026-11-26 —
Harness-Ausbau: Pakete im festen Takt"). Je Paket gilt der Takt
wählen → Design-Runde → Bau → Test → Zwischenversion samt
Auslieferung; **immer nur ein Paket im Bau**, Fertig-Kriterien und
Testfälle werden in der Design-Runde festgelegt. Die Reihenfolge unten
ist die Empfehlung; der Buchstabe D ist beim Planen in E und G
aufgegangen und bleibt unbesetzt.

- [ ] **Paket B · pruefen.py erweitern** — bündelt „Pflege-Fälligkeiten
  als Hinweis in `pruefen.py`" und „Glossar-Wächter: Besitzer pfadgenau
  prüfen" (beide unter „Als Nächstes") und ergänzt: Die Hook-Ausgabe
  nennt die Start-Handgriffe (Typ und Modus fragen, Session-Titel
  stehen lassen), und die Befundlisten-Prüfung meldet liegengebliebene
  COMMIT-Dateien in Repo-Wurzeln mit.
- [ ] **Paket A · Regel-Nachzüge** — die bereits entschiedenen Punkte
  dieser Datei (erkennbar am vermerkten Ja samt Datum) in Viererpaketen
  ausformulieren und in ihre Regeldateien schreiben; im selben Durchgang
  die Stand-Zeilen der Störungs-Chronik nachführen, wo ein Gegenmittel
  längst verankert ist. Je Runde entscheidet Isor den Wortlaut.
- [ ] **Paket E · Pflegetag mit Termin-Automatik** — `/harness:sonntag`
  bekommt einen automatischen Anstoß über eine geplante Desktop-Aufgabe
  der Claude-App, nur lesend: Sie bereitet die Vorschlagsliste vor,
  entschieden wird von Isor. Der Rhythmus bleibt einstellbar, der
  Fälligkeits-Hinweis aus Paket B bleibt das Netz darunter.
- [ ] **Paket F · README-Werkzeug** — erzeugt Gerüst samt Ordnerbaum aus
  dem echten Abgabe- oder Repo-Ordner, in zwei Fassungen aus einer
  Quelle (deutsch und englisch); der README-Stil (knappe Stichpunkte,
  Kriterien-Kürzel) wird dabei als Regel festgeschrieben statt nur
  erinnert. Besitzfrage der Stil-Regel in der Design-Runde klären.
- [ ] **Paket C1 · Glossar-Quittung statt Zeitstempel** — die
  Glossar-Prüfung merkt sich je Besitzerdatei, bis zu welchem Stand
  gegengelesen wurde, statt am Datei-Datum des Glossars zu hängen; damit
  kann ein neuer Glossar-Eintrag offene Hinweise nicht mehr verdecken
  (mehrfach belegt, siehe „Glossar gegen die jüngeren Besitzerdateien
  gegenlesen").
- [ ] **Paket C2 · Befehle aufs Skill-Format** — die Auslöser von
  `Kern/Befehle/` auf das aktuelle Skill-Format umstellen (nur manuell
  auslösbar), vorher die Schema-Doku frisch gegenprüfen; der
  Befehls-Abgleich in `pruefen.py`, `/harness:einrichten` und die
  Auslieferung ziehen im selben Zug mit.
- [ ] **Paket C3 · Versionsliste je Projekt** — den Zuschnitt des
  bestehenden Punkts „Regel gegen ungeprüfte Angaben über Fremdsoftware"
  entscheiden und umsetzen: je Projekt-Schicht eine kleine Liste
  (Engine, zentrale Pakete), die beim Session-Start gegen Claudes
  Wissensstand gehalten wird.
- [ ] **Paket C4 · Gedächtnis-Abgleich** — Claudes projektübergreifendes
  Gedächtnis einmal gegen die Regeldateien halten: Regeln besitzen die
  Dateien, das Gedächtnis zeigt nur dorthin. Gegen die belegte Drift von
  Regeln, die nur im Gedächtnis lebten.
- [ ] **Paket H · Kontrollzentrum** — die erzeugte Harness-Karte als
  lokale Seite im Browser (`Kern/DECISIONS.md` → „2026-11-26 —
  Kontrollzentrum als erzeugte Seite statt Desktop-App"); die
  Design-Runde beginnt mit frischer Bibliotheks-Recherche und einer
  festgeschriebenen Stil-Vorgabe, die optionalen Ausbaustufen
  (Live-Server, Claude-Fenster) stehen im Eintrag.
- [ ] **Paket I · Code-Karte je Projekt** — klickbarer Graph aus
  Systemen, Klassen und Verweisen, aufbauend auf den Systeme-Skripten
  der Projekte; der Verweis-Scan gilt als Hinweis, nicht als Beweis, und
  die Bedeutungs-Ebene bleibt beim handgebauten Code-Lageplan.
- [ ] **Paket J · Portfolio-Schiene** — fällig, wenn die Portfolio-Phase
  beginnt: die Sichtbarkeits-Ordnung umsetzen (`Kern/DECISIONS.md` →
  „2026-11-26 — Sichtbarkeits-Ordnung der Repos" — Original-Harness
  privat, öffentliches Schaufenster-Repo aus der Auslieferung samt
  Beispiel-Projektschicht und Veröffentlichungs-Check, zweisprachige
  READMEs samt Sprachtabellen-Ergänzung, Packlisten-Satz nachziehen),
  dazu „Artifact-Seite für die Weitergabe" (unten) und ein
  Basiswissen-Durchgang für Isor über Hook, Prüfskript und
  Befehls-Kette. Die Portfolio-Webseite selbst ist ein eigenes Projekt
  außerhalb des Harness.
- [ ] **Paket G · Update-Werkzeug für Auslieferungen** — bringt ein
  eingerichtetes Projekt auf einen neuen Kern-Stand: Der Trockenlauf
  zeigt den Unterschied je Datei nach den Packlisten-Kategorien,
  Chroniken und eigene Inhalte werden nie angefasst. Design-Runde
  jederzeit; gebaut erst, sobald es den zweiten Einsatzort gibt (etwa
  die Stream-Schicht).

## Später, nur bei Bedarf

- [ ] **ClaudeSetup** — ein Editor-Skript, das Szenen baut und
  verdrahtet. Zurückgestellt, solange Isor in der Lernphase selbst
  tippt. **Wieder aufgenommen auf Isors Zuruf**, nicht wenn Claude ihn
  für so weit hält: „sicher programmieren" ist keine Bedingung, die von
  außen feststellbar wäre — dieselbe Konstruktion wie bei der Testphase
  und aus demselben Grund *(geschärft 2026-08-26; die alte Fassung sagte
  „wieder prüfen, wenn er sicher programmiert")*. Der wiederkehrende
  Anlass, die Frage überhaupt zu stellen, ist `/harness:zeugnis`
  (`Kern/ASSESSMENT_RULES.md`).
- [ ] **Review-Seite zu „Claude baut, Isor reviewt"** — woran Isor
  prüft, was Claude an Engine-Code gebaut hat. **Der Modus selbst ist
  gebaut und in Betrieb:** Der Regler „Wer schreibt" steht in
  `Kern/WORKFLOW.md` (E21), und bei Harness-Arbeit tippt ohnehin Claude.
  Offen ist die zweite Hälfte. Für Harness-Werkzeuge ist das Gegenlesen
  gelebte Praxis, für Engine-/C++-Code gibt es kein Verfahren — und dort zählt
  es am meisten, weil Isors Maßstab das Prüfungsgespräch ist
  (`Projekte/Isor_Tower/ALTSTAND.md`). Anzuschließen an das Review-Gate
  in `Kern/CODE_GUIDELINES.md`, das heute ausdrücklich **vor** dem Coden
  greift und keine Zeile danach prüft.
- [ ] **Harness-Dokumente auf Englisch** — **erst prüfen, wenn der
  Harness tatsächlich an jemanden weitergegeben werden soll** (E83).
  Solange das nicht ansteht, gilt die Sprachtabelle in `DOC_RULES.md`:
  Harness-Dokumente sind deutsch.
- [ ] **Artifact-Seite für die Weitergabe** (Isor, 2026-08-23) — eine
  zweite Harness-Seite, die **nur** das Verfahren erklärt: Schichten,
  Ownership, Session-Ablauf, Befehle. Ohne Isors Projektstand, ohne
  Befundzahlen, ohne Beispiele aus Isor's Tower. Grund: Die bestehende
  Seite `⚙️ System · Harness` beschreibt den Harness **in Benutzung** und
  ist als Erklärung für Fremde ungeeignet. Hängt an derselben Bedingung
  wie der Punkt darüber — gebaut wird sie, wenn eine Weitergabe ansteht,
  nicht vorher.
- [ ] **Sechster Punkt fürs Review-Gate: Widerspruch zu den DECISIONS** —
  Das Gate in `Kern/CODE_GUIDELINES.md` prüft Fattening, Enum-Sicherheit,
  Werkzeugwahl, Naming und Artifact-Bezug. Keiner dieser Punkte fragt, ob
  der Plan einer bereits getroffenen Entscheidung widerspricht — und genau
  daran ist am 2026-09-01 ein Gerüst durchgerutscht, das ein Panel sein
  eigenes GameObject abschalten ließ, obwohl `DECISIONS/UI.md` diesen Weg
  am 2026-08-16 mit einem gemessenen Fehlerbild verworfen hatte
  (`Kern/STOERUNGEN.md`). Gefunden hat es Isor, nicht die Prüfliste. Der
  Punkt trifft die Lücke, weil die DECISIONS die einzige Stelle sind, an
  der **verworfene** Wege festgehalten werden.
- [ ] **ARTIFACT_RULES: Lesepflicht vor dem Bau** (Isors Ja vom
  2026-11-04) — in `ARTIFACT_RULES.md` → „Wann geschaut wird" der Satz:
  Vor dem Bau oder Nachzug einer Seite wird diese Datei zuerst gelesen.
  Gegenmittel zur Störung „Artifact-Seite ohne die Hausregeln gebaut"
  (`Kern/STOERUNGEN.md`, 2026-11-04): Die Regeldatei existierte, aber
  kein Ablauf erzwang ihr Lesen — dieselbe Heilung wie beim
  TODO-Vorfall, nur dass der Anker hier in die Regeldatei selbst gehört.
- [ ] **Viererpakete: Design-Ausnahme als Halbsatz** (Isors Ja vom
  2026-11-04) — an die Viererpakete-Regel in `Kern/WORKFLOW.md` der
  Halbsatz, dass Design-Gespräche frei im Chat laufen (Klickfelder und
  Pakete sind fürs Sichten und Sortieren, nicht fürs Ausdesignen).
  Gegenmittel zur Störung „Klickfeld-Dialoge mitten im Design-Gespräch"
  (`Kern/STOERUNGEN.md`, 2026-11-04).
- [ ] **Development: Design-Runde vor jeder neuen Klasse** (Isors Ja vom
  2026-11-07) — in `Kern/WORKFLOW.md` → „Development" der Satz: Bevor
  eine neue Klasse ein Gerüst oder TODOs bekommt, wird ihr Design
  (Zweck, Datenmodell, verworfene Varianten samt Folgen) im Chat
  entschieden — auch bei Claudes Algorithmus-Anteilen, denn Isor tippt
  und muss das Design kennen. Gegenmittel zur Störung „Gerüst vor
  Design" (`Kern/STOERUNGEN.md`, 2026-11-07): Die Regel „nur Umsetzung
  des Vorentschiedenen" existierte, griff aber für das Innere neuer
  Klassen nicht.

- [ ] **Word-Automation absichern** — Jedes pywin32-Skript, das Word
  öffnet, schließt Dokument und Word in `try/finally`; Läufe mit
  `timeout`, und bei Hängern erst die eigenen `/Automation`-Prozesse
  beenden, dann eine Kopie unter neuem Namen bearbeiten statt
  denselben Pfad erneut zu öffnen. Festhalten in der Knowledge-Seite
  oder bei `abgabe_bauen.py`. Belegt am 2026-12-17
  (`Kern/STOERUNGEN.md`).