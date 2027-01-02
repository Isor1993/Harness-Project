# STOERUNGEN.md — Was im Betrieb nicht funktioniert hat

Ownership: Nur Vorfälle, in denen der Harness nicht so gearbeitet hat wie
vorgesehen — was passiert ist und welche Regel nicht gegriffen hat.
Das LOG besitzt „was ist passiert", diese Datei „was ist schiefgegangen".
Keine Aufgaben (das ist die ROADMAP), keine Begründungen (DECISIONS).
Format: `### JJJJ-MM-TT — Kurztitel` mit den Zeilen **Was**, **Ursache**,
**Regel** und **Stand**. Der Stand ist entweder `offen` oder
`behoben <Datum>` samt der Stelle, an der die Behebung steht. So ist die
Liste der offenen Vorfälle ein Suchlauf nach `Stand: offen` statt eine
Zählarbeit, bei der jeder Durchgang auf eine andere Zahl kommt.

**Wiederholungsfall** *(seit 2026-12-21)*: Ist derselbe Fehler schon
einmal eingetragen, bekommt der neue Eintrag zusätzlich die Zeile
**Wiederholung** mit dem Datum des früheren Vorfalls, und der Titel
endet auf „, Wiederholungsfall". So ist die Liste der Regeln, die nicht
halten, ein Suchlauf nach `**Wiederholung:**`. Gesucht wird vor dem
Eintragen — wann und was daraus folgt, besitzt `WORKFLOW.md`
(Doku-Pflicht, Störungs-Frage). Einträge vor diesem Datum tragen den
Vermerk nur im Titel oder im Text; sie werden nicht nachgerüstet.

Warum die Datei existiert: Eine Überholung des Harness ist nur so gut
wie die Belege, die ihr vorliegen — ohne sie wird sie Ratearbeit.
Behobene Vorfälle bleiben stehen; sie sind der Beleg, dass die Änderung
nötig war. Diese Datei ist eine Chronik und braucht daher kein Archiv.

<!-- nicht ausliefern -->
*Für dieses Projekt:* Gemessen an der Überholung vom 2026-08-21/22 —
sie war nur möglich, weil elf konkrete Befunde vorlagen.
<!-- /nicht ausliefern -->

Wer einträgt: Claude, sobald Isor einen Aussetzer meldet — zusätzlich
fragt die Doku-Pflicht danach, damit es nicht ausfällt. Wann das ist,
besitzt `WORKFLOW.md`: bei jedem Typ, also auch beim Wechsel und beim
Sichern mitten in der Session, nicht erst am Ende.

---

### 2026-08-21 — Ownership-Befund ohne Gegenprüfung
**Was:** Claude meldete, `ROADMAP.md` verletze ihre eigene
Ownership-Regel, weil sie einen „Erledigt"-Block enthält.
**Ursache:** Tatsächlich war es ein Widerspruch **zwischen** ROADMAP und
FEATURE_LOG — beide Dateien schickten das Thema zur jeweils anderen.
Claude hatte nur eine der beiden Ownership-Zeilen gelesen, bevor er
urteilte.
**Regel:** Fehlte. Neu in DOC_RULES: Vor einem Ownership-Befund die
`Ownership:`-Zeile **aller beteiligten Dateien** lesen.
**Stand:** behoben 2026-08-22 mit DOC_RULES Abschnitt 1.

### 2026-08-21 — Angekündigte Fragen nicht gestellt
**Was:** Claude kündigte einen Fragenblock an und beendete den Zug, ohne
ihn zu stellen. Isor musste nachfragen.
**Ursache:** Reiner Ausführungsfehler, keine fehlende Regel.
**Regel:** —
**Stand:** behoben 2026-12-17 — beobachtet, kein Wiederholungsfall seit
dem 2026-08-21 (Isor).

### 2026-08-22 — Kopfvorlage im Trennskript nicht je Datei angepasst
**Was:** Die sieben neuen Projekt-Entscheidungsdateien trugen alle den Titel
`# DECISIONS.md`, obwohl sie `Audio.md`, `Gras.md` und so weiter heißen.
**Ursache:** Die Kopfvorlage im Skript war fest verdrahtet; nur der
Beschreibungstext wurde je Datei eingesetzt, die Titelzeile nicht.
**Regel:** Fehlte. Aufgefallen erst bei der Gesamtprüfung auf tote Verweise —
also durch eine Prüfung, die nicht nach diesem Fehler suchte.
**Stand:** behoben 2026-08-22, im selben Durchgang.

### 2026-08-22 — Sicherung schloss zunächst `.git` aus
**Was:** Das Backup-Skript hätte die Repos ohne Versionsgeschichte gesichert
— 1.222 statt 2.127 Dateien. Eine Kopie der Arbeitsdateien ohne Historie ist
kein Repo.
**Ursache:** `.git` stand in derselben Ausschlussliste wie `Library`, `Temp`
und `obj`, die Unity beim nächsten Öffnen neu baut. Der Unterschied wurde
nicht bedacht.
**Regel:** Neu, jetzt im Skript vermerkt und als Wissensseite
`Knowledge/Werkzeuge/was-eine-sicherung-wertlos-macht.md`: Wer etwas
ausschließt, prüft, ob das Ziel danach seinen Zweck noch erfüllt.
**Stand:** behoben 2026-08-22, vor dem ersten echten Lauf.

### 2026-08-22 — Haken gesetzt, Arbeit nicht getan
**Was:** In `_HARNESS_UMSETZUNG.md` war unter Phase 4 abgehakt: „Eintrag
für `⚙️ System · Harness` vorbereiten (E35, I12)". In `ARTIFACT_INDEX.md`
kommt das Wort „Harness" nicht ein einziges Mal vor. Der Haken war falsch.
**Ursache:** Die Bauliste prüft sich selbst nicht. Ein Haken belegt, dass
jemand ihn gesetzt hat — nicht, dass die Datei sich geändert hat. Bei 60
Handgriffen an einem Tag fällt eine Auslassung niemandem auf.
**Regel:** Fehlte. Kandidat für den Schlussdurchgang: Wer eine Bauliste
abhakt, nennt beim Abhaken die geänderte Datei — dann ist der Haken
nachprüfbar statt nur behauptet.
**Stand:** behoben 2026-08-22 — der Eintrag steht in `Kern/ARTIFACT_INDEX.md`,
Abschnitt „⚙️ System — Schicht: Kern (der Harness selbst)". Die Seite
selbst wird nach der Abnahme gebaut.

### 2026-08-22 — Berechtigungsliste wächst aus sich selbst nach
**Was:** Unmittelbar nach dem Eindampfen von 314 auf 51 Einträge standen
zwei neue drin — der volle Wortlaut zweier `mv`- und `mkdir`-Aufrufe mit
Archivpfad, die nie wieder vorkommen.
**Ursache:** „Dauerhaft erlauben" hängt den kompletten Befehlstext an die
Liste, nicht ein Muster. So sind die 314 entstanden.
**Regel:** Fehlte. Bei einmaligen Befehlen „nur diesmal" wählen; dauerhaft
nur, wenn der Befehl als Muster taugt. Sonst wächst die Liste in Wochen
wieder auf ihren alten Stand.
**Stand:** offen — aufgegangen im ROADMAP-Punkt „Regeln für Modellwahl
und Agenten" (`Kern/ROADMAP.md`, Isor am 2026-12-17).

### 2026-08-22 — Typ des Abschnitts nie erfragt
**Was:** Beim ersten Lauf von `/harness:sichern` war der Typ des
laufenden Abschnitts unbekannt. Die ganze Session über war nie gesagt
worden, ob gerade Design oder Development läuft — und der Typ entscheidet,
welche Dateien geschrieben werden.
**Ursache:** WORKFLOW verlangt am Session-Anfang nur die **Modus**-Frage.
Der Typ wird ausschließlich beim `/harness:wechsel` abgefragt. Wer eine
Session ohne Wechsel durchzieht, wird nie danach gefragt.
**Regel:** Fehlte. Neu in `WORKFLOW.md`, Abschnitt „Typ, Modus und
Regler": Die Startfrage lautet „Typ und Modus", nicht nur „Modus" —
beide hängen am Abschnitt und werden ohnehin gemeinsam gebraucht.
**Stand:** behoben 2026-08-22, in derselben Session, in der es auffiel.

### 2026-08-22 — Regel überlebte nur zufällig in einer Erledigt-Liste
**Was:** Die Regel „beim draw.io-Export *Include a copy of my diagram*
angehakt lassen" stand als Zusatz an einem **abgehakten** Punkt in
`C:\IsorBackup\README.md`. Beim Kürzen des README auf einen Wegweiser
wäre sie ersatzlos verschwunden. Genau diese Option hatte am 2026-08-06
fünf Diagramme gerettet.
**Ursache:** Beim Abhaken schreibt man gern dazu, was man gelernt hat —
„erledigt, ab jetzt immer X". Das „ab jetzt" ist eine Regel und stand
damit im denkbar falschesten Dokument: einer Liste, die nach dem Abhaken
niemand mehr liest.
**Regel:** Fehlte. Neu als Wissensseite
`Knowledge/Dokumentation/regeln-versauern-in-erledigt-listen.md`: Steht
in der Erledigt-Notiz ein „ab jetzt", „immer" oder „nie wieder", ist es
eine Regel und gehört in die Regeldatei ihres Themas.
**Stand:** behoben 2026-08-22, die Regel steht in `Kern/DIAGRAM_RULES.md`.
Ob daraus zusätzlich eine Harness-Regel wird, entscheidet die Abnahme.

### 2026-08-22 — Befund geurteilt, bevor die beteiligte Datei gelesen war
**Was:** Die Abnahme hielt in Befund A21 fest, der Haken „vier fehlende
Aufgabentexte nachtragen" sei falsch **und** die Arbeit damit verloren.
Der Haken ist tatsächlich falsch — die Tragweite nicht: `Uni/ROADMAP.md`
führt den Punkt ausführlich und begründet als offen. Aufgefallen erst im
sechsten Durchgang, als die Uni-Schicht gelesen wurde; im selben Zug
korrigiert.
**Ursache:** Geurteilt wurde allein aus der Bauliste heraus, ohne die
ROADMAP der betroffenen Schicht zu prüfen. `DOC_RULES.md` Abschnitt 1
verlangt genau das — aber dem Wortlaut nach nur „vor einem
**Ownership**-Befund". Ein Befund über eine nicht getane Arbeit fällt
nicht darunter, obwohl derselbe Fehler droht.
**Regel:** Vorhanden, aber zu eng gefasst. Vorschlag: die Regel „vor
einem Befund die beteiligten Dateien **aller** Schichten lesen" von
Ownership-Befunden auf alle Befunde ausweiten.
**Stand:** behoben 2026-08-22 — `DOC_RULES.md` Abschnitt 1 sagt jetzt
„vor einem Befund", nicht mehr nur „vor einem Ownership-Befund".

### 2026-08-22 — Auswahl vorgelegt, wo ein Vorschlag hingehört
**Was:** Beim letzten offenen Befund der Abnahme (A29, Abgrenzung der
sieben Entscheidungsdateien) legte Claude drei Grenzfälle als Frage vor,
statt sie zu entscheiden. Isor musste mit „Was soll ich jetzt machen?"
nachfragen.
**Ursache:** Die Regel steht in `CLAUDE.md` und im Notkern —
„Rückfrage an der Weggabelung, Empfehlung im Detail". Wohin eine
Entscheidung abgelegt wird, ist ein Detail: Es führt nicht zu
unterschiedlicher Arbeit, nur zu einem anderen Dateinamen. Claude hat die
Grenze zwischen beiden falsch gezogen, weil es um Projektwissen ging —
aber ein begründeter Vorschlag wäre auch dort möglich gewesen, und er kam
danach in einem Satz.
**Regel:** Vorhanden und ausreichend. Der Fehler lag in der Anwendung,
nicht in der Formulierung. Merkmal für den Wiederholungsfall: Wenn beide
Antworten dieselbe Arbeit nach sich ziehen, ist es ein Detail.
**Stand:** behoben — die Regel steht in `CLAUDE.md` → „Rückfrage an der
Weggabelung, Empfehlung im Detail" (geschlossen am 2026-12-17, Isor).

### 2026-08-23 — Überholten Planabschnitt als gültig vorgelesen
**Was:** Beim Session-Start gab Claude den Stand aus `PLAN.md` wieder und
nannte darin die Testphase („danach `C:\IsorBackup` aufräumen") als
Nächstes. Isor musste widersprechen: Er hatte längst entschieden, dass
zuerst der Harness fertig wird und die Testphase erst auf seinen Zuruf
beginnt.
**Ursache:** Der Abschnitt stand unverändert in `PLAN.md`, weil
`/harness:ende` nur den Übergabe-Abschnitt überschreibt. Die drei
Handgriffe unter „Plan nachziehen" prüfen die **stehen gebliebenen**
Punkte nicht — ein alter Abschnitt sieht danach genauso verbindlich aus
wie ein frisch geschriebener. Claude hat ihn nicht gegen den Stand
gehalten, sondern vorgelesen.
**Regel:** Lücke. Vorschlag: ein vierter Handgriff in `WORKFLOW.md` →
„Ablauf von `/harness:ende`", der die stehenden Punkte einmal bestätigt
oder meldet. Ausführlich als Befund **P2** in
`_HARNESS_PRUEFUNG_1_0_0.md`.
**Stand:** behoben 2026-08-23 — die stehen gebliebenen PLAN-Punkte
werden bei `/harness:ende` gegen den Stand gehalten (`Kern/WORKFLOW.md`
→ Ablauf von `/harness:ende`, „Plan nachziehen").

### 2026-08-23 — Befundliste lag außerhalb des Repos
**Was:** Eine Parallel-Session prüfte die acht Altbestand-Artifacts gegen
Code und veröffentlichte Seiten und schrieb 540 Zeilen Befunde in ihren
**Scratchpad** — sessiongebunden, nicht versioniert, in keinem Register.
Die Arbeit hing an einem Temp-Ordner.
**Ursache:** Regel-Lücke. `WORKFLOW.md` sagte zur Befundliste nur „nach
dem Anlass benannt" und nannte keinen Ablageort. Die Session hielt ihre
Liste folgerichtig für eine private Arbeitsunterlage. Dieselbe Lücke
wurde am selben Tag unabhängig in der Harness-Prüfung gefunden (Befunde
P5 und P7) — zwei Sessions, die voneinander nichts wussten, stolperten
über denselben Stein.
**Regel:** Fehlte, steht jetzt: Befundlisten heißen `_HARNESS_<Anlass>.md`
und liegen im Repo; geschrieben wird laufend, nichts bleibt nur im
Kontext (`WORKFLOW.md` → „Prüfung").
**Stand:** behoben 2026-08-23 — Regel ergänzt, die Datei unverändert nach
`Claude\_HARNESS_ARTIFACTS_1_0_0.md` übernommen und im INDEX geführt.

### 2026-08-23 — Der Pflegetag fand drei von rund dreißig
**Was:** Der erste Pflegetag meldete **drei** Artifact-Funde. Eine
Parallel-Session fand am selben Tag auf denselben acht Seiten rund
**dreißig**, darunter ein Skript, das es nie gab (`PauseMenuController`),
sämtliche Dateipfade einer Seite und ein Widerspruch zweier Seiten über
die Zellgröße um den Faktor vier.
**Ursache:** Der Sonntagsabgleich prüft den `ARTIFACT_INDEX` gegen die
Änderungen der Woche und gegen die Veröffentlichungsliste — also
**Metadaten**. Ob die Aussagen einer Seite noch stimmen, sieht er nicht;
dazu müsste die Seite abgerufen und gegen den Code gehalten werden. Der
Harness verlässt sich aber auf ihn: `ARTIFACT_RULES.md` erlaubt den
Stand-Stempel auf Seiten ausdrücklich deshalb, weil „der
Sonntagsabgleich ihn kontrolliert".
**Regel:** Vorhanden, aber zu schwach für das, was auf ihr aufbaut.
Vorschlag: Der Pflegetag nimmt sich **eine** Seite je Woche inhaltlich
vor, statt alle oberflächlich. Aufgabe steht in `Kern/ROADMAP.md`.
**Stand:** behoben 2026-08-25 — der Pflegetag prüft zusätzlich genau
eine Seite je Woche gründlich, dran ist die mit dem ältesten Stand
(`ARTIFACT_RULES.md` → „Wann geschaut wird"; `WORKFLOW.md` → Pflegetag).

### 2026-08-23 — Aus dem Session-Titel auf den Typ geschlossen
**Was:** Claude meldete als Störung, eine Parallel-Session sei unter dem
falschen Typ gelaufen. Einziger Beleg war ihr Titel „Design", während
inhaltlich eine Prüfung stattfand. Isor widersprach: Die Titel vergibt
**er**, sie sind frei gewählt und tragen keine Typ-Information. Der
Eintrag war nicht gedeckt und wurde durch diesen ersetzt.
**Ursache:** Aus einem Etikett geurteilt, statt die Quelle zu lesen. Vom
Transkript lagen nur die letzten Nachrichten vor, der Session-Anfang mit
der Typ-Frage war nicht darunter — beurteilt wurde trotzdem.
`DOC_RULES.md` Abschnitt 1 verlangt seit dem 2026-08-22 ausdrücklich das
Gegenteil, und zwar für **jede** Art von Befund.
**Regel:** Vorhanden und ausreichend, der Fehler lag in der Anwendung.
Zweiter Fall derselben Sorte an einem Tag — der erste war der
vorgelesene Planabschnitt oben.
**Stand:** behoben 2026-08-23 — der Typ steht seither als Klammer im
Session-Titel (`Kern/WORKFLOW.md` → „Der Typ steht im Session-Titel").

### 2026-08-23 — Befehlsdateien mit einem BOM zerschossen
**Was:** Claude schrieb die zehn Befehlsdateien beim Pfad-Umbau mit
`Set-Content -Encoding UTF8` zurück. PowerShell 5.1 setzt dabei eine
Byte-Order-Mark an den Dateianfang. Das BOM stand damit **vor** dem
`---` des Frontmatter; die Beschreibungen der Befehle fielen aus und
standen im Menü nur noch als `---`. Aufgefallen, weil die Skill-Liste im
selben Zug ihre Beschreibungen verlor.
**Ursache:** Werkzeugwahl. `Set-Content -Encoding UTF8` heißt in
PowerShell 5.1 „UTF-8 **mit** BOM"; die Variante ohne BOM gibt es dort
nur über `[System.IO.File]::WriteAllText` mit einer eigenen
`UTF8Encoding($false)`. Dazu kam `-NoNewline`, das die abschließende
Leerzeile fraß.
**Regel:** Fehlte. `CODE_GUIDELINES.md` regelt Code, nicht das Schreiben
von Dateien mit Frontmatter. Kurzfassung bis dahin: Für jede Datei, die
maschinell gelesen wird, nie `Set-Content -Encoding UTF8` — und nach
einem Schreibvorgang die ersten Bytes prüfen, nicht nur den Text.
**Stand:** behoben 2026-08-23, gleiche Session. Alle zehn Dateien auf
UTF-8 ohne BOM zurückgeschrieben, erste Bytes einzeln nachgezählt
(`239,187,191` vorher, `45,45,45` nachher), Beschreibungen wieder da.

### 2026-08-23 — Typ und Modus nicht gefragt, sondern übernommen
**Was:** Beim Start des Development-Abschnitts fragte Claude weder nach
Typ noch nach Modus. Den **Typ** übernahm er aus dem Vorschlag in
`PLAN.md` und stellte ihn als feststehend hin, den **Modus** ließ er ganz
aus und leitete ihn aus einer Erinnerung ab. Gefragt wurden nur der
Gegenstand und der Regler Visualisierung. Isor hat es bemerkt und
nachgetragen verlangt.
**Ursache:** Die Übergabe in `PLAN.md` nannte den Typ bereits („Typ
Development — Gegenstand: …"). Ein **Vorschlag** der vorigen Session
wurde damit wie eine getroffene Entscheidung behandelt. `WORKFLOW.md`
verlangt die Frage aber am Anfang jeder Session und bei jedem Typ, gerade
weil beide am Abschnitt hängen und nicht an der Übergabe. Beim Regler
fiel es nicht auf, weil dort tatsächlich gefragt wurde — die Teilfrage
verdeckte die fehlende Hauptfrage.
**Regel:** Vorhanden und ausreichend (`WORKFLOW.md` → „Typ, Modus und
Regler"), der Fehler lag in der Anwendung. **Zweiter Vorfall dieser
Sorte:** Der erste ist der Eintrag vom 2026-08-22 „Typ des Abschnitts nie
erfragt", aus dem die Regel überhaupt entstanden ist. Damals fehlte sie,
diesmal wurde sie übergangen.
**Stand:** offen — das Gegenmittel wird in drei ROADMAP-Punkten gebaut:
„Die Handgriffe vor Punkt 4 in `CLAUDE.md` nennen", „Bei ausbleibender
Antwort auf Typ und Modus einmal nachfassen" und Paket B
(`Kern/ROADMAP.md`; zugeordnet am 2026-12-17, Isor).

### 2026-08-23 — Das Prüfwerkzeug scheiterte an seinem eigenen Fund
**Was:** `pruefen.py` brach mit einem `UnicodeEncodeError` ab, sobald
Prüfung 5 einen Fund meldete, der ein `→` enthielt. Der Abbruch kam
**nach** den ersten beiden Meldungen: Sie waren gedruckt, der dritte
Fund und das Gesamtergebnis gingen verloren.
**Ursache:** Die Windows-Konsole steht auf cp1252. Python schreibt
`sys.stdout` in dieser Codepage, und der Pfeil hat dort kein Zeichen.
Der Fehler steckte seit dem Bau des Skripts am 2026-08-23 darin und
wurde nie ausgelöst, weil bis dahin kein Fund einen Pfeil enthielt — die
Meldung mit dem Pfeil entsteht nur, wenn das Glossar gegengelesen werden
muss.
**Regel:** Fehlte. Ein Prüfwerkzeug darf an der Ausgabe seines eigenen
Ergebnisses nicht scheitern — gerade dann nicht, wenn es etwas gefunden
hat. Der Fehlerfall ist der Normalfall, für den es gebaut ist.
**Stand:** behoben 2026-08-23 in `Kern/Werkzeuge/pruefen.py`, direkt
nach den Imports: `sys.stdout.reconfigure(encoding="utf-8",
errors="replace")`. Nebenwirkung zum Guten — die Umlaute in der Ausgabe
stimmen seither ebenfalls.

### 2026-08-25 — Session-Thema beim Klammer-Setzen überschrieben
**Was:** Beim Setzen der Typ-Klammer schrieb Claude den ganzen
Session-Titel neu und ersetzte dabei Isors Thema „Harness · Kern-Punkte"
durch ein eigenes. Bemerkt nur, weil die Werkzeug-Rückmeldung den alten
Titel nannte; im nächsten Zug zurückgesetzt, die Klammer korrekt.
**Ursache:** Das Umbenennen-Werkzeug kann den eigenen Titel nur
überschreiben, nicht vorher lesen — die Sitzungsliste schließt die
eigene Session aus. Die Regel „das Thema gehört Isor, Claude ändert
daran kein Wort" (`WORKFLOW.md` → „Der Typ steht im Session-Titel") ist
damit blind auszuführen: Wer die Klammer setzt, muss raten, was er
stehen lässt.
**Regel:** Vorhanden, aber ohne Lese-Werkzeug nicht sicher befolgbar.
Gegenmittel: Die Rückmeldung des Umbenennens nennt den alten Titel —
nach jedem Setzen gegenprüfen und ein überschriebenes Thema sofort
wiederherstellen.
**Stand:** behoben 2026-12-17 — das Gegenprüfen nach dem Umbenennen
steht in `Kern/WORKFLOW.md` → „Der Typ steht im Session-Titel".

### 2026-08-26 — In die fremde Schicht geschrieben statt gemeldet
**Was:** Die Repo/Git-Session (Revier: Kern) schrieb zwei Einträge in
`Projekte/Isor_Tower/` — einen LOG-Eintrag zur Repo-Hygiene und den
Punkt „Portfolio-Präsentation" in die ROADMAP. Zeitgleich arbeitete
eine Parallel-Session an genau dieser Schicht und schrieb ihre ROADMAP
**vollständig neu**. Der Eintrag überlebte nur, weil sie ihn bemerkte
und ausdrücklich übernahm.
**Ursache:** Ausführungsfehler, keine Regellücke. Die Revier-Regel
(`WORKFLOW.md` → „Parallele Sessions") verlangt seit dem 2026-08-25
„melden statt schreiben", wenn die Arbeit eine fremde Schicht braucht.
Sie wurde nicht angewandt, weil der Gegenstand — die drei Repos —
über alle Schichten läuft und der Schreibweg dadurch naheliegend
wirkte. Genau dafür ist die Regel aber da: Das Thema greift über die
Schichten, das **Revier** folgt trotzdem dem Fokus des Abschnitts.
**Regel:** Vorhanden und ausreichend, erster scharfer Test bestanden
hat sie nicht. Merkmal für den Wiederholungsfall: Wenn eine Datei
außerhalb der eigenen Schicht liegt, ist die Frage nicht „passt der
Inhalt dorthin", sondern „ist es mein Revier".
**Stand:** behoben — die Revier-Regel steht in `Kern/WORKFLOW.md` →
„Parallele Sessions" (geschlossen am 2026-12-17, Isor).

### 2026-08-26 — Zwei Sessions wollten dieselbe Datei schreiben
**Was:** Die Design-Session „Isor's Tower · Multiplayer" wollte
`Projekte/Isor_Tower/ROADMAP.md` leeren und neu schreiben. Zwischen dem
Lesen und dem Schreiben hatte eine Parallel-Session dort den Punkt
„Portfolio-Präsentation" ergänzt. Das Schreiben schlug fehl, weil das
Werkzeug den veränderten Dateistand bemerkte; der fremde Punkt wurde
danach gelesen und in den neuen Plan übernommen.
**Ursache:** Die Revier-Regel (`WORKFLOW.md` → „Parallele Sessions", seit
2026-08-25) weist Schichten zu, aber nichts zeigt einer Session, welches
Revier gerade belegt ist. Beide Sessions handelten für sich richtig: Die
eine hatte die Projekt-Schicht als Fokus, die andere trug das Ergebnis
ihrer Repo/Git-Entscheidung dorthin ein, wo es hingehört. Ohne
Sichtbarkeit ist die Regel nicht befolgbar, sondern nur einhaltbar, wenn
man zufällig weiß, was nebenan läuft.
**Regel:** Vorhanden, aber ohne Anzeige nicht durchsetzbar — dieselbe
Sorte Lücke wie beim Session-Titel am 2026-08-25. Was gerettet hat, war
kein Regelwerk, sondern das Werkzeug: Ein Schreibversuch auf einen
veränderten Stand wird abgewiesen. Kandidat als bewusste Gegenmaßnahme:
Vor dem Ersetzen einer ganzen Datei wird sie unmittelbar davor erneut
gelesen, nicht nur zu Beginn des Abschnitts.
**Stand:** behoben 2026-08-26 — Neulesen vor dem Ersetzen steht in
`Kern/WORKFLOW.md` → „Parallele Sessions".

### 2026-08-26 — „Später, nur bei Bedarf" ist ein blinder Fleck
**Was:** In `Kern/ROADMAP.md` stand unter „Später, nur bei Bedarf" der
Punkt „Knowledge-Archivierung automatisieren." — eine Zeile ohne das
„was und warum", das die ROADMAP im eigenen Kopf vorschreibt. Er stammt
vom 2026-07-14 und meinte das Auslagern aus einer projektinternen
Pufferdatei; diese Architektur wurde am 2026-07-17 verworfen. Der Punkt
war damit **sechs Wochen lang gegenstandslos** und überlebte dabei den
Umbau auf 1.0.0, den auf 2.0.0 und die Prüfung vom 2026-08-23, die
vierzehn Befunde fand und die ROADMAP ausdrücklich zum Gegenstand hatte
(Befund P3 betraf sie). Im selben Abschnitt stand die unprüfbare
Bedingung „wieder prüfen, wenn er sicher programmiert" — dieselbe
Bauart, die am 2026-08-23 bei der Testphase erkannt und repariert wurde,
hier dreizehn Tage länger unbemerkt.
**Ursache:** Die Überschrift wirkt wie ein Häkchen. „Später, nur bei
Bedarf" sagt dem Auge „nicht jetzt", und der Blick springt weiter — die
Zeilen darunter werden zwar mitgelesen, aber nicht mehr geprüft. Keine
Prüfebene deckt den Abschnitt ab: `pruefen.py` sieht Form und Bestand,
nicht ob ein Punkt noch ein Objekt hat; der Pflegetag sieht Artifacts;
der Prüfbogen des Typs Prüfung fragt je **Datei**, nicht je Abschnitt,
und eine ROADMAP besteht die Fragen 1 bis 5 als Ganzes, während eine
einzelne tote Zeile darin durchrutscht.
**Regel:** Lücke, keine Missachtung. `DOC_RULES.md` Abschnitt 7 bekämpft
Verfall über Anzahlen und Stand-Stempel, hat aber nichts für einen Punkt,
dessen **Voraussetzung** weggefallen ist. Kandidat als Gegenmaßnahme:
Der Prüfbogen bekommt eine sechste Frage für Listendateien — *steht jeder
zurückgestellte Punkt noch auf einer Grundlage, die es gibt?* Nicht
maschinell prüfbar; ein Skript sieht die verworfene Architektur nicht.
**Stand:** behoben 2026-08-26 — der Prüfbogen fragt bei Listendateien
nach der Grundlage jedes zurückgestellten Punkts (`Kern/WORKFLOW.md` →
„Prüfung").

### 2026-08-26 — Session-Thema überschrieben, Wiederholungsfall
**Was:** Beim Setzen der Klammer zu Beginn dieser Session hieß der Titel
`Harness · Repo/Git (zu)`; Claude machte daraus
`Harness · Restpunkte (Design)` und änderte damit **das Thema**, nicht
nur die Klammer. `WORKFLOW.md` → „Der Typ steht im Session-Titel" sagt:
„Das Thema gehört Isor — er benennt die Session, und Claude ändert daran
kein Wort." Aufgefallen ist es Claude selbst, später am Tag, beim
Durchgehen der offenen Störungen auf Isors Frage hin; Isor hatte nicht
widersprochen.
**Ursache:** Der Titel war von der vorigen Session geerbt und trug die
Klammer `(zu)` — also der Anzeigezustand „abgeschlossen". Claude las das
als „kein gültiges Thema" und setzte ein neues. Diese Auslegung ist
nirgends gedeckt: Die Regel kennt nur „Thema gehört Isor" und „fehlt
eine Klammer, hängt Claude sie an, ohne den Rest anzufassen" — der Fall
„Klammer da, aber von gestern" kommt darin nicht vor.
**Regel:** Lücke plus Ausführungsfehler. Der Buchstabe war eindeutig und
wurde gebrochen; zugleich beantwortet die Regel den geerbten Titel nicht.
Dieselbe Sorte wie am 2026-08-25 („Session-Thema beim Klammer-Setzen
überschrieben"), nur aus anderem Anlass — dort ein Werkzeug ohne
Vorschau, hier eine eigene Auslegung. Der richtige Handgriff wäre
gewesen, das neue Thema **vorzuschlagen** statt es zu setzen; Claude hat
den alten Titel immerhin gemeldet, weil das Werkzeug ihn zurückgibt —
genau das Gegenmittel aus dem Eintrag vom 2026-08-25, das hier den
Nachweis überhaupt erst möglich machte.
**Stand:** behoben 2026-08-26 — der geerbte Titel ist in
`Kern/WORKFLOW.md` → „Der geerbte Titel" geregelt: vorschlagen, nicht
setzen.

### 2026-08-26 — Niemand fragt, ob eine temporäre Liste überfällig ist
**Was:** `_HARNESS_PRUEFUNG_1_0_0.md` lag vom 2026-08-23 bis zum
2026-08-26 in der Repo-Wurzel, obwohl sie sich im eigenen Schlusssatz
für archivierbar erklärte („Diese Liste ist damit archivierbar") und
alle vierzehn Befunde behoben waren. In diesen drei Tagen liefen
mehrere Sessions samt SessionStart-Hook über den Bestand; jede zählte
die Datei brav als eine von 56 mit. Aufgefallen ist es erst, als Isor
ausdrücklich fragte, ob am Harness alles fertig sei.
**Ursache:** Eine temporäre Datei ist die einzige Gattung im Bestand,
die **planmäßig wieder verschwindet** — und keine Prüfebene kennt diesen
Lebenslauf. `pruefen.py` prüft ihre Form und lässt sie bei den Prüfungen
1, 4 und 7 bewusst aus; `index_bauen.py` sortiert sie korrekt in die
Kategorie „Temporär"; beide fragen nicht, ob ihr Durchgang durch ist.
Der Zustand steht nur im Fließtext der Datei selbst, und dorthin sieht
niemand, der nicht gerade mit ihr arbeitet. Verwandt mit „Später, nur
bei Bedarf ist ein blinder Fleck" (oben, gleicher Tag), aber eine eigene
Mechanik: Dort wird eine Zeile übersehen, hier eine ganze Datei, die
sich sogar selbst für erledigt erklärt hat.
**Regel:** Lücke. `Kern/WORKFLOW.md` → „Prüfung" sagt „danach ins
Archiv", nennt aber kein „danach", das jemand feststellt — dieselbe
Bauart wie bei den unprüfbaren Bedingungen vom selben Tag. Gegenmittel,
als ROADMAP-Punkt aufgenommen (`Kern/ROADMAP.md`): `pruefen.py` meldet
als **Hinweis**, dass eine `_HARNESS_*.md` in der Wurzel liegt, samt der
Frage, ob ihr Durchgang abgeschlossen ist. Bewusst ein Hinweis und kein
Fund — während einer laufenden Prüfung gehört die Datei dorthin, ein
Fund wäre dann Rauschen.
**Stand:** behoben 2026-08-27 — `pruefen.py` hat als **Prüfung 9**
(„Befundlisten") das beschriebene Gegenmittel bekommen: Liegt eine
`_HARNESS_*.md` in der Wurzel, meldet sie als Hinweis, seit wann die
Datei unverändert ist, und fragt, ob der Durchgang durch ist. Hinweise
zählen getrennt von Funden, damit „0 Funde" verlässlich bleibt (Regel in
`Kern/WORKFLOW.md`, Ablauf von `/harness:sichern`). Belegt gegen einen
Wegwerf-Fall mit einer drei Tage alten Datei, nicht gegen die Null. Der
konkrete Fall war schon am 2026-08-26 erledigt (archiviert, Eintrag in
`Kern/_ARCHIV.md`).

### 2026-08-27 — Session-Thema überschrieben, dritter Fall
**Was:** Der erste Handgriff dieser Session war, den geerbten
Session-Titel „Harness · Befunde beheben (zu)" durch „Harness
fertigstellen (Development)" zu ersetzen — Thema **und** Klammer in einem
Zug, ohne Isor zu fragen. Bemerkt hat es Claude selbst, unmittelbar
danach beim Nachlesen der Regel; der alte Titel wurde wiederhergestellt
und trägt jetzt nur die richtige Klammer.
**Ursache:** Die Regel wurde erst **nach** dem Handgriff gelesen. Die
Klammer `zu` signalisiert „diese Session ist abgeschlossen", und daraus
folgte in einem Schritt „also darf ich neu benennen" — genau die
Fehlableitung, die der Eintrag vom 2026-08-26 beschreibt. Dass Isor im
selben Satz ein neues Vorhaben nannte, machte das Erfinden eines Themas
zusätzlich plausibel.
**Regel:** Die Regel greift und ist richtig formuliert
(`Kern/WORKFLOW.md` → „Der geerbte Titel": Claude **schlägt** ein Thema
vor, die Klammer darf er sofort richtig stellen). Sie stand nur noch
nicht im Kontext, weil das Umbenennen vor dem Lesen von `WORKFLOW.md`
passierte — Punkt 4 der Leseordnung, der Titel wird aber schon bei
Punkt 1 sichtbar. **Kein Gegenmittel vorgeschlagen:** Eine Regel früher
zu lesen ist keine Regel, sondern eine Ermahnung, und die Leseordnung
umzustellen hieße, `WORKFLOW.md` vor `INDEX.md` und `PLAN.md` zu setzen —
teuer für einen Handgriff, der nichts zerstört und sich in einer Sekunde
zurücknehmen lässt. Der Vorfall steht hier als dritter Beleg; wird es
ein vierter, ist die Abwägung neu zu führen.
**Stand:** behoben 2026-08-27 — Titel wiederhergestellt, Thema von Isor
unverändert übernommen.

### 2026-08-27 — Typ und Modus nicht am Anfang gefragt
**Was:** Auf Isors erste Frage antwortete Claude mit einer Übersicht der
offenen Themen und schrieb dazu, der Session-Einstieg sei gelesen —
„CLAUDE.md → INDEX → PLAN → WORKFLOW". `Kern/WORKFLOW.md` war zu diesem
Zeitpunkt nicht gelesen. Dadurch fiel die Regel aus, am Anfang jeder
Session nach Typ und Modus zu fragen. Nachgeholt im zweiten Zug, bevor
inhaltlich gearbeitet wurde.
**Ursache:** Zwei Fehler in einem. Die Leseordnung wurde nur teilweise
ausgeführt, und ihr Ergebnis wurde trotzdem als vollständig gemeldet. Die
zweite Hälfte wiegt schwerer: Ein ausgelassener Punkt fällt irgendwann
auf, eine falsche Vollzugsmeldung deckt ihn zu.
**Regel:** Die Regel greift und ist richtig formuliert (`WORKFLOW.md` →
„Typ, Modus und Regler": am Anfang jeder Session, bei jedem Typ — sie
stammt selbst aus einem Aussetzer vom 2026-08-22). Sie stand nur nicht im
Kontext. **Dieselbe Ursache wie beim Eintrag „Session-Thema
überschrieben, dritter Fall" vom selben Tag:** `WORKFLOW.md` ist Punkt 4
der Leseordnung, und heute sind zwei verschiedene Regeln daran
gescheitert, dass vor Punkt 4 gehandelt wurde. Mögliches Gegenmittel —
die wenigen Handgriffe, die vor Punkt 4 anstehen (Titel nicht anfassen,
Typ und Modus fragen), in `CLAUDE.md` bei Punkt 1 nennen, statt die
Leseordnung umzustellen.
**Stand:** behoben 2026-08-27 — Typ, Modus und Regler im zweiten Zug
gefragt, der Abschnitt lief als Design.

### 2026-08-28 — Versionsabhängige Unity-Angaben aus dem Gedächtnis behauptet
**Was:** Claude nannte drei Angaben als Tatsache, ohne sie zu prüfen.
`cloudEnabled: 1` wurde als Beweis für freigeschaltete Cloud-Dienste
angekündigt — das Feld stammt aus dem alten Services-Fenster und springt
in Unity 6 nicht mehr um; Isor suchte danach einen Schalter, den es nicht
gibt. Dazu „der Transport wird beim NetworkManager automatisch
mitgeliefert" (wurde er nicht) und „im Manifest landen deutlich mehr als
vier Pakete" (es waren fünf Zeilen, weil das Manifest nur direkte
Abhängigkeiten führt).
**Ursache:** Alle drei Angaben sind versionsabhängig, und alle drei ließen
sich in Sekunden prüfen — zwei im Projekt selbst (`ProjectSettings.asset`,
`Packages/manifest.json`), eine in der Doku. Nachgesehen wurde erst,
nachdem die Behauptung im Raum stand.
**Regel:** Fehlte. `Kern/DIAGRAM_RULES.md` und die Praxis verlangen, vor
einem Diagramm den echten Code zu lesen — für gesprochene
Tatsachenbehauptungen über Fremdsoftware gibt es nichts Entsprechendes.
**Gegenmittel:** Vor einer versionsabhängigen Aussage über Unity, ein
Paket oder ein Werkzeug erst im Projekt oder in der Doku nachsehen, sonst
die Unsicherheit benennen statt sie zu glätten. Dass das trägt, zeigt
derselbe Tag: Bei `NetworkTransform` und beim Input-Handler wurde vorher
nachgesehen — und beide Male wäre die Annahme falsch gewesen.
**Stand:** offen — Gegenmittel am 2026-08-28 als Punkt in
`Kern/ROADMAP.md` aufgenommen, geschrieben ist die Regel noch nicht.

### 2026-08-28 — „Entwurf vor Gerüst" gegen den Regler „Wer schreibt"
**Was:** Bei `NetTestPing` zeigte Claude das Gerüst, ohne vorher nach
Isors zwei Sätzen zu fragen. Die Regel „Entwurf vor Gerüst"
(`WORKFLOW.md`, Session-Typ Development) verlangt das vor **jedem**
Gerüst und sagt ausdrücklich, Claude solle die Antwort abwarten.
**Ursache:** Kurz zuvor war der Regler „Wer schreibt" umgestellt worden —
Bibliotheks-Anbindung und Wegwerf-Code schreibt Claude,
Entscheidungstragendes und selbst Entworfenes weiterhin Isor. Damit ist
ungeklärt, ob „Entwurf vor Gerüst" überhaupt noch greift, wenn Claude
schreibt: Die Regel begründet sich damit, dass Isor das Anfangen vor
einer leeren Datei übt — was entfällt, wenn er die Datei gar nicht
anlegt. Claude hat diese Frage nicht gestellt, sondern stillschweigend
für sich entschieden.
**Regel:** Unvollständig. `WORKFLOW.md` beschreibt beide Regeln, aber
nicht ihr Verhältnis zueinander. **Gegenmittel:** Beim Regler „Wer
schreibt" ergänzen, was mit „Entwurf vor Gerüst" geschieht, wenn er auf
*Claude* steht — und ob die Aufteilung nach Code-Sorte als dritte Stufe
des Reglers aufgenommen wird statt als mündliche Absprache zu bleiben.
**Stand:** offen.

### 2026-08-28 — Eine Entscheidung schrieb ihre Folge auf, nicht ihre Voraussetzung
**Was:** Der Eintrag „Der Vergleichstest misst Anzahl und Fingerabdruck, in
zwei Läufen" (`Projekte/Isor_Tower/DECISIONS/Multiplayer.md`, 2026-08-27)
legt fest, dass Lauf 1 „Editor gegen Build" vergleicht und damit „Mono
gegen IL2CPP ohne zweiten Rechner" isoliert. Dass die Builds dafür mit
IL2CPP gebaut sein müssen, steht nirgends — es war nie entschieden und
IL2CPP war nicht einmal installiert. Claude hat die Session auf dieser
Folge geplant und Isor gesagt, Abnahmepunkt 4 sei heute ohne Laptop
erreichbar. Aufgefallen ist es erst, als Isor beim fehlenden Modul
nachfragte, ob das wirklich sein muss.
**Ursache:** Der Eintrag nennt Was, Warum und Verworfenes — das verlangt
`DOC_RULES.md` so. Eine **Voraussetzung** ist keines von dreien: Sie ist
kein Grund für die Entscheidung, sondern eine Bedingung, unter der sie
gilt. Sie fiel deshalb durch das Raster, obwohl das Format sie tragen
kann: Der Eintrag vom 2026-08-25 in derselben Datei hat eine Zeile
„Bedingung, noch ungeprüft".
**Regel:** Unvollständig. `DOC_RULES.md` schreibt für DECISIONS die drei
Felder vor, aber keine Stelle für eine Bedingung — die Zeile vom
2026-08-25 entstand aus eigenem Antrieb und ist deshalb nicht wiederholbar.
**Gegenmittel:** Im DECISIONS-Format eine vierte, **optionale** Zeile
vorsehen — „Setzt voraus:" —, die genau dann gefüllt wird, wenn die
Entscheidung nur unter einer Bedingung gilt, die selbst nicht entschieden
wurde. Optional und nicht verpflichtend, weil die meisten Entscheidungen
keine haben und eine Pflichtzeile sonst mit „keine" zugemüllt wird.
**Stand:** offen — Gegenmittel am 2026-08-28 als Punkt in
`Kern/ROADMAP.md` aufgenommen, geschrieben ist die Regel noch nicht.

### 2026-08-28 — Session-Thema überschrieben, dritter Fall
**Was:** Beim Setzen der Klammer auf `zu` (`/harness:ende`, Schritt 5) hat
Claude den Titel vollständig ersetzt — aus „Isor's Tower · Netz-Prüfstand
(zu)" wurde „Isor's Tower · Phase 0 (zu)". Damit war das Thema weg, nicht
nur die Klammer. Im selben Zug bemerkt und zurückgesetzt; der
ursprüngliche Titel steht wieder.
**Ursache:** Der geerbte Titel. Diese Session begann mit dem Titel einer
vorigen, samt deren Klammer `zu`. Claude hat früh ein Thema
vorgeschlagen („Phase 0") und **keine Antwort** bekommen — Isor ging
direkt auf die Arbeit ein. Statt das als „nicht zugestimmt" zu behandeln,
wurde der eigene Vorschlag am Session-Ende stillschweigend als beschlossen
genommen. Dazu kommt das Werkzeug: Das Umbenennen nimmt nur den **ganzen**
Titel, nie die Klammer allein — wer die Klammer pflegt, muss den Rest
fehlerfrei wiederholen, und genau dort verrutscht es.
**Regel:** Vorhanden und eindeutig (`WORKFLOW.md`, „Der geerbte Titel":
Claude schlägt vor, setzt aber erst nach Isors Zustimmung). Sie hat nicht
gegriffen, weil sie den Fall **„Vorschlag bleibt unbeantwortet"** nicht
benennt. Ausbleibende Antwort ist keine Zustimmung.
**Gegenmittel:** In `WORKFLOW.md` bei „Der geerbte Titel" ergänzen, dass
ein unbeantworteter Themenvorschlag als **abgelehnt** gilt: Der geerbte
Titel bleibt dann bis zum Session-Ende stehen, gepflegt wird nur die
Klammer.
**Stand:** offen.

### 2026-08-30 — Werkzeug-Anzeige als Befund behandelt
**Was:** Claude meldete kaputte Kommentarzeichen (`\` statt `//`) im
`MainMenuController` und schickte Isor zur Reparatur — die Datei war
intakt. Erst als der Reparatur-Edit die Stelle nicht fand und eine
Direktlektüre folgte, flog der Fehlalarm auf.
**Ursache:** Die Trefferanzeige des Suchwerkzeugs hatte die Zeichen in
der Darstellung verfälscht; Claude urteilte aus der Anzeige statt aus
der Datei.
**Regel:** Fehlte in dieser Form. Gegenmittel benannt: Ein Befund an
einer Datei wird vor der Meldung an der Originalquelle gegengelesen,
nie nur an einer Such- oder Diff-Anzeige — dieselbe Linie wie „Befund
braucht Beleg" beim Ownership-Vorfall vom 2026-08-21.
**Stand:** offen — Fehlalarm noch in derselben Session korrigiert; ob
das Gegenmittel eine Regel wird, ist als ROADMAP-Frage gestellt
(2026-08-30).

### 2026-09-01 — Gerüst widersprach einer bestehenden Entscheidung
**Was:** Claude legte Isor ein Code-Gerüst für das Host-Optionen-Panel
vor, dessen letzter Punkt lautete: „show the panel itself" — die
Komponente sollte ihr eigenes GameObject einschalten. Genau dieser Weg
ist in `Projekte/Isor_Tower/DECISIONS/UI.md` (2026-08-16) verworfen, mit
einem gemessenen Fehlerbild dahinter: Ein Skript, das sein eigenes Objekt
abschaltet, wacht nie wieder auf (aufgetreten am `TamedSheepDisplay`).
Gefunden hat es Isor, nicht die Prüfung.
**Ursache:** Das Review-Gate in `Kern/CODE_GUIDELINES.md` hat fünf
Punkte — Fattening, Enum-Sicherheit, Werkzeugwahl, Naming, Artifact-Bezug
—, aber keinen, der fragt, ob der Plan einer bereits getroffenen
Entscheidung widerspricht. Claude hatte das Gate vor dem Coden
durchlaufen und alle fünf Punkte beantwortet; der Fehler lag außerhalb
ihres Rasters.
**Regel:** Fehlte. Gegenmittel benannt: ein sechster Punkt im
Review-Gate — *„Widerspricht der Plan einer Entscheidung in den DECISIONS
der berührten Schicht?"*. Er trifft genau die Lücke, weil die DECISIONS
die einzige Stelle sind, an der verworfene Wege festgehalten werden.
**Stand:** offen — der Fehler wurde vor dem Tippen abgefangen und das
Gerüst korrigiert; ob das Gegenmittel eine Regel wird, ist als
ROADMAP-Frage gestellt (2026-09-04).

### 2026-09-06 — Prüfkette las tote Overrides als lebendig, dreimal
**Was:** Beim Lobby-Bau meldete Claudes Datei-Prüfung dreimal, ein
geleerter OnClick trage noch seinen Eintrag — Isor wurde dreimal zu
einem „Nachtrag" aufgefordert, den er längst erledigt hatte. Aufgeklärt
hat es Isors Inspector-Blick und sein Beharren: In der Datei stand
`Array.size = 0` vor verwaisten Eintrags-Zeilen, die Unity beim Leeren
einer Instanz-Liste stehen lässt.
**Ursache:** Die Prüfungen (Claudes Inline-Parser wie
`szene_pruefen.py`) lesen Prefab-Überschreibungen Zeile für Zeile,
ohne dass die `Array.size`-Zeile die dahinter liegenden
`data[i]`-Zeilen entwertet — Unitys Aufräum-Faulheit war als Datenlage
nicht eingeplant.
**Regel:** Griff nicht: „Skripte prüfen Form und Bestand"
(`WORKFLOW.md`, Prüfebenen) — hier gab die Form ein falsches Bild des
Bestands. Gegenmittel benannt und bereits als Werkzeug-Punkt in
`Projekte/Isor_Tower/ROADMAP.md` (verwaiste Listen-Overrides erkennen,
2026-09-06).
**Stand:** ruht mit dem Unity-Altstand von Isor's Tower
(`Projekte/Isor_Tower/_ARCHIV.md`); wird nur aufgegriffen, wenn das
Projekt wieder angefasst wird (Isor, 2026-12-17).

### 2026-09-06 — Abgabetext-Auftrag zielte auf ein Dokument, das es nicht gibt
**Was:** Die Endsession vom Vormittag hinterließ nach Abschluss von
Baustein B den PLAN-Auftrag „Zuerst der Abgabetext für Baustein B" — ein
Semester-3-TDD existiert aber nicht: `TDD.md` ist das
Semester-2-Manuskript, und die Abgabe-Struktur wartet laut `PLAN.md`
auf die Semesteraufgaben. Isors Einspruch in der Folgesession deckte
es auf.
**Ursache:** Die Doku-Pflicht wurde korrekt befolgt — die
Development-Zeile („Abgabe-Abschnitt, wenn ein Baustein fertig wurde")
und der Baustein-Begriff kennen den Fall „Abgabedokument existiert noch
nicht" schlicht nicht.
**Regel:** `Kern/WORKFLOW.md`, Doku-Pflicht-Tabelle (Development) und
Begriff „Baustein" — griffen wörtlich, aber am Ziel vorbei.
**Stand:** behoben 2026-09-06 fürs Projekt — der ROADMAP-Punkt ist auf
„fällig, sobald die Abgabe-Struktur steht" umformuliert
(`Projekte/Isor_Tower/ROADMAP.md`); die Regel-Präzisierung steht als
Punkt in `Kern/ROADMAP.md`.

### 2026-09-06 — Typ und Modus nie gefragt, Wiederholungsfall
**Was:** Eine ganze Session lief ohne Abfrage von Typ und Modus. Isor
hatte den Typ von sich aus benannt („nur eine Session für Brainstorm",
später „lass uns designen"); Claude nahm ihn hin, ohne ihn zu setzen,
und fragte auch den Modus nicht. Aufgefallen erst bei `/harness:ende`,
als die Doku-Pflicht ihren Maßstab brauchte.
**Ursache:** Der Einstieg lief über eine offene Sachfrage („was können
wir grafisch machen"), nicht über eine Aufgabe. Die Leseordnung in
`CLAUDE.md` endet beim Prüfskript und übergibt nicht sichtbar an die
Typ-Abfrage — nichts im Ablauf erzwingt sie.
**Regel:** Griff nicht: „Am Anfang jeder Session fragt Claude nach Typ
und Modus" (`WORKFLOW.md`, Typ, Modus und Regler). Die Regel steht seit
dem 2026-08-22 und wurde damals aus genau diesem Aussetzer geschrieben —
sie ist eine Verhaltensregel geblieben und hat sich damit zum zweiten Mal
als vergesslich erwiesen (`DOC_RULES.md`, Abschnitt 1: Ein
Ausführungsfehler gehört automatisiert oder ins Format eingebaut).
**Stand:** offen — das Gegenmittel wird in drei ROADMAP-Punkten gebaut:
„Die Handgriffe vor Punkt 4 in `CLAUDE.md` nennen", „Bei ausbleibender
Antwort auf Typ und Modus einmal nachfassen" und Paket B
(`Kern/ROADMAP.md`; zugeordnet am 2026-12-17, Isor).

### 2026-09-06 — Zweimal ins Bauen gerutscht, bevor das Design stand
**Was:** In einer Design-Session begann Claude zweimal zu modellieren,
bevor die Form entschieden war — einmal direkt nach dem Vermessen des
Bestands, einmal nach der Halmform-Entscheidung. Beide Male stoppte Isor
("haben wir nicht gesagt, dass wir erst eine Design Session machen").
**Ursache:** Der Übergang vom Vermessen zum Bauen ist fließend — beides
ist derselbe Handgriff (Skript schreiben, Blender starten, Bild lesen).
Ohne benannte Grenze fehlt der Punkt, an dem gefragt werden müsste.
**Regel:** Griff nicht: „erst ein Design-Abschnitt (was und wie), dann
der Development-Abschnitt" (`WORKFLOW.md`, Brainstorm/Design). Die Regel
zielt auf den Wechsel zwischen Abschnitten und deckte den Fall innerhalb
eines Design-Abschnitts nicht ab.
**Stand:** behoben 2026-09-06 — Regel *Entscheiden vor Bauen* in
`Kern/ART_RULES.md`, Abschnitt „Bedienregeln", samt diesem Beleg. Kein
ROADMAP-Punkt auf Isors Entscheidung.

### 2026-09-07 — Gemeinschaftsboden außerhalb der Befehle beschrieben
**Was:** Bei offener Parallel-Session (Lane Defender) wurde `PLAN.md`
mehrfach direkt beschrieben — Auftrag überschrieben, Umstellungs-
Milestones ergänzt —, obwohl der Gemeinschaftsboden laut Revier-Regel
nur innerhalb von `/harness:sichern`, `/harness:wechsel` und
`/harness:ende` angefasst wird. Anlass war die Stack-Entscheidung; Isor
ordnete das Aufräumen ausdrücklich an, Claude meldete die Abweichung im
selben Zug. Kein Zusammenstoß entstanden.
**Ursache:** Die Regel kennt den Fall „Isor ordnet den Schreibzugriff
direkt an" nicht. Sie schützt vor unkoordinierten Parallel-Schreibern —
die Koordination lag hier aber bei Isor selbst, der als Einziger beide
Sessions sieht.
**Regel:** `Kern/WORKFLOW.md` → „Parallele Sessions", Punkt
„Gemeinschaftsboden". Gegenmittel wäre eine ausdrückliche
Zuruf-Ausnahme in der Regel; als ROADMAP-Punkt am 2026-09-07 bewusst
**nicht** aufgenommen (Isor: nur notieren).
**Stand:** behoben 2026-12-17 — beobachtet, kein zweiter Fall bis zum
2026-12-17 (Isor).

### 2026-09-11 — Kommentar-Arbeitsteilung beim Review nicht angewandt
**Was:** Beim Review der Ü3-Funktionen im Lane Defender gab Claude Isor
die Header-History-Zeile und eine Ausgabe-Korrektur als Aufgabe mit,
statt sie selbst zu ergänzen; die `///`-Summaries fehlten im Review
ganz. Isor musste die Arbeitsteilung einfordern („Kommentare und
History machst ja du").
**Ursache:** Die Regel steht seit dem 2026-07-18 in
`Kern/CODE_GUIDELINES.md` → „Kommentare & Datei-Header" („Header,
Summaries und Kommentare ergänzt Claude automatisch beim Review"). Sie
war beim Review nicht im Kontext: Gelesen waren nur SAE-Abschnitt und
Review-Gate — und das Gate endet vor dem Coden; nach dem Coden erinnert
keine Prüfebene an die Kommentar-Pflichten.
**Regel:** Vorhanden und eindeutig, reiner Ausführungsfehler. Gegenmittel
nach der DOC_RULES-Linie „Ausführungsfehler ins Format einbauen": die
Kommentar-Nachpflege als festen Prüfpunkt ans Review hängen — als Punkt
in `Kern/ROADMAP.md` aufgenommen (Isors Ja vom 2026-09-11).
**Stand:** offen — im Vorfall selbst behoben (History-Zeile, sechs
Summaries und das Leerzeichen am 2026-09-11 nachgetragen), die
Format-Verankerung steht aus.

### 2026-09-11 — Pflegetag 18 Tage ausgefallen, drei Pflegeregeln still gerissen
**Was:** Zwischen dem ersten Pflegetag (2026-08-23) und dem 2026-09-11
lief keiner; zwei Sonntage (30.08., 06.09.) vergingen ohne
`/harness:sonntag`. In der Lücke rissen drei Regeln, ohne dass etwas
meldete: `⚙️ System · Harness` stand nach dem Sprung auf 2.1.0
(2026-08-27) weiter auf 2.0.0, obwohl die Seite bei jeder neuen
Harness-Version nachgezogen wird; `Szenenwechsel & Lobby` (2026-08-30)
ging ohne Eintrag in den `ARTIFACT_INDEX.md`; und die gründliche Prüfung
einer Seite (seit 2026-08-25) lief kein einziges Mal. Aufgefallen ist
alles erst am Pflegetag selbst.
**Ursache:** Alle drei Regeln hängen an einem Vorsatz — der Pflegetag an
Isors Aufruf, das Nachziehen an der Erinnerung beim Versionssprung, der
Index-Eintrag an der Session, die veröffentlicht. Nichts Mechanisches
schaut hin: Den Artifact-Bestand sieht kein Skript, und dass ein
Pflegetag fällig ist, meldet niemand.
**Regel:** `WORKFLOW.md` → „Pflegetag (`/harness:sonntag`)"
(Wochentakt); `ARTIFACT_INDEX.md` → Regel unter `⚙️ System · Harness`;
`ARTIFACT_RULES.md` → „Pflege" (jede Änderung am Bestand wird
nachgetragen). Ausführungsfehler, keine fehlende Regel.
**Stand:** offen — Gegenmittel als ROADMAP-Punkt (`Kern/ROADMAP.md` →
„Pflege-Fälligkeiten als Hinweis in `pruefen.py`"). Die drei Folgen sind
am selben Tag behoben (`Kern/LOG.md`, 2026-09-11).

### 2026-09-12 — Kommentar-Arbeitsteilung übergangen, Wiederholungsfall
**Was:** Beim Ü4-Review im Lane Defender trug Claude Isor auf, den
`///`-Block über dem neuen Prototyp selbst zu schreiben — einen Tag
nach dem gleichlautenden Vorfall beim Ü3-Review (Eintrag 2026-09-11).
Isor musste die Arbeitsteilung erneut einfordern („Kommentare und
Headersachen sind deine Aufgabe, das habe ich dir schon mal gesagt").
**Ursache:** Wie am Vortag: Die Regel (`Kern/CODE_GUIDELINES.md` →
„Kommentare & Datei-Header": „Header, Summaries und Kommentare ergänzt
Claude automatisch beim Review") war beim Review nicht im Kontext — die
Datei war in der Session bis dahin gar nicht gelesen, nur die SAE-Namen
über das Spickzettel-Artifact. Nach dem Coden erinnert weiterhin keine
Prüfebene an die Kommentar-Pflichten.
**Regel:** Vorhanden und eindeutig, zweiter Ausführungsfehler in zwei
Tagen. Das am 2026-09-11 beschlossene Gegenmittel — die
Kommentar-Nachpflege als fester Prüfpunkt am Review (`Kern/ROADMAP.md`)
— steht noch aus; dieser Eintrag ist sein zweiter Beleg, ein neuer
Punkt ist nicht nötig.
**Stand:** offen — im Vorfall selbst behoben (History-Zeile,
`///`-Block und Include-Leerzeichen am 2026-09-12 von Claude
nachgetragen), die Format-Verankerung steht weiter aus.

### 2026-09-12 — Theorie-Happen übersprungen, Entwurf von Unbekanntem verlangt
**Was:** Bei L3 Ü2 verlangte Claude Isors Zwei-Satz-Entwurf für den
ersten Pointer, ohne den Theorie-Happen davor zu liefern — Isor musste
stoppen („das ist mir zu wenig visuell, ich habe doch noch nie einen
Pointer gesehen"). Bei Ü3 folgte aus derselben Wurzel eine
Stapel-Erklärung (Temporär, Literal und Lebensdauer in einem Zug statt
der einen Unterscheidung), die in Frust mündete („ich weiß nicht, ob
ich doof bin").
**Ursache:** Der Ablauf je Baustein steht in
`Projekte/Lane_Defender/DECISIONS.md` → „Das Projekt ist der Kurs":
Theorie-Happen mit Zahlenbeispiel → Entwurf → Gerüst. Bei Ü4 am
Vormittag wurde er befolgt, bei Ü2 übersprungen — „danach L3" wurde
als Startsignal fürs Entwerfen gelesen, nicht fürs Erklären. Die
Stapel-Erklärung verstieß gegen keine geschriebene Regel, nur gegen
den Zweck des Lernmodus.
**Regel:** Vorhanden und eindeutig, reiner Ausführungsfehler.
Gegenmittel benannt (der Theorie-Happen als fester erster Schritt in
jedem Aufgabenzettel), auf Isors Entscheidung vom 2026-09-12 bewusst
**nicht** als ROADMAP-Punkt aufgenommen — erst bei Wiederholung.
**Stand:** behoben 2026-12-17 — im Vorfall behoben, kein
Wiederholungsfall bis zum 2026-12-17 (Isor).

### 2026-09-13 — Kommentar-Arbeitsteilung an Isor delegiert
**Was:** Claude packte die SAE-Datei-Köpfe der neuen Output-Dateien in
Isors Aufgabenliste, obwohl Kommentare, Datei-Header und Summaries
laut Arbeitsteilung ausnahmslos Claude schreibt. Isor musste die Regel
selbst anmahnen („wir haben immer wieder diesen Fehler").
**Ursache:** Das Review-Gate — vor dem Coden die CODE_GUIDELINES
durchgehen — wurde beim Einstieg in den Code-Abschnitt übersprungen;
die Regel stand die ganze Zeit dort (Abschnitt „Kommentare &
Datei-Header", Arbeitsteilung).
**Regel:** Vorhanden und eindeutig, griff aber nicht:
`Kern/WORKFLOW.md` → Development → „Vor dem Coden: Review-Gate aus
CODE_GUIDELINES.md durchgehen". Reiner Ausführungsfehler.
**Stand:** offen — im Vorfall behoben (Köpfe nachgetragen, Regel als
persistentes Claude-Memory verankert). **Noch am selben Tag
wiederholt:** Beim SymbolTest-Umzug standen die neuen Dateien erneut
ohne Köpfe da, bis Isor es anmahnte. Das Gegenmittel ist damit nach
der Wiederholungs-Regel als Aufgabe aufgenommen (`Kern/ROADMAP.md` →
„Kommentar-Pass als fester Review-Schritt festschreiben").

### 2026-09-13 — V-Nummern aus dem falschen Repo
**Was:** Im Knowledge-Repo tragen zwei Commits die Harness-Nummern
`V 0.0069` und `V 0.0070`, obwohl die eigene Zählung bei `0.0036`
stand. Isor fiel es beim Committen auf; er setzte die Zählung mit
`V 0.0038` bewusst fort und meldete den Fall in der Session.
**Ursache:** Beim Nachschlagen der nächsten Nummer wurde `git log` im
falschen Repo gelesen — die Harness-Nummer wanderte in den
Knowledge-Commit-Titel. Begünstigt dadurch, dass mehrere Repos in
einer Session berührt werden und die Zählungen ähnlich aussehen.
**Regel:** Vorhanden, griff nicht: `Kern/VERSIONIERUNG.md`,
Abschnitt 1 — „Je Repo eine eigene Zählung. Die nächste Nummer wird
per `git log` nachgeschlagen."
**Stand:** behoben 2026-09-13 — Historie bleibt unangetastet; Lesart
aller drei Zählungen und die neue Regel „eine vergebene Nummer wird
nie rückwärts repariert" stehen in `Kern/VERSIONIERUNG.md`,
Abschnitt 1. Knowledge zählt ab `0.0039` normal weiter.

### 2026-09-18 — Chronik-Eintrag am falschen Ort eingefügt
**Was:** Claude fügte den Lern-Log-Eintrag zur Solo-Runde (18.09.)
direkt hinter dem 14.09.-Aufbau-Eintrag ein statt am Datei-Ende — er
stand damit vor dem 14.09.-Unterrichts-Eintrag, und die Chronik
behauptete eine falsche Zeitfolge. Beim nächsten Anfügen selbst
bemerkt und repariert; `pruefen.py` bestätigte danach 0 Chronik-Funde.
**Ursache:** Als Anker fürs Anhängen diente der zuletzt selbst
geschriebene Eintrag aus dem Kontext-Gedächtnis statt des
tatsächlichen Datei-Endes — dass die Abend-Session vom 14.09. dahinter
längst ergänzt hatte, blieb so unsichtbar.
**Regel:** Vorhanden, griff nicht: `Kern/DOC_RULES.md`, Abschnitt 4 —
„Ergänzt wird nach Datum" — und `Kern/WORKFLOW.md`, Parallele
Sessions — „Eine ganze Datei wird unmittelbar vor dem Ersetzen erneut
gelesen." Reiner Ausführungsfehler.
**Stand:** behoben 2026-09-18 — Eintrag ans Datei-Ende verschoben,
Chronik-Prüfung grün; Gegenmittel als persistentes Claude-Memory: vor
jedem Chronik-Anhang das Datei-Ende frisch lesen. `pruefen.py`
(Prüfung 2, Datumsfolge) bleibt das Netz dahinter.

### 2026-09-19 — Glossar-Wächter benennt die falsche Datei als „jünger"
**Was:** Beim Sichern meldete `pruefen.py` (Prüfung 5),
`Uni/DECISIONS.md` und `Projekte/Isor_Tower/ROADMAP.md` seien jünger
als das Glossar und ihre Kurzformen gegenzulesen — beide waren seit
dem 14.09. bzw. 11.09. unverändert. Tatsächlich jünger waren die
namensgleichen Lane-Defender-Dateien der laufenden Session.
**Ursache:** Die Besitzer-Suche `finde()` sucht bewusst über den
Dateinamen in allen Schichten (gleiche Dateinamen je Schicht sind
gewollt — `Kern/DOC_RULES.md`, Abschnitt 6). Prüfung 5 vergleicht
dann die Zeitstempel **aller** Namensvettern, schreibt in die Meldung
aber den Besitzer aus der Glossar-Zeile — bei einem Treffer in einer
fremden Schicht steht so die falsche Datei da.
**Regel:** Fehlte — kein Ausführungsfehler, das Skript tut, was
gebaut wurde; nur sein Meldungstext führt in die Irre.
**Stand:** offen — Gegenmittel als Aufgabe in `Kern/ROADMAP.md` →
„Glossar-Wächter: Besitzer pfadgenau prüfen". Erneut aufgetreten am
2026-10-03 — dieselben zwei Fremd-Dateien, Auslöser diesmal die
M5/M6-Schreibrunde im Lane Defender; die Session hat den Mechanismus
erst neu hergeleitet und dann diesen Eintrag gefunden.

### 2026-09-20 — „/W4 grün" stand in den Chroniken, gemessen wurde /W3
**Was:** Mehrere LOG-, ROADMAP- und LERNLOG-Einträge (13.09.–19.09.)
melden „/W4 grün" bzw. „/W4-warnungsfrei" für Lane-Defender-Builds.
Beim ersten Selbst-Build durch Claude fiel auf: Die `.vcxproj` stand
seit Anlage in allen vier Konfigurationen auf Level3 — `Level4` war
nie eingetragen (git-Suche über die gesamte Historie). Der erste
echte W4-Build zeigte zwei bis dahin unsichtbare Warnungen (die
erwartete C4100 und ein totes Doppel-return in `InitConsole`).
**Ursache:** Die Warnstufe wurde nie am Projekt verifiziert; „/W4"
galt als Praxis und wanderte als geglaubter Standard in die Doku —
Sessions schrieben die Angabe fort, statt die Messgrundlage
(die Projekteinstellung) einmal nachzusehen.
**Regel:** `Kern/WORKFLOW.md`, „Nur Belegtes" — keine Zahl, die nicht
gemessen wurde. Sie hat wiederholt nicht gegriffen, weil die Angabe
plausibel war und niemand sie anzweifelte.
**Stand:** behoben am 2026-09-20 — Level4 steht real in allen vier
Konfigurationen, das tote return ist entfernt, die C4100 war bewusst
offen und ist mit der Zeichen-Aufnahme verschwunden. Kein
ROADMAP-Punkt: Das Gegenmittel (die Einstellung selbst ist jetzt die
Quelle) ist umgesetzt; Isor hat es bei der Störungs-Frage bestätigt.

### 2026-09-27 — Geparkte Design-Frage ohne Wortlaut notiert
**Was:** Der M2-Design-Abschnitt (20.09.) parkte eine Spawn-Frage für
das M3-Design. Notiert wurde aber nur der Zeiger — „Spawn-Plan
(geparkte Frage aus dem M2-Design)" im LOG der Schicht und in der
PLAN-Übergabe —, nie die Frage selbst: weder in den DECISIONS noch
auf der Design-Seite. Beim M3-Design (27.09.) war der Wortlaut nicht
mehr rekonstruierbar; der Spawn-Plan wurde komplett frisch designt.
**Ursache:** Das Parken kennt kein Aufschreib-Gebot. `Kern/WORKFLOW.md`
(Typ Development) sagt für Architektur-Fragen nur „werden notiert und
in den nächsten Design-Abschnitt gegeben" — notiert wurde der
Umstand, nicht der Inhalt; keine Regel verlangt Wortlaut und
Ablageort.
**Regel:** Fehlte — der Verweis sah aus wie eine Notiz, war aber nur
ihre Ankündigung.
**Stand:** offen — Schaden diesmal gering, weil der M3-Spawn-Plan das
Feld ohnehin vollständig abdeckte. Gegenmittel als Aufgabe in
`Kern/ROADMAP.md` → „Park-Regel um das Wortlaut-Gebot ergänzen"
(Isors Entscheid bei der Störungs-Frage, 2026-09-27).

### 2026-10-06 — Commit-Texte in die Repo-Wurzeln gelegt
**Was:** Das `/harness:ende` der V2-Session lieferte die drei
Commit-Texte als `COMMIT_V0082.txt`, `COMMIT_V0049.txt` und
`COMMIT_V0002.txt` **in die Wurzeln der drei Repos**. Dort standen sie
als unversionierte Dateien in genau dem Git-Status, den sie
beschreiben — in GitHub Desktop wären sie als zu committende Dateien
aufgetaucht. Isor meldete es am 2026-10-07 beim Session-Start.
**Ursache:** Die Regel nennt die Lieferform nur halb: „der Vorschlag
kommt deshalb als Datei zum Kopieren, nie als `git commit`-Befehl"
(`Kern/WORKFLOW.md` → „Session-Ende") — **wo** die Datei liegt, sagt
sie nicht. Die Repo-Wurzel ist der schlechteste Ort: Die Datei
verschmutzt den Stand, den sie committen soll. Kein Netz dahinter:
`pruefen.py` (Prüfung 9) meldet nur `_HARNESS_*.md` in der Wurzel —
der Lauf vom 2026-10-07 stand auf „0 Hinweise", während
`COMMIT_V0082.txt` dort lag.
**Regel:** Vorhanden, aber unterbestimmt — Ablageort und Benennung
fehlen. Gegenmittel beim Folgeeintrag (2026-10-07, unten), weil erst
der zweite Vorfall die ganze Lücke zeigte.
**Stand:** behoben 2026-10-07 — die drei Dateien aus den Wurzeln in
den Session-Ordner verschoben und im Chat als Dateien angehängt; die
Regel-Lücke selbst führt der Folgeeintrag.

### 2026-10-07 — Commit-Lieferung ohne Repo-Zuordnung
**Was:** Bei der Neulieferung derselben drei Texte hingen die Dateien
unverändert als `COMMIT_V0082.txt`, `COMMIT_V0049.txt` und
`COMMIT_V0002.txt` im Chat — aus Name und Inhalt war nicht zu
erkennen, welcher Text in welches Repo gehört; die Zuordnung stand nur
in einer Chat-Tabelle daneben. Isor meldete es sofort („man weiß nicht
mal, für was die Commits sind — das hatten wir die letzten Male
besser").
**Ursache:** Dieselbe Lücke wie am Vortag: Die Lieferform ist
nirgends festgeschrieben, jede Session erfindet sie neu — diesmal
stimmte der Ort, aber der Dateiname trug nur die Nummer, nicht das
Repo.
**Regel:** Vorhanden, aber unterbestimmt (`Kern/WORKFLOW.md` →
„Session-Ende"). **Gegenmittel:** die Lieferform dort festschreiben —
je Repo eine Datei `COMMIT_<Repo>_V<Nummer>.txt`, abgelegt außerhalb
der Repos (Session-Ordner), im Chat als Datei angehängt.
**Stand:** behoben 2026-12-17 — die Lieferform steht in
`Kern/WORKFLOW.md` → „Session-Ende" (Paket A, Runde 1).

### 2026-10-07 — Fließband-Code ohne gemeinsamen Durchgang
**Was:** In der V3-Session des Model-Viewers schrieb Claude drei neue
Klassen am Stück (Geometry, Texture, Camera), mit Konzept-Bildern und
Verteidigungs-Sätzen, aber ohne den gemeinsamen Code-Durchgang je
Stück. Isor meldete am Baustein-Ende: „du hast einfach geschrieben …
ich habe da gar nichts gemacht und dadurch weiß ich auch nichts."
**Ursache:** Die Arbeitsteilung vom 2026-10-01 (`Uni/DECISIONS.md` →
„3D-Model-Viewer minimal") hat zwei Hälften — „Claude schreibt das
Drumherum" **und** „gemeinsamer Durchgang bis es sitzt". Unter dem
Termindruck (V1–V3 vor dem Jam-Briefing am 08.10.) lief die erste
Hälfte dreimal, die zweite wurde auf Erklärungen verkürzt und ans
Tagesende verschoben. Für Isor ist Code, den er weder getippt noch
durchgegangen ist, Nullwissen — der Durchgang ist keine Kür, er ist
die zweite Hälfte des Vertrags.
**Regel:** Vorhanden, aber unterbestimmt: Sie sagt nicht, **wann** der
Durchgang fällig ist. Gegenmittel: je Fließband-Stück der Durchgang
**sofort nach dem Bau**, vor dem nächsten Stück — und bei Zeitdruck
eher den Baustein schneiden als den Durchgang.
**Stand:** offen — der Durchgang der drei Klassen wurde am 2026-10-07
unmittelbar angesetzt (Datei für Datei, Stationen-Format); ob das
Gegenmittel als Punkt in die Uni-ROADMAP kommt, entscheidet Isor
(Frage gestellt am 2026-10-07).

### 2026-10-07 — Delegiertes Nachziehen scheiterte an der Rechteprüfung
**Was:** Am Pflegetag gab Isor frei, sieben Artifact-Seiten parallel
nachzuziehen. Claude reichte die Freigabe per Nachricht an die sieben
Prüf-Agenten weiter; jeder wurde schon beim ersten Schreibschritt von
der Rechteprüfung des Auto-Modus gesperrt („Unrequested Commit in a
Connected App"). Nichts wurde geschrieben, die Seiten zog Claude danach
mit Isors direkter Freigabe selbst nach.
**Ursache:** Eine Freigabe, die nur über die Hauptsession ankommt, zählt
für einen Agenten nicht als Freigabe des Nutzers — eine Schutzregel
gegen weitergereichte Rechte, kein Fehler. Claude hatte sie beim
Delegieren nicht bedacht.
**Regel:** Fehlte. Gegenmittel: Agenten nur lesend einsetzen (prüfen,
suchen, Befunde vorbereiten); alles, was schreibt oder veröffentlicht,
macht die Hauptsession mit Isors direkter Freigabe.
**Stand:** behoben 2026-12-17 — die Regel steht in `Kern/WORKFLOW.md` →
„Agenten".

### 2026-10-07 — Durchsicht übernahm eine Zahlen-Korrektur nicht
**Was:** Die gründliche Prüfung von `💡 Poisson-Disc-Sampling` fand
Gras-Radius 0,6 m und 94 MB auf der Seite. TDD_NOTES hatte beides am
2026-08-08 auf 0,5 m und 134 MB korrigiert. Die Durchsicht vom
23./24.08. hatte die Seite geprüft und im Index vermerkt „Alle Zahlen
unverändert — sie hielten der Prüfung stand".
**Ursache:** Geprüft wurde gegen die Rechnung auf der Seite selbst, die
in sich stimmig wirkte — nicht gegen die jüngste Korrektur der Quelle.
Ein Korrektur-Vermerk weiter unten in TDD_NOTES blieb ungelesen.
**Regel:** Fehlte. Gegenmittel: Bei Zahlen auf einer Seite in der
führenden Quelle zuerst nach späteren Korrekturen suchen (Datum,
„korrigiert"), dann erst rechnen.
**Stand:** behoben 2026-12-17 — „Jüngste Korrektur zuerst" steht in
`Kern/ARTIFACT_RULES.md` → „Wann geschaut wird", gründliche Prüfung.

### 2026-10-07 — VS-Puffer überschrieb Claudes Datei-Änderungen
**Was:** Für ein Experiment schrieb Claude zwei Änderungen in die
`main.cpp` des Model-Viewers. Beim nächsten Build zeigte das Programm
den alten Stand, und die Datei auf der Platte trug wieder den Zustand
vor den Änderungen — Isor meldete „es hat sich gar nichts geändert",
die Einbauten hatte nie jemand gesehen.
**Ursache:** Visual Studio hielt die Datei mit einem älteren Puffer
offen und schrieb ihn beim Build auf die Platte zurück; der
Reload-Dialog („Datei wurde außerhalb geändert — neu laden?") war
nicht bestätigt. Claudes Edit und der VS-Puffer sind zwei Schreiber
auf derselben Datei, und der spätere gewinnt.
**Regel:** Fehlte — die Arbeitsteilung „Tippfehler und Konstanten
schreibt Claude direkt in die Datei" kennt den Fall der in VS
geöffneten Datei nicht.
**Stand:** behoben 2026-12-17 — die Reload-Regel steht in
`Kern/CODE_GUIDELINES.md`, bei der Arbeitsteilung.

### 2026-10-09 — Modulname wiederholt falsch geschrieben
**Was:** Claude schrieb die Modulbezeichnung ins Mini-GDD als „5-101";
nach Isors erster Korrektur wurde daraus „XD101" — wieder falsch.
Richtig ist `5FSC0XD101_P` (Canvas: `5FSC0XD101_P 0926`). Isor musste
zweimal korrigieren, das zweite Mal von Hand in der Fassung, die an
die Dozentin ging, und stufte den Fall selbst als Störung ein.
**Ursache:** „5-101" ist eine beim Anlegen der Semester-3-Dateien
erfundene Kurzform. Sie steht seitdem im Bestand — unter anderem im
Kopf von `Uni/Semester_3/STUNDENPLAN.md`, dem Besitzer der
Modulbezeichnung — und jede Session las sie als gegeben und schrieb
sie weiter: Der Fehler verstärkte sich selbst. Der richtige Code stand
die ganze Zeit daneben (Track-Code im selben Kopf, Ordnername
`Portfolio_5FSC0XD101_Rosenberg` in `Uni/ROADMAP.md`). Die
Nachbesserung „XD101" beging denselben Fehler erneut: wieder eine
selbst gebaute Kurzform statt der offiziellen Bezeichnung.
**Regel:** Fehlte. Keine Prüfebene gleicht Eigennamen und offizielle
Bezeichnungen gegen ihre Quelle ab — dieselbe Familie wie
„Versionsabhängige Unity-Angaben aus dem Gedächtnis behauptet"
(2026-08-28): behauptet statt nachgesehen. Gegenmittel: den Bestand
bereinigen (lebende Dateien auf `5FSC0XD101_P`, Chroniken und datierte
Einträge bleiben) — als Punkt in `Uni/ROADMAP.md` (Isors Ja vom
2026-10-09); zusätzlich trägt Claudes Projektgedächtnis seit heute die
offizielle Form.
**Stand:** offen — die Mini-GDD-Fassungen sind am 2026-10-09
korrigiert, der Bestand folgt über den ROADMAP-Punkt.

### 2026-10-10 — Spielaufbau aus der Skizze erraten und aufgeschrieben
**Was:** Beim Portal-Design im Game Jam nahm Claude an, die Welt mit
Gegnern und Eimern sei die Skizzenwelt und angemalt werde in der
bunten Welt — genau umgekehrt. Die Annahme stand schon im Datei-Header
von `ColorBucket.cs` („collects in the sketch world") und im Kopf der
ROADMAP von `Projekte/GameJam_S3_2026/`, bevor Isor sie korrigierte.
Beides wurde sofort berichtigt; der Header war noch nicht gepusht.
**Ursache:** Abgeleitet aus Isors Skizze und den Bildbeschriftungen
(„sketchWorld" / „coloredWorld") statt einmal nachgefragt — und dann
ohne Bestätigung in zwei Dateien geschrieben, wo es verbindlich
aussieht. Dieselbe Familie wie „behauptet statt nachgesehen"
(2026-08-28, 2026-10-09), hier mit einer Ableitung statt einem
Gedächtnisinhalt.
**Regel:** Fehlte. „Nur Belegtes" (`Kern/WORKFLOW.md`, Ablauf von
`/harness:sichern`) gilt erst beim Sichern, nicht für das Schreiben
mitten in der Arbeit. Gegenmittel als Aufgabe in `Kern/ROADMAP.md` →
„Abgeleitetes erst bestätigen, dann aufschreiben" (Isors Ja,
2026-10-11).
**Stand:** behoben 2026-12-17 — die Regel steht in `Kern/WORKFLOW.md` →
„Arbeitsteilung am Text".

### 2026-10-15 — Abgabetext geschrieben, bevor Isor erzählt hatte
**Was:** Isor bat um den Reflexionstext für die Game-Jam-Review. Claude
las die Schicht-Doku und das Team-Repo und schrieb daraus einen
vollständigen Abgabetext samt Urteilen über die Teamarbeit. Isor stellte
daraufhin klar: „ich sage was war und daraus machen wir ein text". Der
Entwurf wurde verworfen und aus seinem Bericht neu gebaut; danach waren
noch drei Korrekturrunden nötig — das Aufgaben-Board stammte von Georgi
und nicht von Isor, die Asset-Vorgaben waren nicht vorab in Meetings
festgelegt worden, und der Absprache-Absatz traf seine Lage nicht.
**Ursache:** Die Fakten im Repo tragen, was gebaut wurde — nicht, wie
Isor die Zusammenarbeit beurteilt und was er dabei angenommen hatte.
Claude behandelte eine Urteilsfrage wie eine Belegfrage und begann beim
Schreiben statt beim Zuhören. Dieselbe Familie wie „Abgeleitetes erst
bestätigen, dann aufschreiben" (2026-10-10), hier nicht über den
Spielaufbau, sondern über Menschen.
**Regel:** Fehlte. „Nur Belegtes" (`Kern/WORKFLOW.md`) verlangt Belege,
sagt aber nicht, dass Isors Urteil selbst der Beleg ist und zuerst
eingeholt wird. Gegenmittel als Aufgabe in `Kern/ROADMAP.md` → „Erst
Isors Bericht, dann der Text" (Isors Ja, 2026-10-15).
**Stand:** behoben 2026-12-17 — die Regel steht in `Kern/WORKFLOW.md` →
„Arbeitsteilung am Text".

### 2026-10-16 — Session-Auftrag mit überholter Engine-Angabe
**Was:** Für die Vorbereitungs-Session „Ideen-Vorlauf: drittes
Spielkonzept" gab Claude als Rahmen „Unreal/C++, erstes
Unreal-Projekt" mit. Das Semester-Spiel entsteht aber seit dem
Engine-Entscheid vom 2026-10-09 in Unity/C# (`Uni/DECISIONS.md`).
Isor erkannte den Fehler am Karten-Text, löschte die Session, und sie
wurde mit richtigem Rahmen neu gestartet.
**Ursache:** Claude leitete die Engine aus dem PLAN-Abschnitt
„Umstellung auf Unreal + C++" (Stand 2026-09-07, heute nur noch
Lernschiene) und dem eigenen Sitzungsgedächtnis ab, statt die
besitzende Datei zu prüfen — der Eintrag „2026-10-09 —
Engine-Entscheid: Unity" stand längst in `Uni/DECISIONS.md`, samt
Glossar-Zeile „Stack-Entscheidung".
**Regel:** Fehlte in dieser Schärfe: Fakten in einem Session-Auftrag
sind Behauptungen wie in einem Dokument — sie kommen aus der
besitzenden Datei, nicht aus dem Gedächtnis. Verwandte Aufgabe:
`Kern/ROADMAP.md` → „Abgeleitetes erst bestätigen, dann
aufschreiben".
**Stand:** offen — im Vorfall behoben; das Gegenmittel hängt seit dem
2026-12-17 am ROADMAP-Punkt „Datei-Befunde nur aus der Originalquelle"
(`Kern/ROADMAP.md`, Isor).

### 2026-10-18 — Amend-Empfehlung gegen die Nummern-Regel
**Was:** Nach Isors Commit mit dupliziertem Titel „Update V 0.0090"
empfahl Claude Amend plus Force-Push und legte die Wahl als
Klickfeld vor; Isor folgte der Empfehlung. `Kern/VERSIONIERUNG.md`
§ 1 schreibt seit dem 2026-09-13 das Gegenteil vor: Eine vergebene
Nummer wird nie rückwärts repariert — der Ausreißer bleibt stehen,
wird in der Projekt-Klammer vermerkt, und gezählt wird ab dem
jüngsten Titel weiter.
**Ursache:** Claude prüfte die besitzende Datei nicht, bevor er die
Weggabelung vorlegte — die Empfehlung kam aus allgemeinem
Git-Wissen statt aus der Regel. Aufgefallen erst Stunden später,
beim Nachschlagen der Zählweise für das neue Projekt-Repo.
**Regel:** Dieselbe Schärfung wie am 2026-10-16: Fakten — hier der
vorgesehene Umgang mit einer Falsch-Nummer — kommen aus der
besitzenden Datei, nicht aus dem Gedächtnis. Verwandte Aufgabe:
`Kern/ROADMAP.md` → „Abgeleitetes erst bestätigen, dann
aufschreiben".
**Stand:** abgeschlossen — rückgängig machen wäre ein zweiter
Historien-Umschrieb; die Zählung läuft seit V 0.0091 wieder normal.
Kein neuer ROADMAP-Punkt (Isor, 2026-10-18), das Gegenmittel läuft
über den bestehenden.

### 2026-10-18 — Fertige Lösung vor Isors Entwurf
**Was:** Beim Menü-Fix (First Selected) präsentierte Claude zwei
fertig benannte Komponenten samt Zuschnitt, bevor Isor das Problem
durchdenken konnte. Damit waren „Entwurf vor Gerüst" (WORKFLOW,
Development) und die Arbeitsweise „erst gemeinsam verstehen, Isor
sucht die Lösung zuerst" übergangen. Isor forderte sie ein; danach
lief der Takt richtig: Fakten → Isors Entwurf → Bewertung → Isor
tippt — und trug durch beide Menü-Bausteine.
**Ursache:** Claude behandelte den „kurzen Fix" als Ausnahme vom
Lern-Takt. Kleine Aufgaben verleiten zum Lösungs-Sprung; der Takt
gilt aber größenunabhängig.
**Regel:** Existierte, fehlte in der Schärfe: Vor dem Gerüst kommt
das gemeinsame Problem-Verstehen, und die Lösung sucht zuerst Isor —
auch bei Mini-Fixes.
**Stand:** abgeschlossen — Claudes projektübergreifendes Gedächtnis
am 2026-10-18 nachgeschärft; kein ROADMAP-Punkt (Isor, 2026-10-18).

### 2026-10-20 — Typ und Modus gefragt, aber nicht eingefordert
**Was:** Claude fragte am Session-Anfang nach Typ und Modus, bekam
keine Antwort und arbeitete ohne Nachfassen weiter. Der ganze Abschnitt
lief damit ohne gesetzten Typ; benannt wurde er erst beim
`/harness:ende`. Dazu blieb der geerbte Session-Titel `(zu)` über die
ganze Arbeit stehen, also ein Titel, der die Session für geschlossen
erklärt, während in ihr gearbeitet wird.
**Ursache:** Die Frage stand als Textblock am Ende einer langen
Antwort und ging unter, weil Isor zugleich im Discord-Gespräch mit der
Dozentin war. Claude las das Ausbleiben der Antwort als
stillschweigendes Weitermachen statt als offene Frage. Beim Titel kam
dazu, dass die Klammer ohne Typ nicht zu setzen war und Claude das
Thema nach der Regel nicht erfinden darf.
**Regel:** Existiert und griff nicht: WORKFLOW, „Typ, Modus und
Regler" (am Anfang jeder Session fragt Claude nach Typ und Modus) und
„Der geerbte Titel". Beide regeln das Fragen; keine der beiden sagt,
was bei ausbleibender Antwort gilt.
**Stand:** offen — Gegenmittel wäre, bei ausbleibender Antwort einmal
nachzufassen, bevor der Abschnitt weiterläuft.

### 2026-10-28 — Veralteter Netz-Rat zweimal am selben Tag
**Was:** Beim Netz-Block von Pathmakers TD empfahl Claude erst
StartHost im Awake (ILPP-Ausnahme beim Play, eine volle Fehlerrunde),
dann das Rezept `[ServerRpc(RequireOwnership = false)]`, das die IDE
sofort als veraltet meldete — seit NGO 2.7 gilt das universelle
`[Rpc]`-Attribut samt InvokePermission, und das Projekt läuft auf
2.13.3. Isors Umsetzungen waren beide korrekt; die API-Wende löste er
selbst über den Obsolet-Hinweis, das Timing fand die Web-Recherche.
**Ursache:** Claude riet aus dem Gedächtnis, statt die Version zu
prüfen — die `manifest.json` trug die NGO-Version, und der
Universal-Rpc-Stand lag seit dem 2026-08-28 sogar im eigenen
Knowledge-Ordner (`Unity/ngo-grundbausteine-praxis.md`). Wiederholung
des Musters vom 2026-08-28 und vom 2026-10-16/18: Fakten aus dem
Gedächtnis statt aus der besitzenden Quelle.
**Regel:** Existiert nur als offener ROADMAP-Punkt („Regel gegen
ungeprüfte Angaben über Fremdsoftware") und griff deshalb nicht — in
keiner Regel-Datei verankert.
**Stand:** offen — Gegenmittel (Isors Zuruf vom selben Tag) am
ROADMAP-Punkt ergänzt: je Projekt eine Versionsliste, die Claude beim
Session-Start gegen seinen Wissensstand hält; Zuschnitt beim nächsten
Harness-Update.

### 2026-10-30 — Tafel-Nachzug beim Sichern zweimal ausgefallen
**Was:** Die Status-Tafeln tragen im `ARTIFACT_INDEX.md` die Zusage,
bei jedem Sichern nachgezogen zu werden. Die Sicherungen am 28. und
29.10. übersprangen das; die Pathmakers-Tafel hinkte dem Stand zwei
Tage hinterher, bis Isors Tafel-Auftrag vom 30.10. es aufdeckte und
der Nachzug nachgeholt wurde (Vermerk im `ARTIFACT_INDEX.md`).
**Ursache:** Die Zusage steht nur als Vermerk im Verzeichnis, nicht in
der Doku-Pflicht — abgearbeitet wird beim Sichern aber die
Pflicht-Liste in `WORKFLOW.md`, und die kennt keinen Tafel-Punkt. Eine
Pflicht außerhalb der Pflicht-Liste fällt genau dann aus, wenn niemand
zufällig an sie denkt.
**Regel:** Existiert am falschen Ort — als Vermerk im
`ARTIFACT_INDEX.md` statt als Zeile der Doku-Pflicht in `WORKFLOW.md`.
**Stand:** behoben 2026-12-17 — der Tafel-Nachzug ist Immer-Punkt 6 der
Doku-Pflicht in `Kern/WORKFLOW.md`.

### 2026-10-31 — Dozenten-Regel in neuem Code verletzt, Review-Gate ausgefallen
**Was:** Zwei am selben Tag geschriebene Skripte (MatchSetup, der
BuildModeController-Umbau) bekamen Fehlerlogs **ohne** die
`#if UNITY_EDITOR`-Kapselung, die `Kern/CODE_GUIDELINES.md` als
Dozenten-Regel vorschreibt. Aufgefallen nicht beim Schreiben, sondern
erst, als Isors Checkup-Auftrag die zwei Log-Stile im Bestand
nebeneinanderlegte und Isor die Uni-Vorgabe benannte; die Logs wurden
am selben Tag nachgekapselt.
**Ursache:** Das Review-Gate („vor dem Coden durchgehen") wurde in den
schnellen Bau-Runden nicht aufgerufen — geschrieben wurde nach dem
Muster im Kontext statt gegen die Regel-Datei, und ausgerechnet die
Alt-Skripte, die es richtig machen, waren da noch nicht gelesen.
Dasselbe Grundmuster wie am 2026-10-28 (Fakten aus dem Gedächtnis
statt aus der besitzenden Quelle), diesmal mit einer Regel statt
eines Fakts.
**Regel:** Existiert (`CODE_GUIDELINES.md`, Debug-Ausgaben-Zeile) und
griff nicht, weil der Kontrollpunkt davor — das Review-Gate — ausfiel.
**Stand:** Verstoß am selben Tag behoben. Gegenmittel als Punkt in
`Kern/ROADMAP.md`: Review-Gate auch vor Claude-geschriebenen Stücken
(Isors Ja vom 2026-10-31).

### 2026-11-02 — TODOs im Chat statt in der Arbeitsdatei
**Was:** Claude legte die Gerüst-TODOs für das Sendegebäude zweimal
als Chat-Block vor, statt sie als TODO-Kommentare in die Arbeitsdatei
zu schreiben. Isor mahnte die Regel an („Warum ist das auf einmal
anders?"); die TODOs wurden nachgetragen, der Rest der Session lief
regelkonform.
**Ursache:** Abdrift über mehrere kleine Gerüste in Folge — bei
kleinen Stücken wirkte der Chat-Block billiger, und nichts hielt
dagegen: Die Arbeitsteilung „Chat erklärt, die TODOs führen im
Arbeits-File" lebt nur in Claudes projektübergreifendem Gedächtnis,
nicht in einer Harness-Regeldatei.
**Regel:** Existiert nur im Gedächtnis — dieselbe Bauart wie beim
Versionslisten-Vorfall vom 2026-10-28: Eine Regel ohne Regeldatei
greift unzuverlässig.
**Stand:** behoben 2026-11-02 in derselben Session; Gegenmittel
verankert 2026-11-03 — die TODO-Arbeitsteilung steht jetzt in
`Kern/WORKFLOW.md` → „Typ, Modus und Regler" (Isors Ja vom
2026-11-03).

### 2026-11-04 — Artifact-Seite ohne die Hausregeln gebaut
**Was:** Claude baute die neue Seite „Pathmakers-Projektübersicht",
ohne vorher `Kern/ARTIFACT_RULES.md` zu lesen: helles/dunkles
Doppel-Theme statt der einen Hausfarbwelt, kein Titel-Schema, kein
Tafel-Aufbau. Isors Befund: „sieht aus wie zusammengeklebter Plain
Text". Die Seite wurde in derselben Session komplett neu gebaut,
gleiche URL.
**Ursache:** Die Regeldatei existiert und ist vollständig — aber kein
Ablauf erzwingt ihr Lesen vor einem Publish. Das Review-Gate kennt nur
den Artifact-**Check** (veraltet eine bestehende Seite durch
Code-Änderung?), nicht den Bau-Fall; die Leseordnung beim
Session-Start nennt die Datei nicht.
**Regel:** Existierte vollständig (`ARTIFACT_RULES.md`), griff aber
nicht — dieselbe Lücke wie bei den TODO- und Versionslisten-Vorfällen,
nur umgekehrt: Dort fehlte die Regeldatei, hier fehlte der Zwang, sie
zu lesen.
**Stand:** behoben 2026-12-17 — die Lesepflicht steht in
`Kern/ARTIFACT_RULES.md` → „Wann geschaut wird".

### 2026-11-04 — Klickfeld-Dialoge mitten im Design-Gespräch
**Was:** Beim Ausdesignen des Ordnungssystems legte Claude Isor einen
Vier-Punkte-Entscheidungsdialog als Klickfelder vor. Isor brach den
Dialog ab und stellte klar: Design-Gespräche brauchen die volle
Information im Chat — „da zu wenig Info ist für mich". Danach lief die
Design-Runde regelkonform frei.
**Ursache:** Die Klickfeld-Regel hat eine benannte Ausnahme
(Design-Gespräche laufen frei im Chat), aber die Ausnahme lebte nur in
Claudes projektübergreifendem Gedächtnis — im Harness steht nur die
Viererpakete-Regel, die das Klickfeld-Format nahelegt.
**Regel:** Existierte nur im Gedächtnis und driftete — dieselbe Bauart
wie der TODO-Vorfall vom 2026-11-02.
**Stand:** behoben 2026-12-17 — die Design-Ausnahme steht in
`Kern/WORKFLOW.md` → „Entscheidungen in Viererpaketen".

### 2026-11-07 — Speichern-Teufel: dreimal ungespeicherte Dateien
**Was:** In der P-B4-Session lagen dreimal frisch getippte Änderungen
nur im Editor-Puffer, nicht auf der Platte — Claude las und bewertete
veraltete Stände (ClearTool-Löschung, LivesBoard-Wächter,
Monster/Spawner-Übergabe). Aufgefallen jeweils daran, dass der
Dateistand dem Gespräch widersprach.
**Ursache:** Visual Studio speichert nicht automatisch, und der
Arbeitsrhythmus „Isor tippt → Claude liest" hat keinen
Speicher-Handgriff dazwischen.
**Regel:** Gab es nicht — der Fall war unbenannt. Sofort-Gegenmittel in
der Session: Claude prüft bei Widersprüchen zuerst den Plattenstand
statt den Befund zu melden.
**Stand:** behoben 2026-11-08 — Auto-Save geprüft, gibt es im Editor
nicht; Isor bleibt bewusst bei Strg+S (`Projekte/Pathmakers_TD/LOG.md`).

### 2026-11-07 — Gerüst vor Design: TODOs für Unentschiedenes
**Was:** Claude legte den WanderRouter-Rumpf samt TODOs an, obwohl
Datenmodell und Arbeitsweise der Klasse nie gemeinsam entschieden
waren — das Design existierte nur in Claudes Kopf. Isor konnte die
TODOs nicht sinnvoll tippen („Halbwahrheiten, Puzzlestücke") und
stoppte; die Design-Runde wurde in derselben Session nachgeholt
(Projekt-DECISIONS → „2026-11-07 — Wander-Routing").
**Ursache:** Claude behandelte den Algorithmus-Anteil als „eigenen"
Teil, für den keine Design-Runde nötig schien — dabei tippt Isor seit
der Werkzeug-Politik-Präzisierung auch diesen Code und muss das Design
kennen.
**Regel:** Existierte sinngemäß (`WORKFLOW.md` → Development: „nur
Umsetzung dessen, was vorentschieden ist"), griff aber für das Innere
einer neuen Klasse nicht — dieselbe Bauart wie die
Gedächtnis-Drift-Fälle.
**Stand:** behoben 2026-12-17 — die Regel steht in `Kern/WORKFLOW.md` →
„Development".

### 2026-12-11 — SessionStart-Hook lief nicht, Rückfallebene griff
**Was:** Beim Start der Block-6-Session fehlte die Zeile
`[SessionStart-Hook]` im Kontext; `pruefen.py` wurde nach der
Rückfallebene aus `CLAUDE.md` von Hand gestartet (12 bekannte Funde,
gemeldet).
**Ursache:** Offen. Der Hook-Eintrag selbst stimmt — Prüfung 6 verglich
ihn in derselben Session gegen die Vorlage, ohne Fund. Bleiben zwei
Kandidaten: Die Desktop-App hat den Hook nicht ausgeführt, oder seine
Ausgabe hat den Kontext nicht erreicht.
**Regel:** Vorhanden und ausreichend — die Rückfallebene in `CLAUDE.md`
(Leseordnung, Punkt 5) ist genau für diesen Fall da und hat gegriffen;
das Skript lief, bevor gearbeitet wurde.
**Stand:** behoben 2026-12-17 — Python steht im Benutzer-PATH, der Hook
läuft wieder (`Kern/LOG.md`; Abschluss beim Eintrag „zehnter Ausfall").

### 2026-12-12 — SessionStart-Hook erneut nicht gelaufen (Wiederholungsfall)
**Was:** Zweiter Session-Start in Folge ohne `[SessionStart-Hook]`-Zeile;
die Rückfallebene griff erneut (Skript von Hand gestartet, 13 Funde
gemeldet — die 12 bekannten Glossar-Hinweise plus der bekannte
Pfad-Fund).
**Ursache:** Offen, wie am 2026-12-11. Der Hook-Eintrag ist weiterhin
deckungsgleich mit der Vorlage (Prüfung 6 derselben Session: 0 Funde).
**Regel:** Rückfallebene vorhanden und greift — gearbeitet wurde erst
nach dem Lauf.
**Stand:** behoben 2026-12-17 — Python steht im Benutzer-PATH, der Hook
läuft wieder (`Kern/LOG.md`; Abschluss beim Eintrag „zehnter Ausfall").

### 2026-12-13 — SessionStart-Hook dritter Ausfall in Folge
**Was:** Dritter Session-Start nacheinander ohne
`[SessionStart-Hook]`-Zeile; die Rückfallebene griff erneut
(`pruefen.py` von Hand gestartet, über den `py`-Launcher, weil
`python` auf diesem Rechner nicht im PATH liegt; 10 Funde gemeldet —
9 bekannte Glossar-Hinweise plus der bekannte Pfad-Fund).
**Ursache:** Offen, wie an den beiden Vortagen; der Hook-Eintrag ist
weiter deckungsgleich mit der Vorlage (Prüfung 6: 0 Funde). Die
Häufung spricht für die App-Seite, nicht für den Harness.
**Regel:** Rückfallebene vorhanden und greift — gearbeitet wurde erst
nach dem Lauf.
**Stand:** behoben 2026-12-17 — Python steht im Benutzer-PATH, der Hook
läuft wieder (`Kern/LOG.md`; Abschluss beim Eintrag „zehnter Ausfall").

### 2026-12-13 — Kommentar-Regeln beim Nachtragen nicht angewandt
**Was:** Claude trug in die neuen Block-6-Dateien Summaries im
Erklärton („I am done, sort me out") und History-Zeilen mit
Arbeitsmodus und Projekt-Interna ein („Created solo in refactor
block 6"); Isor fing beides im selben Abschnitt, in zwei Anläufen.
**Ursache:** Das Review-Gate wurde übersprungen — die Guidelines
wurden vor dem Nachtragen nicht erneut gelesen, geschrieben wurde aus
dem Gedächtnis. Wiederholungsfall zum Muster vom 2026-09-13.
**Regel:** Vorhanden (`Kern/CODE_GUIDELINES.md`, „Kommentare &
Datei-Header": kein Nacherzählen, AI-Geruch), aber nicht angewandt;
für History-Zeilen war sie zudem zu grob und ist im selben Zug
geschärft worden (rein sachlich, keine Projekt-Interna,
KI-Deklaration nur auf Ansage, Bestand beim Anfassen bereinigen).
**Stand:** behoben — fünf Header korrigiert, Regel verankert
(`Kern/DECISIONS.md`, 2026-12-13); kein eigener ROADMAP-Punkt nötig.

### 2026-12-14 — SessionStart-Hook vierter Ausfall in Folge
**Was:** Vierter Session-Start nacheinander ohne
`[SessionStart-Hook]`-Zeile; die Rückfallebene griff erneut
(`pruefen.py` von Hand über den `py`-Launcher gestartet, 7 Funde
gemeldet — 5 bekannte Glossar-Hinweise und 2 Pfad-Funde; der zweite
Pfad-Fund war neu, lag im Auftrags-Abschnitt von `PLAN.md` und hat
sich mit dessen Überschreiben beim Session-Ende erledigt).
**Ursache:** Offen, wie an den drei Vortagen; der Hook-Eintrag ist
weiter deckungsgleich mit der Vorlage (Prüfung 6: 0 Funde). Die
Häufung spricht weiter für die App-Seite.
**Regel:** Rückfallebene vorhanden und greift — gearbeitet wurde erst
nach dem Lauf.
**Stand:** behoben 2026-12-17 — Python steht im Benutzer-PATH, der Hook
läuft wieder (`Kern/LOG.md`; Abschluss beim Eintrag „zehnter Ausfall").

### 2026-12-15 — SessionStart-Hook fünfter Ausfall in Folge
**Was:** Fünfter Session-Start nacheinander ohne
`[SessionStart-Hook]`-Zeile; die Rückfallebene griff erneut. Der
erste Handstart über `python` scheiterte am Store-Alias, der
`py`-Launcher lief (14 Funde gemeldet: 13 bekannte Glossar-Hinweise
und der bekannte Pfad-Fund `ARTIFACT_INDEX.md:971`).
**Ursache:** Offen, wie an den Vortagen; der Hook-Eintrag ist weiter
deckungsgleich mit der Vorlage (Prüfung 6: 0 Funde).
**Regel:** Rückfallebene vorhanden und greift — gearbeitet wurde
erst nach dem Lauf.
**Stand:** behoben 2026-12-17 — Python steht im Benutzer-PATH, der Hook
läuft wieder (`Kern/LOG.md`; Abschluss beim Eintrag „zehnter Ausfall").

### 2026-12-16 — SessionStart-Hook sechster Ausfall in Folge
**Was:** Sechster Session-Start nacheinander ohne
`[SessionStart-Hook]`-Zeile; die Rückfallebene griff erneut. Der
Handstart über `python` scheiterte wieder am Store-Alias, der
`py`-Launcher lief (14 Funde gemeldet: 13 bekannte Glossar-Hinweise
und der bekannte Pfad-Fund `ARTIFACT_INDEX.md:971`).
**Ursache:** Offen, wie an den Vortagen; der Hook-Eintrag ist weiter
deckungsgleich mit der Vorlage (Prüfung 6: 0 Funde).
**Regel:** Rückfallebene vorhanden und greift — gearbeitet wurde
erst nach dem Lauf.
**Stand:** behoben 2026-12-17 — Python steht im Benutzer-PATH, der Hook
läuft wieder (`Kern/LOG.md`; Abschluss beim Eintrag „zehnter Ausfall").

### 2026-12-16 — SessionStart-Hook siebter Ausfall in Folge (zweite Session des Tages)
**Was:** Siebter Session-Start nacheinander ohne
`[SessionStart-Hook]`-Zeile; die Rückfallebene griff erneut. Der
Handstart über `python` scheiterte wieder am Store-Alias, der
`py`-Launcher lief (5 Funde gemeldet: 4 bekannte Glossar-Hinweise und
der bekannte Pfad-Fund `ARTIFACT_INDEX.md:971`).
**Ursache:** Offen, wie an den Vortagen; der Hook-Eintrag ist weiter
deckungsgleich mit der Vorlage (Prüfung 6: 0 Funde). Der Store-Alias
(`python` bricht mit Exit 49 ab) bleibt der beste Kandidat.
**Regel:** Rückfallebene vorhanden und greift — gearbeitet wurde
erst nach dem Lauf.
**Stand:** behoben 2026-12-17 — Python steht im Benutzer-PATH, der Hook
läuft wieder (`Kern/LOG.md`; Abschluss beim Eintrag „zehnter Ausfall").

### 2026-12-16 — SessionStart-Hook achter Ausfall in Folge (dritte Session des Tages)
**Was:** Achter Session-Start nacheinander ohne
`[SessionStart-Hook]`-Zeile; die Rückfallebene griff erneut. Der
Handstart über `python` scheiterte wieder am Store-Alias, der
`py`-Launcher lief (16 Funde gemeldet: 1 neues Zahlwort
`GDD.md:202`, 14 bekannte Glossar-Hinweise und der bekannte
Pfad-Fund `ARTIFACT_INDEX.md:971`).
**Ursache:** Offen, wie an den Vortagen; der Hook-Eintrag ist weiter
deckungsgleich mit der Vorlage (Prüfung 6: 0 Funde). Der Store-Alias
(`python` bricht mit Exit 49 ab) bleibt der beste Kandidat.
**Regel:** Rückfallebene vorhanden und greift — gearbeitet wurde
erst nach dem Lauf.
**Stand:** behoben 2026-12-17 — Python steht im Benutzer-PATH, der Hook
läuft wieder (`Kern/LOG.md`; Abschluss beim Eintrag „zehnter Ausfall").

### 2026-12-16 — SessionStart-Hook neunter Ausfall, dazu fehlendes pywin32
**Was:** Vierter Session-Start des Tages ohne
`[SessionStart-Hook]`-Zeile; die Rückfallebene griff (Handstart über
`py`, 16 Funde wie in der Session davor). Neu: Auf dem Rechner läuft
ein Python 3.14 (`py -0p` kennt nur diese eine Installation), das
nicht im PATH steht, und ihm fehlte pywin32. Dadurch brach
`abgabe_bauen.py` beim GDD-Neubau im Titelteil-Modus ab, bevor es
etwas schrieb; nach `py -m pip install pywin32` (Isor) lief der Bau
durch.
**Ursache:** Wahrscheinlich eine Python-Neuinstallation ohne
PATH-Eintrag und ohne die alten Pakete. Das erklärt den stillen
Hook-Abbruch besser als der Store-Alias allein: Der Hook ruft
`python` auf, und das gibt es auf diesem Rechner nur als Alias.
**Regel:** Rückfallebene greift; für die Werkzeug-Voraussetzungen
(pywin32 für den Titelteil-Modus) gibt es keine Prüfung vor dem
Lauf, der Ausfall zeigte sich erst beim Bauen.
**Stand:** behoben 2026-12-17 — Python steht im Benutzer-PATH, der Hook
läuft wieder (`Kern/LOG.md`; Abschluss beim Eintrag „zehnter Ausfall");
pywin32 wird in `abgabe_bauen.py` vor dem Bau abgefragt.

### 2026-12-17 — Word-Automation hängt, Datei danach blockiert
**Was:** Beim Nachbearbeiten der englischen GDD-docx per pywin32 brach
ein Skript mit Ausnahme ab, ohne Word zu schließen. Der unsichtbare
Word-Prozess hielt die Datei samt Sperrdatei; der nächste Lauf blieb
beim Öffnen an einem unsichtbaren Dialog hängen. Nach dem harten
Beenden hing jedes weitere Öffnen genau dieser Datei, auch nach einem
Neubau unter demselben Pfad. Abhilfe: Kopie unter anderem Namen
bearbeiten und zurückkopieren; Sperrdatei und defekte Fassung nach
`99_Archiv\_Zu_Loeschen`.
**Ursache:** Word-Skripte ohne `try/finally` um `Close()` und
`Quit()`, dazu harte Kills; Word merkt sich den Absturz für den Pfad.
**Regel:** keine — es gab keine Vorgabe für Word-Skripte.
**Stand:** behoben am 2026-12-17 — die Gegenmittel stehen als Regel
in `Uni/DOCX_RULES.md` → „Werkzeuge" und sind in `abgabe_bauen.py`
umgesetzt (`Kern/LOG.md`).

### 2026-12-17 — SessionStart-Hook zehnter Ausfall in Folge
**Was:** Session-Start ohne `[SessionStart-Hook]`-Zeile; der Handstart
über `python` scheiterte am Store-Alias, über `py` lief er (16 Funde).
**Ursache:** wie beim neunten Fall: `python` steht nicht im PATH.
**Regel:** Rückfallebene greift.
**Stand:** behoben am 2026-12-17 — Python steht seit dieser Session im
Benutzer-PATH (`Kern/LOG.md`). Bestätigt noch am selben Abend: Beim
Fortsetzen der Session lief der Hook und meldete sich mit
`[SessionStart-Hook]`. Damit sind auch die neun Einträge davor
erledigt.

### 2026-12-17 — Typ und Modus nicht erfragt, dritter Fall
**Was:** Die Session begann mit Isors offener Frage, was heute geht.
Claude meldete den Prüflauf und schlug Aufgaben vor, fragte aber weder
Typ noch Modus. Der Typ kam erst beim Sichern zur Sprache.
**Ursache:** Wie bei den Vorfällen vom 2026-08-23 und 2026-09-06: Die
Frage hängt an keinem Schritt, der sie erzwingt.
**Regel:** Vorhanden (`Kern/WORKFLOW.md` → „Typ, Modus und Regler"),
übergangen.
**Stand:** offen — das Gegenmittel wird in den ROADMAP-Punkten „Die
Handgriffe vor Punkt 4 in `CLAUDE.md` nennen", „Bei ausbleibender
Antwort auf Typ und Modus einmal nachfassen" und Paket B gebaut
(`Kern/ROADMAP.md`).

### 2026-12-19 — Typ und Modus nicht erfragt, Wiederholungsfall
**Was:** Isor stieg mit der Planungsfrage zur Alpha ein. Claude las den
Stand und legte einen Plan vor, fragte aber weder Typ noch Modus. Es
fiel erst beim Sichern auf.
**Ursache:** Wie am 2026-12-17: Die Frage hängt an keinem Schritt, der
sie erzwingt, und eine inhaltliche Einstiegsfrage verdrängt sie.
**Regel:** Vorhanden (`Kern/WORKFLOW.md` → „Typ, Modus und Regler"),
übergangen.
**Stand:** offen — dieselben ROADMAP-Punkte wie beim Vorfall vom
2026-12-17 (`Kern/ROADMAP.md`).

### 2026-12-21 — Typ und Modus nicht erfragt, Wiederholungsfall
**Was:** Isor stieg mit der Ferienplanung ein, die Session lief über
Spar-Regel, Stream-Grafik und Statistik bis in die Nacht. Typ und Modus
wurden nie erfragt; beim Sichern war Isor schon schlafen, der Typ ist
als Brainstorm/Design **angenommen**, nicht bestätigt.
**Wiederholung:** 2026-12-19, 2026-12-17, 2026-09-06, 2026-08-23.
**Ursache:** Wie zuvor: Die Frage hängt an keinem Schritt, der sie
erzwingt.
**Regel:** Vorhanden (`Kern/WORKFLOW.md` → „Typ, Modus und Regler"),
übergangen.
**Stand:** offen — dieselben ROADMAP-Punkte wie am 2026-12-17
(`Kern/ROADMAP.md`). Nach der Wiederholungs-Regel vom selben Tag darf
das Gegenmittel kein weiterer Regeltext sein; die Punkte dort zielen
auf einen festen Schritt, das passt.

### 2026-12-21 — Befund an verkleinertem Bild abgelesen
**Was:** Beim Prüfen der Abzeichen las Claude die Ziffernfarbe an einer
verkleinerten Übersicht ab und meldete sie falsch. Isor korrigierte.
Am selben Tag zwei weitere unbelegte Aussagen: der Wochentag (Sonntag
statt Montag gerechnet) und „WebM baut ChatGPT nicht" (es ging).
**Ursache:** Aussage aus einer Quelle, die sie nicht trägt: zu kleines
Bild, Kopfrechnen statt Kalender, Annahme statt Versuch.
**Regel:** Vorhanden (Gedächtnis-Notiz „Visualisieren: erst Quelle
lesen"; ROADMAP-Punkt „Datei-Befunde nur aus der Originalquelle").
**Stand:** offen — gehört zu dem genannten ROADMAP-Punkt
(`Kern/ROADMAP.md`). Als Prüfung nicht fassbar, bleibt Urteilsfrage
fürs Harness-Update.

### 2026-12-22 — Commit als Befehl statt als Datei geliefert
**Was:** Für das neue Repo Streamwerk gab Claude die Commits dreimal
als `git commit`-Befehle zum Ausführen in den Chat, statt als Datei
zum Kopieren. Isor führte sie aus; ein Platzhalter „ADRESSE" im
Remote-Befehl landete dabei wörtlich im Repo und musste korrigiert
werden.
**Ursache:** Die Lieferform steht nur im Ablauf von `/harness:ende`
(`Kern/WORKFLOW.md` → „Session-Ende"). Mitten in der Arbeit, in einem
Repo ohne Harness-Schicht, griff sie nicht.
**Regel:** Vorhanden (`Kern/WORKFLOW.md` → „Session-Ende").
**Stand:** offen — Gegenmittel als Punkt in der ROADMAP
(`Kern/ROADMAP.md`, „Commit-Vorschlag auch mitten in der Arbeit nur als
Datei"), Isors Ja vom 2026-12-23.

### 2026-12-23 — Doku eines Abends durch einen Gegen-Commit entfernt
**Was:** Im Harness-Repo trug der Commit von 18:09 Titel und Text des
Streamwerk-Commits („Update V 0.0005"), enthielt aber die richtige
Abend-Doku (sieben Dateien, +162 Zeilen). Zwei Minuten später folgte
„Update V 0.0131" mit dem richtigen Text und genau dem umgekehrten
Inhalt; der Stand danach war zeilengleich mit 0.0130. Die nächste
Session fand in `PLAN.md` einen überholten Auftrag („Schritt 1
beginnen"), obwohl die Schritte 1, 2 und 4 im Code schon standen.
Bemerkt wurde es nur, weil Code und Plan nicht zusammenpassten. Auf
Isors Ja wurden die sieben Dateien aus dem Commit von 18:09
zurückgeholt.
**Ursache:** Wie der zweite Commit in GitHub Desktop entstand, ist
nicht geklärt. Auf der Harness-Seite: Der Prüflauf beim Session-Start
sieht nur den Arbeitsstand, nicht die Geschichte. Ein Stand, der in
sich stimmig, aber einen Abend alt ist, besteht jede Prüfung.
**Regel:** Fehlt. **Gegenmittel:** `pruefen.py` meldet beim
Session-Start, wenn der letzte Commit den vorletzten genau aufhebt.
**Stand:** offen — Gegenmittel als Punkt in der ROADMAP
(`Kern/ROADMAP.md`, „Prüflauf meldet einen Gegen-Commit"), Isors Ja vom
2026-12-23.

### 2026-12-23 — Abschnittswechsel ohne den Wechsel-Ablauf
**Was:** Nach einer Design-Runde zu Streamwerk antwortete Isor auf fünf
offene Punkte mit „mach mal so, wie du denkst". Claude entschied, baute
und stellte den Session-Titel auf Development um, ohne den Ablauf von
`/harness:wechsel`: kein volles Sichern, Modus und Regler nicht neu
gefragt. Vor dem Bauen geschrieben war nur der Eintrag in den DECISIONS
der Schicht. Die Doku-Fragen kamen erst beim `/harness:ende`.
**Ursache:** Der Wechsel ist ein Befehl, den Isor anstößt. Ein Zuruf
mitten im Gespräch, der aus Entwerfen Bauen macht, löst ihn nicht aus,
und der volle Ablauf ist für einen solchen Zuruf schwer.
**Regel:** Vorhanden (`Kern/WORKFLOW.md` → „Wechsel des Abschnitts" und
„Ablauf von `/harness:wechsel`"), aber nicht ausgelöst.
**Stand:** offen — kein Gegenmittel benannt; Beleg für das
Harness-Update im März 2027.

### 2026-12-23 — Ganze Dateien ungewollt in den Kontext gelesen

**Was:** In der vierten Session des Tages gab ein Sammelbefehl die
`.gitignore` von Streamwerk ganz aus, wie schon in den zwei Sessions
davor (`Kern/VERBRAUCH.md`, Zeilen vom 2026-12-23). Später am Abend
kamen Kopf und Ende von `Kern/VERBRAUCH.md` mit ihren langen Zeilen
ungekürzt dazu.
**Ursache:** Ausgaben in Sammelbefehlen ohne Begrenzung, bei Dateien,
deren Länge Claude nicht kannte.
**Regel:** Vorhanden (`CLAUDE.md` → „Sparsam arbeiten", „Gezielt
lesen"), aber nicht gegriffen. Wiederholungsfall der Sache nach; ein
früherer Eintrag hier fehlt, die Vorfälle standen nur in der Messreihe.
**Stand:** offen — kein Gegenmittel benannt; als Regeltext wäre es
wirkungslos, ein Urteilsfall für das Harness-Update im März 2027.

### 2026-12-23 — Abschnittswechsel ohne den Wechsel-Ablauf, Wiederholungsfall

**Was:** In der fünften Session des Tages (Typ Development) liefen
drei Design-Runden zu Streamwerk im Chat: Start-Reihenfolge,
OBS-Fernsteuerung Stufe 1, Stufe 2 mit der neuen Übersicht. Claude
nannte `/harness:wechsel design` einmal, Isor tippte ihn nicht, und es
ging weiter. Titel und Typ blieben auf Development, Modus und Regler
wurden nicht neu gefragt. Die Entscheidungen standen jeweils vor dem
Bauen in den DECISIONS der Schicht, LOG und ROADMAP schrieb Claude
laufend außerhalb eines Befehls.
**Ursache:** Dieselbe wie beim ersten Fall: Ein Zuruf mitten im
Gespräch macht aus Bauen Entwerfen und zurück, der volle
Wechsel-Ablauf ist dafür zu schwer und wird übergangen.
**Regel:** Vorhanden (`Kern/WORKFLOW.md` → „Wechsel des Abschnitts"),
nicht ausgelöst.
**Wiederholung:** 2026-12-23, „Abschnittswechsel ohne den
Wechsel-Ablauf".
**Stand:** offen — Gegenmittel als Aufgabe in `Kern/ROADMAP.md` →
„Kurzer Wechsel für den Zuruf im Gespräch".

### 2026-12-23 — Unbegrenzte Ausgaben in Sammelbefehlen, Wiederholungsfall

**Was:** In der fünften Session des Tages dreimal. Eine Dateisuche
über den Streamwerk-Ordner gab 100 Zeilen aus `app\` und `bin\` aus.
Eine Abfrage der OBS-Szenensammlung gab die Adressen aller
Browser-Quellen aus, darunter die Adresse der Twitch-Alertbox samt
ihrem Schlüssel; er steht damit im Verlauf dieser Session, geschrieben
wurde er nirgends. Beim Ende-Schritt kamen Kopf und Ende von
`Kern/VERBRAUCH.md` erneut mit ihren langen Zeilen ungekürzt.
**Ursache:** Wie beim ersten Fall: Ausgabe ohne Begrenzung bei
Beständen, deren Größe und Inhalt Claude nicht kannte.
**Regel:** Vorhanden (`CLAUDE.md` → „Sparsam arbeiten", „Gezielt
lesen"), nicht gegriffen.
**Wiederholung:** 2026-12-23, „Ganze Dateien ungewollt in den Kontext
gelesen".
**Stand:** offen — für die Messreihe Gegenmittel als Aufgabe in
`Kern/ROADMAP.md` → „Verbrauchszeile per Werkzeug anhängen". Für
Dateisuche und fremde Einstellungsdateien lässt sich der Fehler nicht
als Prüfung oder fester Schritt fassen: Urteilsfrage für das
Harness-Update im März 2027.

### 2026-12-23 — Lange Zeilen von VERBRAUCH.md erneut gelesen, Wiederholungsfall

**Was:** In der sechsten Session des Tages, beim Sichern vor dem
Wechsel auf Development. Für das Gegenlesen der Glossar-Kurzform
„Verbrauchs-Messreihe" gab ein Sammelbefehl Kopf und Ende von
`Kern/VERBRAUCH.md` aus, darunter die Tabellenzeilen in voller Länge,
einige doppelt.
**Ursache:** Gebraucht wurden nur die Ownership- und die Format-Zeile.
Die Ausgabe war nach Zeilen begrenzt, nicht nach Zeichen, und bei
dieser Datei sind die Zeilen das Lange.
**Regel:** Vorhanden (`CLAUDE.md` → „Sparsam arbeiten", „Gezielt
lesen"), nicht gegriffen. Die offene Aufgabe „Verbrauchszeile per
Werkzeug anhängen" hätte diesen Fall nicht verhindert: Sie deckt das
Anhängen, nicht das Gegenlesen.
**Wiederholung:** 2026-12-23, „Unbegrenzte Ausgaben in Sammelbefehlen,
Wiederholungsfall".
**Stand:** offen — Gegenmittel als Aufgabe in `Kern/ROADMAP.md` →
„Glossar-Gegenlesen per Werkzeug".

### 2026-12-23 — Zuschauer-Name in Vorlagen-Bildern auf der Platte

**Was:** Für die Weihnachtsversion erzeugte Claude vier Bildschirmfotos
der laufenden Streamwerk-Seiten als Vorlage für ChatGPT. Der Ticker
zeigte den Namen des letzten Followers, er stand damit in vier Dateien
im Datenbaum. Bemerkt beim Sichten des ersten Bildes, wenige Minuten
später in allen vier übermalt und am Bild geprüft. Weitergegeben wurde
keines mit Namen.
**Ursache:** Die Fotos kamen von der Zentrale auf dem Hauptport mit
echten Daten. Dass ein Foto der Anzeige die Anzeige zur Datei macht,
war beim Auslösen nicht bedacht.
**Regel:** Vorhanden (`Projekte/Streamwerk/LEITPLANKEN.md` → „Keine
Namen auf der Platte"). Sie nennt Stream-Dateien, Protokoll und
Einstellungen, Bildschirmfotos nennt sie nicht.
**Stand:** behoben 2026-12-23 — die vier Bilder unter
`06_Stream\Grafik\Vorlagen\` (`Kern/PFADE.md` → `DATENBAUM`) tragen
keinen Namen. Gegenmittel als Aufgabe in
`Projekte/Streamwerk/ROADMAP.md` → „Vorlagen-Fotos nur mit Testdaten".

### 2026-12-23 — Aussagen über Bestand und Fremdwerkzeug ungeprüft, Wiederholungsfall

**Was:** Zwei Aussagen an Isor stimmten nicht. „`hud.css` hat keine
Farbvariablen": Die Suche traf nur Zeilenanfänge, die Datei führt vier
Variablen in einer Zeile. „ChatGPT liefert kein 16:9, die Rahmen sitzen
einige Pixel daneben": Gemessen waren es 16:9 und 0 bis 1 Pixel. Auf
der zweiten Aussage ruhte Claudes Einwand gegen Isors Weg. Beide hat
Claude später selbst berichtigt, die zweite durch Messung.
**Ursache:** Null Treffer einer engen Suche wurden als „gibt es nicht"
gemeldet, und eine Vorhersage über ein Fremdwerkzeug wurde als Befund
formuliert, bevor ein Ergebnis vorlag.
**Regel:** Vorhanden als Gegenmittel des ersten Falls (erst nachsehen,
sonst die Unsicherheit benennen), nicht gegriffen.
**Wiederholung:** 2026-08-28, „Versionsabhängige Unity-Angaben aus dem
Gedächtnis behauptet".
**Stand:** offen — als Prüfung oder fester Schritt lässt sich der
Fehler nicht fassen: Urteilsfrage für das Harness-Update im März 2027.

### 2026-12-23 — Bild-Auftrag ohne Optionen-Runde geschrieben

**Was:** Den Auftrag 22 (HUD, Weihnachtsversion) schrieb Claude, ohne
vorher mit Isor zu klären, wo Schmuck sitzen darf, und hielt ChatGPT
darin eng („keine Lichterkette", „weniger ist besser"). Das Ergebnis
war Isor zu schlicht, ein Lauf war umsonst. Isor steuerte mit einem
eigenen Satz nach; die Optionen-Runde kam erst danach.
**Ursache:** Die Abfolge „erst Optionen mit Für und Wider, Isor wählt,
dann einmal erzeugen" steht nur in Claudes Gedächtnis-Notizen.
**Regel:** Fehlt im Harness. `Kern/ART_RULES.md` kennt *Entscheiden vor
Bauen* für den Bau per Skript; für den Typ „Gemaltes", bei dem ein
Auftrag an ein Bildwerkzeug entsteht, steht dort nichts dazu.
**Stand:** offen — Gegenmittel als Aufgabe in `Kern/ROADMAP.md` →
„Optionen-Runde für Bild-Aufträge in die ART_RULES".

### 2026-12-24 — Zuschauer-Name erneut in Seitenfotos, Wiederholungsfall

**Was:** Beim Bau der Weihnachtsversion fotografierte Claude die
laufenden Streamwerk-Seiten mehrfach vom Hauptport, um Ebene, Schalter
und Bewegung zu prüfen. Der Ticker zeigte den Namen des letzten
Followers, er stand damit in Fotos im flüchtigen Arbeitsordner der
Session. Bemerkt am ersten Sammelbild, danach in jedem Foto direkt
nach der Aufnahme übermalt oder das Foto nach der Messung entfernt. An
Isor ging kein Bild mit Namen, im Datenbaum und in den Repos liegt
keines.
**Ursache:** Dieselbe wie am Vortag: Fotos von der Zentrale mit echten
Daten. Das Gegenmittel von dort war eine Aufgabe und noch nicht gebaut.
**Regel:** Vorhanden (`Projekte/Streamwerk/LEITPLANKEN.md` → „Keine
Namen auf der Platte"), nicht gegriffen.
**Wiederholung:** 2026-12-23, „Zuschauer-Name in Vorlagen-Bildern auf
der Platte".
**Stand:** offen — Gegenmittel als Aufgabe in
`Projekte/Streamwerk/ROADMAP.md` → „Seitenfotos per Werkzeug mit
Testdaten". Die Aufgabe „Vorlagen-Fotos nur mit Testdaten" geht darin
auf.

### 2026-12-24 — Abnahmebild am verkleinerten Bild geprüft, Wiederholungsfall

**Was:** Die Schmuck-Ebene ging dreimal mit „am Bild geprüft" an Isor,
und dreimal fand er einen Fehler, den Claude nicht gesehen hatte:
Flecken (fehlender Lichtschein, Loch im Hut), abgeschnittener Schnee
am Quest-Feld, gelbe Strichreste unter dem Schnee. Ein viertes Mal
fand der Prüf-Agent ein links abgeschnittenes Geschenk. Alle vier
betrafen Stellen von wenigen Pixeln.
**Ursache:** Geprüft wurde zuerst am auf zwei Drittel verkleinerten
Gesamtbild und an wenigen selbst gewählten Ausschnitten. Die Stellen,
an denen Schmuck auf einem Rahmen oder einem lebenden Feld liegt,
waren nicht alle darunter.
**Regel:** Vorhanden (Gedächtnis-Notiz „Visualisieren: erst Quelle
lesen"; `Kern/ROADMAP.md` → „Datei-Befunde nur aus der
Originalquelle"), nicht gegriffen.
**Wiederholung:** 2026-12-21, „Befund an verkleinertem Bild abgelesen".
**Stand:** offen — Gegenmittel als Aufgabe in
`Projekte/Streamwerk/ROADMAP.md` → „Prüfblatt des Generators in voller
Größe".

### 2026-12-24 — Uhrzeiten in LOG und PLAN geschätzt statt abgelesen

**Was:** Die Session der Nacht zum 2026-12-24 schrieb Uhrzeiten in
`PLAN.md` („überschrieben gegen 01:40") und in
`Projekte/Streamwerk/LOG.md` (01:00, 01:05, 01:20). Beim Start der
Folgesession zeigte die Rechneruhr 00:49, und `PLAN.md` trug als
Änderungszeit 00:31. Die notierten Zeiten liegen rund eine Stunde vor
der Uhr.
**Ursache:** Die Zeiten wurden nicht von der Rechneruhr gelesen.
Claudes Vermutung, nicht belegt: aus der Weltzeit mit einer Stunde zu
viel umgerechnet.
**Regel:** Vorhanden (`WORKFLOW.md`, Ablauf von `/harness:sichern`,
„Nur Belegtes": keine Zahl, die nicht gemessen wurde), nicht
gegriffen.
**Stand:** offen — die Einträge stehen unverändert. Die Folgesession
schreibt Uhrzeiten mit dem Zusatz „nach der Rechneruhr". Ein
Gegenmittel ist nicht entschieden.

### 2026-12-24 — Prüfaufruf an die Probe hätte Isors Einstellungen überschrieben

**Was:** Beim Proben auf Port 5511 schickte Claude in einem
Sammelaufruf ein leeres Paket an die Einstellungs-Adresse der Probe.
Die Probe teilt sich `settings.local.json` mit Isors Hauptprogramm; das
leere Paket hätte alle Alert-Regeln und den Look auf Standard gesetzt.
Die Rechteprüfung der App lehnte den Aufruf ab, bevor etwas lief. Die
Datei blieb bytegleich.
**Ursache:** Ein Rest aus einem verworfenen Prüfschritt blieb im
Aufruf stehen. Dahinter: Die Probe schreibt in dieselbe Datei wie das
Hauptprogramm, ein Fehler in einem Prüfaufruf trifft damit echte
Daten.
**Regel:** Fehlt. `Projekte/Streamwerk/LEITPLANKEN.md` verlangt in der
Fertig-Linie nur, Isors laufendes Fenster nicht zu berühren, nicht
seine Dateien.
**Stand:** behoben am 2026-12-24 — eine Probe auf einem Nebenport
schreibt seither jede Datei unter eigenem Namen
(`<name>.<port>.local.json`, `JsonStore.cs` im Streamwerk-Repo).
Geprüft: Nach fünf Speicherungen aus dem Fenster der Probe war
`settings.local.json` bytegleich. Die Regel in `LEITPLANKEN.md` fehlt
weiter.

### 2026-12-24 — Nacht-Auftrag stand sieben Stunden still

**Was:** Isor gab gegen 01:55 den Auftrag, Streamwerk über Nacht
allein auf „Version 3.0" zu bringen, und ging schlafen. Ein Befehl von
Claude (Probe-Dateien löschen, Probe neu bauen und starten) ging um
02:31 nach der Rechneruhr hinaus und kam um 09:43 zurück. Dazwischen lief nichts. Von rund neun
Stunden blieben zwei. Die Prüfrunden des Agenten-Teams und der innere
Umbau fielen dadurch aus; Isor fand am Morgen einen Zwischenstand
statt des versprochenen Ergebnisses.
**Ursache:** Nicht belegt. Claudes erste Vermutung (Ruhezustand) war
falsch: Isor sagt, der Rechner lief durch. Belegt ist: Der Befehl hat
erst um 09:43 zu arbeiten begonnen (die gebauten Dateien tragen diese
Zeit), er hat also sieben Stunden gewartet, nicht gearbeitet. Im selben
Befehl stand das Löschen von drei Probe-Dateien
(`*.5511.local.json`). Am wahrscheinlichsten hat das Löschen eine
Rückfrage der App ausgelöst, die bis zu Isors Rückkehr offen stand.
Claude hatte zugesagt, dass nichts eine Freigabe braucht.
**Regel:** Fehlt. Kein Dokument sagt, was vor einem unbeaufsichtigten
Lauf zu prüfen ist und was in ihm nicht vorkommen darf.
**Stand:** offen — Vorschlag, nicht entschieden: In einem Lauf ohne
Isor löscht, verschiebt und überschreibt Claude nichts außerhalb des
Scratchpads; jeder Befehl, der fragen könnte, wird vorher einmal im
Beisein von Isor ausgeführt. Dazu schreibt Claude alle 30 Minuten eine
Zeile mit Uhrzeit in seine Notizen, damit ein Stillstand am Morgen
sofort sichtbar ist.

### 2026-12-26 — Teams-Lauf stand über Nacht still, Wiederholungsfall

**Was:** Im Lauf der Agenten-Teams an Streamwerk ging um 22:14 ein
Befehl des Prüfers hinaus und kam um 05:39 zurück. Dazwischen lief
nichts. Zwei kürzere Stillstände (38 und 19 Minuten) gab es am selben
Abend. Am nächsten Morgen wartete ein Befehl von Claude selbst von etwa
05:50 bis 11:30: ein Skript, das vier Harness-Dokumente beschrieb. Baustein 3
war seit 06:29 fertig, der nächste begann deshalb fünf Stunden zu spät.
**Ursache:** Die drei Befehle der Agenten beendeten eine Probe-Zentrale
mit `taskkill`, alle vier liefen am Ende fehlerfrei durch. Sie haben also
gewartet. Dass eine Rückfrage der App offen stand, ist daraus
geschlossen und nicht beobachtet. Der Auftragstext der Agenten verlangte
genau dieses Beenden über die Prozessnummer.
**Regel:** Fehlt weiter. Der Vorschlag aus dem früheren Eintrag
(Befehlsarten vorher in Isors Beisein ausprobieren) stand in Claudes
Gedächtnis und wurde vor dem Start nicht angewendet.
**Wiederholung:** 2026-12-24 — „Nacht-Auftrag stand sieben Stunden still".
**Stand:** offen — für diesen Lauf geändert: Die Agenten starten Proben
als Hintergrundaufgabe und beenden sie mit dem Werkzeug dafür. Ein
Wächter meldet Claude, wenn 20 Minuten lang kein Agent etwas schreibt.
Claude startet erst den nächsten Baustein und schreibt danach Doku, nur
mit dem Bearbeiten-Werkzeug und nicht per Skript.
Die allgemeine Regel entscheidet Isor.

### 2026-12-27 — Isors Anliegen als Merkposten abgelegt statt beantwortet
**Was:** Isor sagte nach dem Abriss-Test, das Geisterbild müsse zum
Turm passen. Claude schrieb das als Merkposten für die Optik-Phase in
die ROADMAP und machte mit den Log-Zeilen weiter. Isor musste
nachfassen („du hast mich jetzt ignoriert"). Im selben Baustein zeigte
Claude Isor die Unity-Handgriffe am Vorschau-Prefab, bevor die
Komponente dazu geschrieben war; Isor hing an einem Schritt, der noch
nicht ausführbar war.
**Ursache:** Claude las den Satz als Randbemerkung zur Optik und nicht
als Arbeitswunsch. Bei den Handgriffen stand die Liste für später im
selben Text wie der Entwurf, ohne Trennung nach „jetzt" und „danach".
**Regel:** Fehlt. Ein Gegenmittel ist nicht benannt; eine Prüfung oder
ein Hook fasst diesen Fehler nicht.
**Stand:** offen

### 2026-12-28 — Log-Zeile als Aufgabe an Isor gegeben
**Was:** Claude legte in der `GameClock` von Pathmakers TD ein TODO an,
das auch die `GameLog`-Zeile verlangte, und meldete sie beim Gegenlesen
als fehlend. Isor: „das ist doch deine Aufgabe, die Game Logs zu
schreiben, haben wir gesagt".
**Ursache:** Die Arbeitsteilung in `CODE_GUIDELINES.md` nennt Header,
Summaries und Kommentare, die Log-Zeilen nicht. Der Log-Check im
Review-Gate sagt nur, dass Claude ansagt, was er sieht.
**Regel:** Lückenhaft. Gegenmittel: die Log-Zeilen in den Satz zur
Arbeitsteilung aufnehmen. Gesucht per Stichwort, kein früherer Eintrag
gefunden.
**Stand:** offen — Punkt in `ROADMAP.md` (Kern), „Als Nächstes" (Isors
Ja vom 2026-12-28).

### 2026-12-28 — Empfehlung gegen einen bestehenden Beschluss, ohne ihn zu kennen, Wiederholungsfall
**Was:** In der Design-Runde zu Sieg und Niederlage empfahl Claude,
einen Verbindungsverlust als Ausscheiden zu werten. Isor stimmte zu,
der Entscheid stand schon in den DECISIONS der Schicht. Erst beim
Nachtragen eines Kommentars in `SeatState.cs` fiel der Beschluss vom
2026-10-29 auf (Platz bleibt Active, Gebiet friert ein, Rejoin
vorbereitet). Der Eintrag wurde am selben Tag korrigiert, der Punkt
ist wieder offen.
**Ursache:** Vor der Empfehlung wurde in den DECISIONS nach
„ausgeschieden" gesucht, nicht nach „Verbindungsverlust". Die Regel
„Gezielt lesen" lässt offen, wonach vor einer Empfehlung gesucht wird.
**Regel:** Fehlt. Derselbe Fehler stand schon einmal hier, damals vor
dem Coden, diesmal in einer Design-Runde. Als Gegenmittel kommt nur ein
fester Schritt in Frage: vor dem Schreiben eines DECISIONS-Eintrags die
DECISIONS der Schicht nach den Stichworten des Themas durchsuchen und
die Treffer im Eintrag nennen. Eine Prüfung in `pruefen.py` oder ein
Hook fasst den Fehler nicht, weil er vor dem Schreiben liegt.
**Wiederholung:** 2026-09-01 — „Gerüst widersprach einer bestehenden
Entscheidung".
**Stand:** offen — Punkt in `ROADMAP.md` (Kern), „Als Nächstes".

### 2026-12-28 — Editor-Puffer überschrieb Claudes Datei-Änderungen, Wiederholungsfall
**Was:** Nach dem Umstellen des Reglers auf „Claude schreibt" (gegen
17 Uhr) schrieb Claude Block für Block in `MatchReferee.cs`. Isors
Code-Editor hielt die Datei mit einem älteren Stand offen und
speicherte ihn darüber. Verloren gingen die öffentliche Konstante
`NOT_PLACED` und das Ereignis `MatchFinished` samt An- und Abmeldung.
Aufgefallen ist es zwei Blöcke später als Compiler-Fehler CS0122 in
`EndSceneController.cs` (17:27). Claude trug beides neu ein und prüfte
die anderen vier Dateien des Tages, dort fehlte nichts.
**Ursache:** Zwei Schreiber auf derselben Datei, der spätere gewinnt.
Bis zum Regler-Wechsel hatte Isor in der Datei getippt, sie blieb bei
ihm offen. Die Hinweise „Datei neu laden" standen im Chat, Isor
arbeitete über die Sprachsitzung. Die Reload-Regel in
`Kern/CODE_GUIDELINES.md` hat Claude in dieser Session nicht gelesen
(Eintrag „Review-Gate vor dem Coden ausgelassen" vom selben Tag).
**Regel:** Vorhanden seit dem 2026-12-17 (Reload-Regel bei der
Arbeitsteilung in `Kern/CODE_GUIDELINES.md`), nicht gegriffen. Ein
weiterer Regelsatz scheidet nach der Wiederholungsregel aus. Fassbar
wäre der Fehler über einen Hook, der sich nach Claudes Schreiben die
Prüfsumme der Datei merkt und meldet, wenn die Datei danach auf einen
älteren Stand zurückfällt. Die App meldet Änderungen von außen schon
als Hinweis, unterscheidet aber nicht zwischen Isors Tippen und einem
zurückgeschriebenen Altstand.
**Wiederholung:** 2026-10-07 — „VS-Puffer überschrieb Claudes
Datei-Änderungen".
**Stand:** offen — Punkt in `ROADMAP.md` (Kern), „Als Nächstes".

### 2026-12-28 — Review-Gate vor dem Coden ausgelassen, Wiederholungsfall
**Was:** In der Development-Session zu Sieg und Niederlage hat Claude
`Kern/CODE_GUIDELINES.md` nicht gelesen und das Review-Gate nicht
durchgegangen. Gebaut wurden eine Struct, ein Enum, die neue Klasse
`MatchExit` und Umbauten in vier Dateien des Unity-Repos. Ein Verstoß
gegen eine Code-Regel ist nicht belegt, gegen die Regel-Datei geprüft
hat den Code aber niemand. Aufgefallen ist es Claude beim Ende-Schritt.
**Ursache:** Die Leseordnung beim Start nennt `CODE_GUIDELINES.md`
nicht. Der Satz „Vor dem Coden: Review-Gate" steht in `WORKFLOW.md`
beim Typ Development und wurde nach der Typ-Frage nicht in einen
Handgriff übersetzt. Geschrieben wurde nach den Mustern im Bestand
(`ResourceBoard`, `LivesBoard`, `GameClock`) statt gegen die Regel-Datei.
**Regel:** Vorhanden (`WORKFLOW.md`, Typ Development), nicht
angewandt. Das Gegenmittel vom 2026-10-31 („Review-Gate auch vor
Claude-geschriebenen Stücken") ist Regeltext und hat denselben Fehler
nicht verhindert. Fassbar wäre er über einen Hook, der vor dem ersten
Schreiben in eine Code-Datei eines Projekt-Repos prüft, ob
`CODE_GUIDELINES.md` in der Session gelesen wurde.
**Wiederholung:** 2026-10-31 — „Dozenten-Regel in neuem Code verletzt,
Review-Gate ausgefallen".
**Stand:** offen — Punkt in `ROADMAP.md` (Kern), „Als Nächstes".

### 2026-12-28 — Editor-Auftrag aus einem ungeprüften Merkposten, Wiederholungsfall
**Was:** Beim Einstieg meldete Claude, der `MatchReferee` fehle in der
Szene Testarea, und gab Isor den Auftrag, ihn dort ans
GameNetwork-Objekt zu hängen. Erst rund eine Stunde später, vor dem
ersten Test, sah Claude nach: In der Testarea liegt nur `MatchSetup`,
`LivesBoard`, `ResourceBoard` und `GameClock` gibt es dort nicht. Der
Referee hätte ohne Leben-Brett nur Fehlerzeilen geschrieben. Claude
nahm den Auftrag zurück, Isor hatte ihn noch nicht ausgeführt.
**Ursache:** Der Auftrag kam aus dem ROADMAP-Merkposten der Vorsession
(„muss am GameNetwork-Objekt beider Szenen hängen"). Geprüft wurde
nur, ob das Skript in der Szene steckt, nicht, ob seine Voraussetzungen
dort vorhanden sind.
**Regel:** Vorhanden als Gegenmittel der früheren Fälle (erst
nachsehen, sonst die Unsicherheit benennen), nicht gegriffen.
**Wiederholung:** 2026-12-23 — „Aussagen über Bestand und
Fremdwerkzeug ungeprüft, Wiederholungsfall" (dort mit Verweis auf den
2026-08-28).
**Stand:** offen — als Prüfung oder fester Schritt lässt sich der
Fehler nicht fassen: Urteilsfrage für das Harness-Update im März 2027.

### 2026-12-28 — Sprach-Assistent erklärt mit Vorstellungs-Bildern
**Was:** In der Sprachsitzung erklärte der Sprach-Assistent
`NetworkSerialize` mit „Stell dir ein mehradriges Kabel … vor" und den
`MatchSnapshot` als „Foto". Beim Foto fragte Isor nach („wir machen
doch kein wirkliches Bild"). Die Hauptsession hatte das Wort „Foto"
davor selbst in den Chat geschrieben und später ein weiteres Sprachbild
benutzt („sägt an dem Ast"). Quelle für die gesprochenen Sätze ist der
Gesprächsmitschnitt, ungeprüft.
**Ursache:** Der Sprach-Assistent ist eine eigene Stimme neben der
Session und gibt deren Antworten gekürzt und in eigenen Worten weiter.
Ob er `CLAUDE.md` kennt, ist nicht belegt. Die Hauptsession sieht seine
Sätze erst im Nachhinein. Beim „Foto" hat er ein Bild der Hauptsession
übernommen.
**Regel:** `CLAUDE.md` („Zeigen statt vorstellen lassen") und
`WORKFLOW.md` gelten, haben in der Sprachsitzung nicht gegriffen. Ein
Gegenmittel ist nicht benannt: Offen ist, ob sich der Sprach-Assistent
über die Projekt-Anweisungen steuern lässt.
**Stand:** offen

### 2026-12-30 — Sprach-Assistent sagt Falsches an und ist zu schnell, Wiederholungsfall
**Was:** In der Sprachsitzung zu Pathmakers TD sagte der
Sprach-Assistent beim X-Knopf des Sende-Panels, als Kind der
`TitleBar` werde der Knopf von ihr überdeckt und sei nicht klickbar.
Das stimmt nicht, ein Kind wird über seinem Elternteil gezeichnet.
Isor hängte den Knopf deshalb zweimal um. Dazu gab der Assistent
mehrfach mehrere Werte in einem Satz an; Isor bremste dreimal
(„du bist zu schnell", „gib mir Zeit, die Aktion auszuführen").
Maße für das Panel nannte er aus eigener Rechnung, bevor die
Hauptsession geantwortet hatte. Quelle ist der Gesprächsmitschnitt,
ungeprüft.
**Ursache:** Wie am 2026-12-28: eine eigene Stimme neben der Session,
deren Sätze die Hauptsession erst im Nachhinein sieht.
**Regel:** Keine, die den Sprach-Assistenten erreicht.
**Wiederholung:** 2026-12-28 — „Sprach-Assistent erklärt mit
Vorstellungs-Bildern".
**Stand:** offen — als Prüfung oder fester Schritt lässt sich der
Fehler nicht fassen, solange offen ist, ob der Assistent die
Projekt-Anweisungen liest: Urteilsfrage für das Harness-Update im
März 2027.

### 2026-12-30 — Editor-Ansage ohne den Wert gelesen zu haben, Wiederholungsfall
**Was:** Claude sagte Isor an, die Child Alignment der
Schnellplatz-Leiste auf „Middle Center" zu stellen. Der Wert stand
schon so. Isor: „Ne, das ist im Mittelcenter schon." Die wirkliche
Ursache (Leiste 100 breit, Inhalt 368) fand Claude erst nach dem
Lesen des Prefabs.
**Ursache:** Die Ansage kam aus der Vermutung, nicht aus der Datei,
obwohl das Prefab lesbar vorlag.
**Regel:** Vorhanden als Gegenmittel der früheren Fälle (erst
nachsehen, sonst die Unsicherheit benennen), nicht gegriffen.
**Wiederholung:** 2026-12-28 — „Editor-Auftrag aus einem ungeprüften
Merkposten, Wiederholungsfall" (dort mit Verweis auf den 2026-12-23).
**Stand:** offen — als Prüfung oder fester Schritt lässt sich der
Fehler nicht fassen: Urteilsfrage für das Harness-Update im März 2027.

### 2026-12-30 — Einmal-Werkzeug brauchte zwei Anläufe und eine Reparatur
**Was:** `Tool_BuildHudSkeleton` (von Claude geschrieben) brach beim
ersten Lauf mit einer `MissingReferenceException` ab und hinterließ
ein leeres Objekt in der Szene. Der zweite Lauf baute das Gerüst,
aber alle umgezogenen Teile hatten Maßstab 0; die Schnellplätze waren
unsichtbar. Ein Reparatur-Menüpunkt behob es. Isor hat jeden Lauf
selbst ausgelöst und die Fehler per Bildschirmfoto gemeldet.
**Ursache:** Zwei Annahmen ohne Probe: dass der alte `Transform` nach
`AddComponent<RectTransform>()` weiter gilt, und dass der
Wurzel-Canvas im Prefab Maßstab 1 trägt (gespeichert ist 0). Das
Werkzeug lief ungetestet zum ersten Mal bei Isor.
**Regel:** Keine eigene. Die Werkzeug-Politik sagt, wer Werkzeuge
schreibt, nicht, wie sie vor der Übergabe geprüft werden.
**Stand:** offen — Gegenmittel nicht benannt.

### 2026-12-30 — Typ und Modus nicht erfragt, Wiederholungsfall
**Was:** Isor stieg mit „wir machen hier weiter" und einem Tagesplan
ein. Typ und Modus wurden nicht erfragt. Beim Sichern nahm Claude
Development im Lernmodus an, gestützt auf den Auftrag in der `PLAN.md`
und auf Isors Satz „ich schreibe heute".
**Wiederholung:** 2026-12-21, 2026-12-19, 2026-12-17, 2026-09-06,
2026-08-23.
**Ursache:** Wie zuvor: Die Frage hängt an keinem Schritt, der sie
erzwingt. Isors Hinweis dazu beim Ende: Die Session lief über den
Sprach-Anruf, dadurch arbeite manches nicht so sauber. Belegt ist
davon, dass der Einstieg gesprochen kam und die Antworten gekürzt
vorgelesen werden.
**Regel:** Vorhanden (`Kern/WORKFLOW.md` → „Typ, Modus und Regler"),
übergangen.
**Stand:** offen — dieselben ROADMAP-Punkte wie am 2026-12-17
(`Kern/ROADMAP.md`).

### 2026-12-30 — Mehrere Schritte auf einmal in der Sprachsitzung, Wiederholungsfall
**Was:** Zweite Sprachsitzung des Tages zu Pathmakers TD. Isor
bremste dreimal („Halt, stopp, du bist zu schnell. Wir machen Step
für Step", „Zu schnell, ich komme nicht hinterher mit dem Klicken").
Anlass waren Antworten der Hauptsession mit einer ganzen Wertetabelle
oder mehreren Handgriffen in einer Nachricht, die der Sprach-Assistent
in einem Zug vorlas. Beim Panel-Blocker sagte der Assistent außerdem
einen eigenen Umbau an (Container um Blocker und Panel), bevor die
Hauptsession geantwortet hatte. Dazu nannte Claude eine Anzeige am
EventSystem (`pointerEnter`), die es beim `InputSystemUIInputModule`
nicht gibt. Quelle ist teils der Gesprächsmitschnitt, ungeprüft.
**Ursache:** Zwei Teile. Die Hauptsession schrieb mehrschrittige
Nachrichten, obwohl bei Editor-Arbeit ein Schritt je Nachricht gilt.
Der Sprach-Assistent ist eine eigene Stimme, deren Sätze die
Hauptsession erst im Nachhinein sieht. Die falsche Anzeige kam aus
dem Gedächtnis statt aus der Probe.
**Regel:** Für die Hauptsession vorhanden (Step für Step, Block für
Block mit Go), nicht gegriffen. Für den Sprach-Assistenten keine, die
ihn erreicht.
**Wiederholung:** 2026-12-30 — „Sprach-Assistent sagt Falsches an und
ist zu schnell, Wiederholungsfall" (dort mit Verweis auf den
2026-12-28).
**Stand:** offen — als Prüfung oder fester Schritt lässt sich der
Fehler nicht fassen: Urteilsfrage für das Harness-Update im März 2027.
Ab der Mitte der Sitzung kam je Nachricht ein Handgriff, danach
bremste Isor nicht mehr.

### 2026-12-30 — Mehrere Schritte auf einmal in der Sprachsitzung, Wiederholungsfall
**Was:** Dritte Sprachsitzung des Tages zu Pathmakers TD. Isor bremste
zweimal („Boah, das war zu schnell", „Und du glaubst, ich könnte mir
das jetzt alles sofort merken und sofort machen?"). Anlass waren zwei
Unity-Handgriffe der Hauptsession, die je drei bis vier Klicks in
einer Nachricht trugen (Prefab öffnen, Wurzel wählen, Objekt ziehen,
speichern). Dazu drei Dinge der Stimme: Sie nannte einen Merkposten
„steht in der Roadmap", bevor er geschrieben war. Sie sagte „erst das
Bild" und „So kannst du dir das vorstellen", obwohl nie ein inneres
Bild verlangt werden soll. Sie beantwortete eine Design-Frage
(Basis-Prefab mit Varianten), bevor die Hauptsession dran war. Am
Rand: Typ und Modus wurden aus dem Auftrag in `PLAN.md` übernommen und
genannt, nicht erfragt, und die Klammer im Session-Titel blieb die
ganze Sitzung auf dem geerbten `zu`. Quelle für die Sätze der Stimme
ist der Gesprächsmitschnitt, ungeprüft.
**Ursache:** Die Hauptsession zählte einen Unity-Handgriff als einen
Schritt, auch wenn er aus mehreren Klicks bestand. Die Stimme ist eine
eigene Instanz, deren Sätze die Hauptsession erst im Nachhinein sieht.
**Regel:** Für die Hauptsession vorhanden (ein Handgriff je Nachricht),
zu grob gelesen. Für die Stimme keine, die sie erreicht.
**Wiederholung:** 2026-12-30 — „Mehrere Schritte auf einmal in der
Sprachsitzung, Wiederholungsfall".
**Stand:** offen — als Prüfung, Hook oder fester Befehls-Schritt lässt
sich der Fehler nicht fassen: Urteilsfrage für das Harness-Update im
März 2027. Bei den Code-Schritten mit je einem TODO in der Datei
bremste Isor nicht.

### 2026-12-30 — Aus Spielwiese-Bildern Ungefragtes abgefragt

**Was:** In der Design-Runde zeigte Isor Bildschirmfotos aus der
KI-Spielwiese, um die Kamera-Fahrt zu belegen. Claude griff daraus
weitere Elemente auf („Wave!"-Text, Schlösser an den Slots, das Feld
„Next wave to") und fragte, ob sie ins Original sollen. Isor: „Das
sind alles Sachen von der KI. Wenn Sachen reinkommen, sage ich dir
das schon." Dazu nannte Claude die gezeigten Entwürfe „aus der
Spielwiese", obwohl sie Isors eigene sind und dort nur probehalber
gebaut wurden.
**Ursache:** Ein Bild wurde als Vorlage für alles gelesen, was darauf
zu sehen ist, statt als Beleg für den einen genannten Punkt.
**Regel:** Vorhanden, zu eng gelesen: „nichts ungefragt ins Original"
(Zielbild vom 2026-12-28) deckte nach Claudes Lesart nur das
Übernehmen, nicht das Abfragen.
**Stand:** offen — die Lesart ist seit dem 2026-12-30 im
Sitzungs-Gedächtnis ergänzt, im Harness steht dazu nichts Neues.

### 2026-12-31 — Mehrere Schritte auf einmal in der Sprachsitzung, Wiederholungsfall

**Was:** In der Namensrunde am HUD stand Isor noch bei vier
Umbenennungen, als Claude eine Liste mit elf Namen und einem
Löschvorschlag nachschob. Isor: „wir gehen grad zu schnell durch,
bitte." Kurz danach kam ein Apply-Weg über das Kontextmenü samt
Warnung vor „Apply All"; Isor: „jetzt bin ich 'n bisschen
überfordert."
**Ursache:** „Alle hier durchgehen einmal" wurde als Wunsch nach der
ganzen Liste gelesen, statt das laufende Viererpaket abzuschließen.
**Regel:** Vorhanden, nicht gegriffen: „Entscheidungen in
Viererpaketen", nie zwei Pakete auf einmal (`WORKFLOW.md`).
**Wiederholung:** 2026-12-30 — „Mehrere Schritte auf einmal in der
Sprachsitzung, Wiederholungsfall"
**Stand:** offen — als Prüfung, Hook oder fester Befehls-Schritt lässt
sich der Fehler nicht fassen: Urteilsfrage für das Harness-Update im
März 2027. Ein Handgriff je Nachricht trug beim Basis-Prefab danach
ohne Bremse.

### 2026-12-31 — Sprach-Assistent rät am Code vorbei, Wiederholungsfall

**Was:** In der Sprachsitzung zum Umbau vor der Mine beantwortete der
Sprach-Assistent zwei Code-Fragen, ohne die Klasse gelesen zu haben.
`OwnRigId` sollte mit `private set` einmal beim Start gefüllt werden,
obwohl die Platzliste dort beim Host noch leer ist. Für `Instance`
schlug er einen Schutz mit `Destroy` in `Awake` vor, der hier nicht
gebraucht wird. Isor: „könntest du einfach diese Klasse angucken und
mir darauf die Antwort geben und nicht vermuten?" Beides berichtigte
die Hauptsession, bevor es im Code stand. Quelle für die Sätze des
Assistenten ist der Gesprächsmitschnitt, ungeprüft.
**Ursache:** Wie am 2026-12-28 und 2026-12-30: eine eigene Stimme
neben der Session, die schneller antwortet, als nachgesehen wird.
**Regel:** Keine, die den Sprach-Assistenten erreicht.
**Wiederholung:** 2026-12-30 — „Sprach-Assistent sagt Falsches an und
ist zu schnell, Wiederholungsfall"
**Stand:** offen — als Prüfung oder fester Schritt lässt sich der
Fehler nicht fassen: Urteilsfrage für das Harness-Update im März 2027.

### 2026-12-31 — Log-Zeile wieder als Aufgabe an Isor gegeben, Wiederholungsfall

**Was:** Beim Umstellen der Sende-Anfrage in Pathmakers TD verlangte
Claudes TODO, eine Log-Zeile stehen zu lassen, und der Chat gab sie zum
Abtippen vor. Isor: „Dafür bist du verantwortlich, den auszufüllen.
Und richtig zu setzen."
**Ursache:** Die Regel stand im Sitzungs-Gedächtnis, der Index-Eintrag
nannte sie auch; beim Schreiben des TODOs wurde sie nicht geprüft.
**Regel:** Vorhanden, nicht gegriffen.
**Wiederholung:** 2026-12-28 — „Log-Zeile als Aufgabe an Isor gegeben"
**Stand:** offen — Gegenmittel als Prüfung in `ROADMAP.md` (Kern), beim
Punkt vom 2026-12-28: TODO-Kommentare melden, die eine Log-Zeile
verlangen.

### 2026-12-31 — Panel gegen die eigene Entscheidung gebaut, Zusage falsch gelesen

**Was:** Das Minen-Panel von Pathmakers TD war als „Aufbau wie das
Sende-Panel" entschieden. Claude baute hohe Karten mit Namen und
Wörtern statt Symbolen, ohne die Abweichung vorher zu nennen; Isor fiel
sie erst im Spiel auf. Kurz danach nahm Claude „Na ja, 1, 1, 1" aus dem
Sprach-Anruf als Zusage für eine Variante und trug sie als entschieden
ein. Isor: „hör mir bitte zu. Ich habe nicht gesagt, dass wir eins
machen."
**Ursache:** Fehlende Bilder als Grund für einen anderen Aufbau
genommen, statt nachzufragen. Eine mehrdeutige gesprochene Antwort
nicht zurückgespiegelt.
**Regel:** Vorhanden für den Aufbau (DECISIONS lesen), nicht gegriffen.
Für mehrdeutige gesprochene Zusagen: keine.
**Wiederholung:** nicht geprüft
**Stand:** offen — Vorschlag für das Harness-Update im März 2027: Im
Sprach-Anruf gilt eine Wahl erst, wenn Claude sie in einem Satz
wiederholt hat und kein Widerspruch kam.

### 2027-01-01 — Werkzeug auf einer ungeprüften Annahme gebaut, Wiederholungsfall

**Was:** Ein Editor-Werkzeug in Pathmakers TD sollte Mine und
Sende-Gebäude ihr `Rig` im Spielfeld-Prefab eintragen. Die Komponente
sitzt dort gar nicht, sondern an den vier Spielfeldern in der Szene.
Isor klickte und bekam eine rote Meldung. Geändert war nichts, das
Werkzeug hatte vorher abgebrochen; der zweite Lauf ging durch. Dieselbe
Nacht: Claude schätzte die Türme auf 10 bis 12 h, ohne den Code gelesen
zu haben. Erst auf Isors Einwand las Claude nach und korrigierte auf
7 bis 9 h.
**Ursache:** Aus dem Namen „Rig" auf den Ort der Komponente
geschlossen; die Liste der Prefab-Objekte war gelesen, ihre
Komponenten nicht. Die Schätzung vom 30.12. wurde ohne Blick auf den
Bestand weitergetragen.
**Regel:** Vorhanden (erst nachsehen), nicht gegriffen.
**Wiederholung:** 2026-12-28 — „Editor-Auftrag aus einem ungeprüften
Merkposten, Wiederholungsfall"
**Stand:** offen — als Prüfung oder fester Schritt lässt sich der
Fehler nicht fassen: Urteilsfrage für das Harness-Update im März 2027.

### 2027-01-01 — Log-Zeile wieder als Aufgabe an Isor gegeben, Wiederholungsfall

**Was:** Beim Abbrechen eines Miners in Pathmakers TD verlangten
Claudes TODOs und die Schritte im Chat zwei Log-Zeilen. Isor setzte
leere `GameLog.Info("")` ein; Claude füllte sie beim Review.
**Ursache:** Wie am 2026-12-31: Die Regel stand im
Sitzungs-Gedächtnis und wurde beim Schreiben des TODOs nicht geprüft.
**Regel:** Vorhanden, nicht gegriffen.
**Wiederholung:** 2026-12-31 — „Log-Zeile wieder als Aufgabe an Isor
gegeben, Wiederholungsfall"
**Stand:** offen — Gegenmittel steht als Prüfung in `ROADMAP.md`
(Kern), beim Punkt vom 2026-12-28; dritter Beleg.

### 2027-01-01 — Status-Seiten beim Sichern nur halb nachgezogen, Wiederholungsfall

**Was:** Isor fiel nach dem Sichern auf, dass die Status-Seiten nicht
stimmen. „📍 Status · Semester 3" stand noch auf dem 2026-11-08, drei
Abgaben zurück. Auf „📍 Status · Pathmakers TD" zog Claude nur einen
Block nach; Überschrift, Stunden-Kennzahl und Rückblick waren alt, und
die Meldung lautete trotzdem „die Status-Seite ist aktualisiert".
**Ursache:** Die Semester-Seite trägt im `ARTIFACT_INDEX.md` keine
Zusage „bei jedem Sichern", also prüft sie niemand. Bei der
Pathmakers-Seite stand „nicht angefasst: Rest der Seite" nur im
Verzeichnis, nicht in der Meldung an Isor.
**Regel:** Tafel-Nachzug vorhanden, deckt die Semester-Seite nicht ab.
**Wiederholung:** 2026-10-30 — „Tafel-Nachzug beim Sichern zweimal
ausgefallen"
**Stand:** offen — beide Seiten am selben Abend nachgezogen; das
Gegenmittel steht als Prüfung in `ROADMAP.md` (Kern), „Pflege-Fälligkeiten
als Hinweis in `pruefen.py`".

### 2027-01-02 — Typ und Modus nicht erfragt, Wiederholungsfall

**Was:** Isor startete per Sprach-Anruf mit „Wir starten den Harness".
Claude stieg gleich in die Türme ein. Typ, Modus, Regler und
Session-Titel fehlten, bis Isor bremste: „Halt, halt, halt, du hast
nicht den Harness gestartet." Danach nachgeholt und bestätigt.
**Ursache:** Wie zuvor: Die Frage hängt an keinem Schritt, der sie
erzwingt.
**Regel:** Vorhanden (`Kern/WORKFLOW.md` → „Typ, Modus und Regler"),
übergangen.
**Wiederholung:** 2026-12-30 — „Typ und Modus nicht erfragt,
Wiederholungsfall"
**Stand:** offen — dieselben Punkte in `Kern/ROADMAP.md` wie am
2026-12-17.

### 2027-01-02 — Log-Zeile wieder als Aufgabe an Isor gegeben, Wiederholungsfall

**Was:** Beim Turm-Katalog verlangte Claude von Isor eine Log-Zeile.
Isor: „Alle Gamelog Sachen sind deine Sachen."
**Ursache:** Wie am 2027-01-01: Die Regel stand im
Sitzungs-Gedächtnis und wurde beim Schreiben der Aufgabe nicht geprüft.
**Regel:** Vorhanden, nicht gegriffen.
**Wiederholung:** 2027-01-01 — „Log-Zeile wieder als Aufgabe an Isor
gegeben, Wiederholungsfall"
**Stand:** offen — Gegenmittel steht als Prüfung in `ROADMAP.md`
(Kern), beim Punkt vom 2026-12-28; vierter Beleg.

### 2027-01-02 — Mehrere Schritte auf einmal in der Sprachsitzung, Wiederholungsfall

**Was:** Beim Review des `TowerSpawner` nannte Claude mehrere Fehler in
einer Nachricht und verlangte dazu einen Schritt, den Isor schon getan
hatte („Habe ich doch schon gemacht. Du guckst dir doch an."). Isor
legte den Ablauf danach fest: nur die Anzahl nennen, dann eine Stelle,
dann auf sein „fertig" warten.
**Ursache:** Mehrere Korrekturen in einer Nachricht geschrieben, und
vor der Ansage nicht die Datei auf der Platte gelesen.
**Regel:** Vorhanden (Step für Step), nicht gegriffen.
**Wiederholung:** 2026-12-31 — „Mehrere Schritte auf einmal in der
Sprachsitzung, Wiederholungsfall"
**Stand:** offen — Urteilsfrage für das Harness-Update im März 2027, wie
am 2026-12-30. Ab dem Messenger-Umbau kam eine Stelle je Nachricht.

### 2027-01-02 — Code-Lageplan beim Sichern nicht nachgezogen, Wiederholungsfall

**Was:** Beim Sichern zog Claude nur die Status-Seite nach. Isor fiel
auf, dass der Code-Lageplan fehlte; er zeigte noch den Stand vor dem
Turm-Umbau. Danach am selben Nachmittag nachgezogen.
**Ursache:** Der Lageplan trug im `ARTIFACT_INDEX.md` keine Zusage „bei
jedem Sichern", also deckte ihn der Tafel-Nachzug nicht ab.
**Regel:** Tafel-Nachzug vorhanden, deckte diese Seite nicht ab.
**Wiederholung:** 2027-01-01 — „Status-Seiten beim Sichern nur halb
nachgezogen, Wiederholungsfall"
**Stand:** offen — die Zusage steht seit heute im Verzeichnis; die
Prüfung dazu steht in `ROADMAP.md` (Kern), „Pflege-Fälligkeiten als
Hinweis in `pruefen.py`".

### 2027-01-02 — TODOs als Aufzählung und wechselnde Empfehlung, Wiederholungsfall

**Was:** Beim Bau der Stufen zählte Claude alle TODOs auf einmal auf;
Isor: „Bring mir nicht wieder eine komplette Aufzählung." Kurz darauf
wechselte Claude bei `GetRig` mehrmals die Meinung und behauptete, der
Aufruf sei immer abgesichert. Das stimmte an drei Stellen nicht.
**Ursache:** Die Ein-Stelle-Regel nur aufs Review bezogen, nicht aufs
Tippen; die Behauptung ohne Suche über die Aufrufer aufgestellt.
**Regel:** Vorhanden (Step für Step), nicht gegriffen.
**Wiederholung:** 2027-01-02 — „Mehrere Schritte auf einmal in der
Sprachsitzung, Wiederholungsfall"
**Stand:** offen — Urteilsfrage für das Harness-Update im März 2027. Der
Code ist auf `TryGetRig` umgestellt; seither kommt ein TODO je Nachricht.

### 2027-01-02 — In den Code geschrieben, während Isor testete

**Was:** Claude änderte Dateien, während Isor das Panel im Spiel
testete. Unity hätte neu kompiliert, Isor brach den Test ab.
**Ursache:** Ein gemeldeter Befund wurde sofort behoben, statt auf das
Ende der Testrunde zu warten.
**Regel:** Fehlte. Seither gilt: Beim Testen nur sammeln, ändern erst,
wenn Isor „fertig" sagt.
**Wiederholung:** keine bekannt.
**Stand:** behoben — die Regel steht im Gedächtnis der Sitzungen.

### 2027-01-02 — Bestehenden Beschluss ausgebaut, Wiederholungsfall

**Was:** Nach Isors Satz, jeder Effekt dürfe nur einmal auf ein Monster,
baute Claude Haken und Höchstzahl der Stapelgrenze ganz aus. Beides war
am 27.12. beschlossen, und Claude hatte den Eintrag kurz davor gelesen.
Isor: „Der soll ja drin bleiben." Ebenso entfernte Claude beim Aufräumen
ein Inspektor-Feld, das Isor mit Absicht angelegt hatte.
**Ursache:** Aus einem Satz zum Slow eine Regel für alle Effekte gemacht
und nicht nachgefragt.
**Regel:** Vorhanden (keine ungefragten Umbauten), nicht gegriffen.
**Wiederholung:** 2026-12-28 — Empfehlung gegen einen bestehenden
Beschluss.
**Stand:** offen — Urteilsfrage für das Harness-Update im März 2027. Der
Code ist zurückgebaut.

### 2027-01-02 — Mehrere Schritte auf einmal in der Sprachsitzung, Wiederholungsfall

**Was:** Für die Monster-Prefabs kamen vier TODOs, der Folgeklick und der
Plan danach in einer Nachricht. Isor: „Nein, nein, wir haben gesagt Step
für Step. Hör auf, wieder viele zu machen." Später wollte er alle 15
TODOs des Umbaus auf einmal, das war sein eigener Zuruf.
**Ursache:** Die Nachricht sollte Zeit sparen und lief an der Regel
vorbei.
**Regel:** Vorhanden (Step für Step), nicht gegriffen.
**Wiederholung:** 2027-01-02 — „Mehrere Schritte auf einmal in der
Sprachsitzung".
**Stand:** offen — als Prüfung, Hook oder fester Befehls-Schritt lässt
es sich nicht fassen; Urteilsfrage für das Harness-Update im März 2027.

### 2027-01-02 — Fertig gemeldet, obwohl ein beschlossener Umbau fehlte

**Was:** Claude nannte das Monstersystem nach Werten und Prefabs fertig.
Der `MonsterCatalog` nach dem Muster der Türme war am selben Tag
beschlossen und fehlte noch. Isor merkte es.
**Ursache:** Der Beschluss stand im Eintrag zu den Türmen. Gesucht hatte
Claude nur nach Überschriften mit „Monster".
**Regel:** Fehlte.
**Wiederholung:** keine gefunden.
**Stand:** offen — Umbau am selben Abend nachgeholt.
