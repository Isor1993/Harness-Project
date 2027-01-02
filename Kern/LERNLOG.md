# LERNLOG.md — Isors Lernverlauf

Ownership: Nur das Lern-Log — die laufende Aufzeichnung, was Isor selbst geschafft hat,
wo Gerüste oder Hilfe nötig waren und welche Fehlerbilder auftraten —
das Rohmaterial, aus dem die Zeugnisse lesen (`ASSESSMENT_RULES.md`).
Keine Bewertung und keine Muster-Deutung: Die passiert im Zeugnis, nicht
hier. Kein Projektfortschritt: Das ist das LOG der Schicht.
Format: `- JJJJ-MM-TT · <Kontext> — ` dann bis zu drei benannte
Halbsätze: **Selbst:** … · **Hilfe:** … · **Fehlerbild:** … — nur
belegte Felder, eine bis drei Zeilen. **Älteste oben**, wie in einer
Chronik.

**Wer schreibt:** Claude, laufend während der Arbeit — sobald etwas
selbst gelang, ein Gerüst oder eine Erklärung nötig war oder ein
Fehlerbild auftrat. Die Doku-Pflicht (`WORKFLOW.md`) fragt bei jedem
Sichern nach, ob die Zeilen des Abschnitts geschrieben sind — das Netz
gegen das Einschlafen, nicht der Auslöser.

**Reist nicht mit:** Diese Datei beschreibt eine Person, nicht den
Harness. Die Packliste (`VERSIONIERUNG.md`) und `ausliefern.py` lassen
sie bei jeder Auslieferung weg — wie `Kern/Zeugnisse/`.

---

*Erstbefüllung rückwirkend am 2026-09-04, aus Session-Verlauf, LOG und
Knowledge-Notizen — lückenhaft, weil vor diesem Datum nur festgehalten
wurde, was die Chroniken ohnehin trugen. Ab hier wird laufend geführt.*

- 2026-08-28 · Baustein A, Dienst und Menüwege — **Selbst:**
  `ISessionService` und `RelaySessionService` kleinschrittig selbst
  getippt (Entwurf vor Gerüst). **Fehlerbild:** vier Verdrahtungsfehler
  in der Szene, gefunden per Skript-Audit, nicht beim Bauen. *(aus
  `Projekte/Isor_Tower/LOG.md`)*
- 2026-08-30 · Rückweg-Feld des Menüs — **Fehlerbild:** Zuweisung
  dreimal seitenverkehrt (`_menuPanel = _lobbyBackTarget`) — der
  Inspector-Verweis wäre mit null überschrieben worden; im Review vor dem
  ersten Test gefunden. **Hilfe:** Merksatz „links steht der Empfänger".
  *(aus `Knowledge/CSharp/zuweisung-links-empfaengt.md`)*
- 2026-09-01 · `HostOptionsPanel` getippt — **Selbst:** die ganze Klasse
  nach Gerüst selbst geschrieben; `ChangePlayerLimit` (Clamp plus
  Anzeige) auf Anhieb richtig; Konstanten-Konvention richtig angewandt.
  **Fehlerbild:** vier Review-Runden — Dateiname ≠ Klassenname;
  `GetString` ohne Zuweisung (Rückgabewert verfiel); `SetString` mit der
  Konstante statt des Feldinhalts — dieselbe Quelle-Ziel-Verwechslung,
  einmal je Richtung; `blocksRaycasts` statt `interactable`, und der
  else-Zweig setzte nichts zurück. **Hilfe:** Kontrollfrage „Wer soll
  den Wert am Ende haben?" — saß danach.
- 2026-09-01 · Lobby-Design — **Selbst:** die eigene Scrollbar-Verwerfung
  mit einem neuen Argument widerrufen (Bewertung statt Vorführung) und
  den Spieler-Deckel 6 anhand gerechneter Tafelhöhen entschieden — beides
  Entscheidungen an Zahlen statt am Gefühl.
- 2026-09-02 · Verdrahtung im Menü-Controller — **Selbst:** die Trennung
  GameObject gegen Komponente („Frontend/Backend") ohne Anleitung
  gefunden; `_isPlayingAlone` als nötigen Merker erkannt; gegen doppelten
  Code selbst eine Hilfsmethode gezogen (Instinkt richtig, Zeitpunkt zu
  früh). **Fehlerbild:** `[SerializeField]` fehlte, das Feld stand im
  Laufzeit-Block; Umbenennung ohne die Geschwister, obwohl die eigene
  Regel dazu bereitstand.
- 2026-09-04 · Umzug der Dienst-Aufrufe und Tafelbau — **Selbst:** den
  Umzug in die Bestätigungs-Methode fast vollständig allein entworfen
  (nur das `Create`-Rohr für die Spielergrenze fehlte im Entwurf); die
  Tafel nach Bauplan in die Szene gebaut; `0.4f` selbst als Magic Number
  erkannt und zur Konstante gemacht; den Prefab-Bedarf (Button, Tafel,
  InputRow) selbst vorgeschlagen. **Fehlerbild:** dreimal
  „Editor-Wahrheit gegen Platten-Wahrheit" (VS-Puffer, Nur-aktive-Datei
  gespeichert, ungespeicherte Szene); `playerlimit` statt `playerLimit` —
  Signatur abgetippt statt kopiert. **Hilfe:** Klickpfad-Anleitung für
  die sieben Bauschritte; die Inspector-oder-Code-Regel beim Abfragen im
  Kern richtig, nur mit „Netzwerk" statt „später" begründet.
- 2026-09-05 · Design-Runde UI-Prefabs — **Selbst:** die Stempel-Form
  (Vorlage reinziehen und entpacken) als eigene dritte Option
  eingebracht, die in Claudes Zwei-Wege-Bewertung fehlte; das Ziel
  „einmal richtig aufbauen statt Flickwerk" selbst gesetzt und dabei
  benannt, Kriterien statt Rezepte lernen zu wollen. **Hilfe:** die
  Abgrenzung verbunden · Stempel · kein Prefab kam als Merk-Tabelle von
  Claude, samt Laufzeit-Argument für die `LobbyPlayerRow`.
- 2026-09-06 · Prefab-Umzug des Hauptmenüs — **Selbst:** die vier
  HostOptions-Knöpfe gegen Claudes Positions-Ansage richtig als
  Layout-Fall erkannt und mit LayoutElement gebaut („wie es davor war")
  — die angesagten Koordinaten waren nur das gespeicherte Ergebnis der
  HorizontalLayoutGroup; dazu den Join-Code-Winzling eigenständig auf
  200×50 vergrößert. **Fehlerbild:** an Back- und Confirm-Knopf die
  OnClick-Verdrahtung vergessen — vom Skript-Abgleich gefunden, nicht
  beim Bauen. **Hilfe:** Verdrahtungs-Ansagen je Knopf aus dem
  Vorher-Protokoll.
- 2026-09-06 · Schritt 5, Panel und Zeilen-View — **Selbst:**
  Spawner-Handler samt `SpawnWithOwnership` allein; `OnReadyClicked`
  auf Anhieb fehlerfrei; `TryGetValue` nach einem Hinweis sauber
  übernommen; eigene Funde: fehlendes LayoutElement am neuen
  Start-Knopf, das MPPM-Namens-Wettrennen korrekt auf geteilte
  PlayerPrefs getippt, den Bereit-Haken zur Sichtbarkeits- statt
  Farbfrage umentschieden, MaxPlayers-Doppelpflege als Wartungsfalle
  erkannt (führte zur Service-Property); beim API-Streit dreimal auf
  dem Editor-Befund beharrt — Auflösung durchs Lesen der
  Obsolete-Meldung, beide lagen halb daneben. **Fehlerbild:** zweimal
  Objekt statt Komponente erzeugt (Roster — Merksatz:
  Hierarchy-Rechtsklick baut Objekte, Add Component baut Fähigkeiten);
  Fallthrough nach if zweimal; im Dictionary gesucht statt
  nachgeschlagen (`row == player` über zwei Typen); Ping-Kette Quelle
  vor Ziel plus vertauschte Farbstufen. **Hilfe:**
  Existenz-gegen-Zustand als Antwort auf die eigene
  Awake/Start-Regel-Frage; `.Values`/`.gameObject`-Griffe; Gerüste mit
  vordeklarierter NGO-Syntax.
- 2026-09-06 · Erste Netz-Klasse (`LobbyPlayer`) — **Selbst:** Entwurf zu
  drei Vierteln richtig (Werte, Lebenszyklus, ein-Objekt-je-Spieler);
  beide RPC-Rümpfe und `OnNetworkSpawn` auf Anhieb, PlayerPrefs-Key
  eigenständig zur Konstante gezogen; den Spawner-Handler samt
  `SpawnWithOwnership` gefüllt, erster Live-Test erfolgreich.
  **Fehlerbild:** im Ping-Takt zuerst Schreiben vor Messen — dieselbe
  Quelle-Ziel-Verwechslung wie am 01.09., über die eigene Kontrollfrage
  („Wer soll den Wert am Ende haben?") selbst aufgelöst; beim Entwurf
  Owner-Schreibrecht statt Host-Schreibrecht angesetzt (am Ping-Argument
  verstanden). **Hilfe:** NetworkVariable-Deklarationssyntax und
  RPC-Attribute als Gerüst, Cast-Hinweis ulong→int, Sortier-Fragen statt
  Lösung.
  Claudes Datei-Befund dreimal auf dem eigenen Inspector-Blick bestanden
  („da ist nichts drin") und recht behalten — der Parser las verwaiste
  Listen-Overrides als wirksam, obwohl `Array.size = 0` sie aufhebt;
  dazu zweimal die Stil-Ansage mit bestandskonformeren Werten
  überstimmt (Zähler in LiberationSans nach der Value-Konvention,
  Caption im Feld-Label-Stil). **Fehlerbild:** Objektname „Roaster",
  drei leere Rest-Images im Roster, ein Speicherstand-Versatz
  (Stern-Regel). **Hilfe:** Klickpfade je Runde, Häkchen-Sprite von
  Claude generiert, Maß-Nachträge aus dem Audit.
- 2026-09-06 · Lobby-Chat, Abendabschnitt (Regler: Claude schreibt) —
  **Selbst:** die Chat-UI nach Schrittliste in der Szene gebaut und
  dabei vorgegriffen (ScrollRect samt Clamped und Verdrahtung, Rich
  Text aus, Character Limit 100 — vor der jeweiligen Ansage); beim
  Font-Zwischenfall das Muster „kommt wieder, egal was ich tippe"
  präzise gemeldet — der Schlüssel zur Diagnose; Polishing-Befunde
  eigenständig gesammelt (Scroll zu flott, Feldgrößen,
  Fullscreen-Frage, Namensgrenze) und die Semester-Reihenfolge aus dem
  Kopf richtig rekonstruiert (deckte sich mit der ROADMAP).
  **Fehlerbild:** im Debug-Inspector einen leeren Persistent-Call
  angelegt (Rohansicht nicht als solche erkannt); das Eingabefeld
  zunächst als Kind in den Scroll-Verlauf gehängt (Umhäng-Versatz
  Pos Y 131 blieb stehen). **Hilfe:** Hierarchie-Soll als Diagramm,
  nachgerechnete Anker-Werte, onSubmit-Abo in den Code verlegt. Das
  Gegenlesen der RPC-Kette ist bewusst auf morgen vertagt.
- 2026-09-06 · Abend-Abfrage, sechs Fragen auf Isors Wunsch —
  **Selbst:** Host-Stempel-Begründung vollständig richtig (Manipulation,
  Name aus dem Netzobjekt); Event-Abo-Muster samt Ansammlungs-Argument;
  die Chat-Kette ohne Code-Lektüre zu gut der Hälfte hergeleitet
  (Objekt je Spieler, Weg über den Host); Unsicherheiten präzise selbst
  markiert — die Markierungen deckten sich mit den echten Lücken.
  **Fehlerbild:** Kernmuster Zustand-gegen-Ereignis nicht abrufbar (auf
  die Wann-Frage kam Syntax statt Kriterium; Späteinsteiger- und
  Rundreise-Teilfragen blieben unbeantwortet); `IsOwner`/Besitz nicht
  als Werkzeug genannt, obwohl selbst verbaut; die Zerlege-Aufgabe als
  „Aufgabe unklar" blockiert, während das Konzept (Kamera lokal, nur
  Positionen reisen) im selben Diktat richtig kam — die eigene
  Diagnose „Zerlegen ist die Baustelle" damit doppelt bestätigt.
  **Hilfe:** Schneide-Schablone nachgereicht (Normalfall → Weiche →
  Aufräumen → Beweis) plus Drei-Gewohnheiten-Plan für wenig Zeit
  (eigene Schrittliste vor jeder Claude-Liste, eine
  Wiederhol-Frage je Session-Start, Fragerunde je Baustein-Ende —
  Ritualisierung offen, Isor entscheidet bei der nächsten Sicherung).
- 2026-09-06 · Design-Session Gras-Assets (Blender) —
  **Selbst:** Die Design-Session geführt und ihre Grenze verteidigt —
  den Bau zweimal gestoppt, als Claude vor der Entscheidung zu
  modellieren begann. Formfehler am Bild eigenständig erkannt und
  benannt („zu arg geknickt"), was auf eine echte Konstruktionsursache
  führte (Krümmung auf zwei Segmente gedrängt). Nach dreimaligem
  Danebenliegen die entscheidende Abhilfe selbst geliefert:
  Referenzbilder, aus denen sich Proportionen messen ließen. Alle
  Design-Entscheidungen selbst getroffen, darunter der Umschwenk vom
  großen Büschel auf viele kleine.
  **Hilfe:** Übersetzung des Vorbilds in Zahlen (Seitenverhältnisse,
  Biegewinkel, Halmzahl), die Messverfahren für Deckung und Pixelgröße.
- 2026-09-07 · Noten-Auswertung und Stack-Entscheidung — **Selbst:** die
  D004-Lücke eigenständig diagnostiziert (zu wenig Spielmechaniken, weil
  einzelne Systeme zu komplex — Tiefe fraß das Breite-Budget) und die
  Berufslogik C++ → C# selbst hergeleitet; die Engine-Entscheidung trotz
  benannter Angst getroffen und den Anker samt Notausgang selbst
  eingefordert; eigene Ängste präzise benannt (C++, KI-Abhängigkeit,
  Veränderung). **Fehlerbild:** Entscheidungs-Schleife — jedes „Aber"
  lud das nächste nach, zwei abgebrochene Auswahlfelder, bis die Punkte
  einzeln beantwortet waren. **Hilfe:** Fakten-Gegenlese je Angst
  (Modul verlangt C++ ohnehin, Kommentar-Zitate, Beispiel-Spiele) und
  der DECISIONS-Eintrag mit Kontrollpunkt als Anker gegen die
  Grübelschleife.
- 2026-09-08 · Werkzeug-Setup C++/Unreal — **Selbst:** beide neuen Repos
  über GitHub Desktop committet und veröffentlicht (Lane-Defender samt
  Push, Isor-Tower-Unreal privat) und Unreal 5.6.1 samt Bridge- und
  Fab-Plugin-Warteschlange installiert — alles ohne Klickanleitung.
  **Hilfe:** Einordnung des hängenden „Überprüfen 99 %"
  (Task-Manager-Datenträger statt Launcher-Anzeige prüfen) und der
  Toolchain-Frage VS 2026 gegen UE 5.6.
- 2026-09-08 · C++-Unterricht Chapter 1 (Stoff nur gehört, nicht
  getippt — alle Code-Screenshots stammen vom Beamer) — **Selbst:**
  `argc` als Elementzahl und `return 0` als Exit-Code ans
  Betriebssystem richtig eingeordnet, die Literale-Regel des Dozenten
  sinngemäß wiedergegeben (nicht nur Zahlen, auch Strings), die
  Vorinitialisierungs-Pflicht behalten. Stärkster eigener Beitrag: der
  Einwand, der 3D-Model-Viewer sei doch ebenfalls ein Konsolenprojekt —
  daraus wurde eine echte Lücke in `Kern/CODE_GUIDELINES.md` und ein
  ROADMAP-Punkt. **Fehlerbild:** drei Übertragungsfehler aus C#, alle
  vom selben Muster — bekannte Wörter auf neue Bedeutung gelesen:
  `a_` als „Member" gedeutet statt als Parameter (Member ist `m_`,
  lokale Variablen tragen gar kein Rollenpräfix); C → C++ → C# als
  Versionsreihe gelesen statt als drei eigenständige Sprachen; „Vector"
  aus `argv` auf `std::vector` übertragen, obwohl das eine ein festes
  Array und das andere der Listen-Container ist. **Hilfe:** der
  Adress-gegen-Inhalt-Vergleich in Zahlen aufgeschrieben, die
  Präfix-Tabelle aus den CODE_GUIDELINES gegen seine Deutung gehalten.
  Dazu ein Hemmnis abgeräumt, das kein Wissenslücken-Problem war: Die
  Lesbarkeit der Systems-Hungarian-Notation hatte die Lust am
  Konsolenprojekt spürbar gedrückt („ich mag es nicht") und drohte auf
  den Stack überzugehen. Getrennt wurde beides über die belegte Zahl
  aus `Projekte/Lane_Defender/ZEITPLAN.md` — 36 h, danach gilt die
  Notation nirgends mehr — und den Vergleich mit dem Epic-Standard, der
  bis auf `b` für bool ohne Typkürzel auskommt. Die Stack-Entscheidung
  wurde dabei nicht neu aufgemacht (Anker vom 2026-09-07,
  Kontrollpunkt Ende November).
- 2026-09-09 · L1, erstes eigenes C++-Projekt — **Selbst:** VS-Projekt
  nach Anleitung angelegt, kompiliert und den Debugger bedient
  (Breakpoint, F5, Locals gelesen); die SAE-Konvention unaufgefordert
  selbst eingefordert („wir sind doch im Konsolenprojekt") — einen Tag
  nach „ich mag es nicht"; Commit V 0.0002 mit sauberem Inhalt selbst
  gebaut. **Fehlerbild:** Wiederholung vom 2026-09-08, andere Richtung:
  `a_ILive` für eine lokale Variable — das Rollenpräfix `a_` (Parameter)
  diesmal auf eine Lokale gesetzt statt auf einen Member gedeutet, dazu
  Typkürzel `I` groß statt klein. Das Rollenpräfix-System ist als System
  noch nicht verankert. **Hilfe:** Präfix-Tabelle erneut, Strg+R,R als
  Umbenennen-Werkzeug, Einordnung des Locals-Werts 0 (frisch genullter
  Stack, keine Garantie — der gelebte Grund für SAE-Regel 7).
- 2026-09-09 · L2 Ü1, Typen nach SAE — **Selbst:** den eigenen Lernraum
  verteidigt („keine Lösung zeigen, will es selber erst machen"), dann
  alle vier Variablennamen beim ersten Selbstversuch SAE-korrekt
  (`iLives`, `fSpeed`, `bIsRoundRunning`, `sPlayerName`) — das
  Rollenpräfix-Fehlerbild vom Vormittag trat nicht wieder auf; das
  Float-Suffix `f` aus C# richtig übertragen; die bool-Überraschung
  (Ausgabe 1 statt true) selbst gefunden und präzise gemeldet.
  **Fehlerbild:** `#include <string>` weggelassen, obwohl vorab
  angesagt — kompilierte nur, weil MSVCs iostream den Header transitiv
  mitliefert. **Hilfe:** Auflösung bool = kleine Zahl samt
  `std::boolalpha` als Werkzeug; Datei-Header und Ausgabetext-Korrekturen
  übernahm Claude nach Arbeitsteilung.
- 2026-09-09 · L2 Ü2, Kontrollfluss — **Selbst:** die drei Pflichtstücke
  (for, if/else, while) eigenständig zu einer verschachtelten
  Runden-Spielschleife komponiert statt sie einzeln abzuliefern; Literale
  von sich aus in benannte Werte gezogen (vor Behandlung von SAE-Regel
  11); alle Folge-Fixes selbst gebaut — Lane-Offset samt treffender
  Umbenennung, Rundenzähler durch Verschieben des Inkrements, Guard
  Clause mit `break` am Schleifenkopf und dabei defensiv `<=` statt `==`
  gewählt; beim Konstanten-Umbau Regel gegen Zustand sauber getrennt und
  MACRO_CASE samt großem Typkürzel fehlerfrei angewandt; testet
  Änderungen jetzt selbst, bevor er sie abgibt. C#-Transfer der
  Trainingsfrage 2/3: beide Compiler-Reaktionen auf `if (iLives)`
  korrekt vorhergesagt. **Fehlerbild:** die Zahl-als-Wahrheit-Regel
  falsch gedeutet („solange es 3 ist" statt „0 ist die einzige falsche
  Zahl"); das while als Dauer-Wächter verstanden statt als Prüfung nur
  am Kopf — deshalb am Vergleich (`>=`) experimentiert statt am
  Zeitpunkt; Lane-Ausgabe 0-basiert (Off-by-one); in der Verlust-Meldung
  den Reststand statt des Verlusts ausgegeben (bekanntes
  Quelle-Ziel-Muster); Game Over eine Runde zu hoch gezählt.
  **Hilfe:** Zahlen-Trace der Runde 2 plus Ablauf-Diagramm der
  Prüf-Zeitpunkte (Türsteher gegen blinde Zone); Zielbild mit
  Erfolgskriterium (bekannte Eingabe 5 → „Game Over in Round 2", nie
  −1); Konstanten-Aufgabe als Regel-gegen-Zustand-Frage gestellt.
- 2026-09-10 · C++-Unterricht UE 1, Praxisübung Formelrechner (45-min-
  Zeitbox, erste selbst getippte Übung im Unterricht) — **Selbst:**
  `GetInput()` samt Eingabe-Validierung nach Gerüst gebaut — deckt die
  offenen L2-Themen Funktionen und Validierung vorweg; erster Lauf mit
  den Kontrollzahlen exakt richtig (31.4159 / 78.5398). Für den
  vorgewarnten ignore-Hänger eine **eigene** Lösung gebaut (Aufräumen
  ans Schleifenende verlegt statt Claudes if-Vorschlag) — robuster als
  der Vorschlag, weil sie auch Restzeichen wie `.7` mit ausräumt;
  `numeric_limits<streamsize>::max()` statt Literal verbaut; SAE-Namen
  durchgängig korrekt (`bInputHasFailed`, `iRadius`, `dArea`).
  Verständnisfrage selbst gestellt (warum `int32_t` statt `int`).
  **Fehlerbild:** die Linker-Stufe war unbekannt — LNK2005 (doppelte
  `main`) nicht einordnen können und die Error List nicht als Stand des
  letzten Builds erkannt (Datei gelöscht, Fehler „blieb");
  Wiederholung vom 2026-09-09: benutzter Header nicht selbst included
  (`<limits>`, damals `<string>`) — kompilierte nur über MSVCs
  transitive Includes; `system("cls")` direkt nach der Ausgabe wischte
  das Ergebnis weg. **Hilfe:** Compiler-gegen-Linker-Zweistufigkeit
  samt Lese-Regel (LNK- vs. C-Präfix); Vorwarnung, dass `ignore()` vor
  der ersten Eingabe blockiert; Typbreiten-Erklärung (int ohne
  Größengarantie, `_t`-Familie, Brücke zu Unreals `int32`).
- 2026-09-11 · Lane Defender Ü3 Funktionen (L2, erste Funktions-Übung
  ohne Gerüst) — **Selbst:** PrintMessage-Überladungsfamilie und
  LoseLives entworfen; die Signatur-Lücke (aktueller Lebensstand fehlt)
  nach sokratischer Rückfrage selbst geschlossen; `int32_t` gegen die
  SAE-Beispiel-Praxis selbst begründet (explizite Breite) und
  konsequent durchgezogen; statt der empfohlenen float-Umstellung
  eigenständig getrennte int32/float-Überladungen gebaut — die bessere
  Lösung; `I_ADD_ROUND` ungefragt zur Konstante gemacht; C2084 über
  Semikolon-Prototypen behoben, Default-Werte korrekt nur in die
  Prototypen gesetzt; Überladungswahl („billigster Weg") danach in
  eigenen Worten richtig erklärt. **Fehlerbild:** „kompiliert" mit
  „fertig" verwechselt — Regressionslauf ausgelassen (Unterbrechung im
  Alltag) und Warnungen in der Error List ausgeblendet, dadurch
  float→int32-Abschneiden (C4244) und bool→1 unbemerkt;
  `iLives -= LoseLives(...)` — Abzug doppelt gerechnet, Spiel endete
  nie; Prototypen zunächst als Leer-Definitionen `{}` getippt (C2084
  als Schwester des LNK2005 aus UE 1); boolalpha zunächst als
  Umwandlungs-Zwang gedeutet statt als Anzeige-Schalter. **Hilfe:**
  Überladungsauflösung (Anzahl, dann billigste Umwandlung) als
  Diagramm; Deklaration gegen Definition am Semikolon erklärt; Regel
  für Default-Argumente (nur im Prototyp); cout-eigener bool-Weg.
- 2026-09-12 · Lane Defender Ü4 Eingabe-Validierung (L2, letzter
  Übungspunkt vor L3) — **Selbst:** die ganze Übung ohne Gerüst gebaut —
  eigene Funktion `ReadValueInput` mit Warteschleife, `fail`/`clear`/
  `ignore` in der richtigen Reihenfolge, Bereichsprüfung als zweite
  Ebene, `<limits>` wie beauftragt selbst included (das
  Include-Fehlerbild vom 09./10.09. trat nicht auf); das
  Nur-Enter-Verhalten eigenständig entdeckt und präzise gemeldet
  („fail merkt es nicht, wenn leer"); nach der Parameter-Erklärung den
  Umbau (Signatur auf `a_iMinLives` geschrumpft, Arbeitsvariablen in die
  Funktion, `continue` gegen die Doppel-Meldung) komplett selbst
  getippt; die leere Eingabe bewusst als Standardverhalten belassen
  (stilles Warten, kein Umbau). Testreihe `abc`/`-3`/`0`/`5` bestanden —
  je Fehleingabe genau eine Meldung, 5 startet das Spiel; belegt durch
  Claudes Gegenlauf, kompiliert warnungsfrei unter /W4.
  **Fehlerbild:** Parameter als Zugriffsweg gedeutet („die Funktion kommt
  nicht an mains Variablen, also gebe ich sie mit") — Arbeitsvariablen
  durch die Parameterliste gereicht statt lokal angelegt; beim Umzug in
  die Funktion beide Lokale erneut mit `a_`-Präfix (`a_iInput`,
  `a_bValidInput`) — dritte Auflage des Rollenpräfix-Fehlerbilds vom
  2026-09-08/09, das System ist weiter nicht verankert; Doppel-Meldung
  bei `abc` übersehen (Fallthrough nach dem if, bekanntes Muster vom
  2026-09-06). **Hilfe:** Whitespace-Regel von `>>` erklärt (Enter ist
  Whitespace — Warten, kein Fehlerzustand; peek/getline als Wege
  gezeigt); Merksatz „Parameter ist eine Tür für Wissen des Aufrufers,
  eine lokale Variable ist Werkzeug der Funktion" samt Diagramm;
  `continue` als Schnitt gegen den Fallthrough.
- 2026-09-12 · Lane Defender L3 Ü1, Adressen im Debugger — **Selbst:**
  die Übung nach Zettel durchgeführt (Breakpoint, Watch mit `&`,
  Frame-Wechsel über den Call Stack) und die Abnahme-Erklärung im Kern
  richtig: zwei Variablen, zwei Container, darum zwei Adressen
  (`0x…ee6fefa0` gegen `0x…ee6ff0a4`); dazu den Müllwert eines noch
  nicht zugewiesenen `iLives` eigenständig entdeckt und präzise
  gemeldet. **Fehlerbild:** Breakpoint zunächst am return der falschen
  Funktion (ReadValueInput statt LoseLives); die Frame-Bindung des
  Watch-Fensters unbekannt — „identifier is undefined" als Defekt statt
  als „wohnt hier nicht" gelesen; in der Erklärung den Parameter „nur
  eine lokale Variable" genannt (Karton-Verhalten richtig, der
  Tür-Begriff vom Vormittag noch nicht angewandt). **Hilfe:** Klickpfad
  samt Ebenen-Diagramm (der Watch fragt die markierte
  Call-Stack-Ebene); Einordnung des Müllwerts als gelebter Grund der
  Vorinitialisierungs-Regel.
- 2026-09-12 · Lane Defender L3 Ü2, erster Pointer — **Selbst:** das
  Snippet komplett ohne Gerüst gebaut (nullptr-Start, `&`-Verbindung,
  Wächter mit Fehler-Rückgabe, Schreiben über `*`), eigenständig
  getestet (beide Ausgaben 1) und daraus die richtige Kernregel selbst
  formuliert: „überschreibt nicht die Adresse, sondern schreibt in die
  Adresse rein"; SAE-`p`-Präfix auf Anhieb; die Sinnfrage („warum nicht
  direkt in die Variable?") selbst gestellt — und das Urteil dahinter
  stimmt: Neben dem sichtbaren Namen ist ein Pointer ein Umweg.
  **Fehlerbild:** in der Trainingsfrage das Umhängen übersehen —
  `p = &iRounds` nicht als Zustandswechsel des Pointers gelesen und
  die 7 gedanklich ans alte Ziel geschrieben; die Ebene „wohin zeigt
  er" war als Einmal-Setup verbucht, während die Ebene „was liegt
  dort" sicher saß. Dazu die Sprach-Unschärfe „der Pointer hat 7" (ein
  Pointer hat nie den Wert, nur die Hausnummer). Vorab die Rückmeldung
  „zu wenig visuell, ich habe noch nie einen Pointer gesehen" —
  berechtigt, der Theorie-Happen vor dem Entwurf war übersprungen.
  **Hilfe:** interaktives Karton-Modell (Zeigen/Lesen/Schreiben/nullptr
  samt Wächter-Toggle), der Skill-Slot aus den eigenen DECISIONS als
  Antwort auf die Sinnfrage, Zahlen-Trace und ein zweites Modell mit
  zwei Zielkartons zum Umhängen.
- 2026-09-12 · Lane Defender L3 Ü3, const-Referenzen an PrintMessage —
  **Selbst:** zwei der drei string-Überladungen im ersten Anlauf an
  beiden Orten (Prototyp und Definition) korrekt umgestellt, die dritte
  nach Claudes Befund selbst nachgezogen; Regressionslauf eigenständig
  gefahren und im Gegenlauf bestätigt (Eingabe 5 → „Game Over in
  Round 2", /W4 warnungsfrei); am Hover die richtige Detektiv-Frage
  gestellt (const char[36] vorher wie nachher — gemessen an der einen
  Station, die sich nie ändert) und die Wortfragen (Adressoperator,
  Referenz, Literal) aktiv eingefordert. **Fehlerbild:** das const
  zunächst weggelassen (non-const-Referenz hätte an den
  Literal-Aufrufen den Build gebrochen); die Referenz hartnäckig als
  Speichern-Vorgang modelliert („schreibt die Zeichen in die Adresse
  rein, immer die gleiche") — dass die Zeichen schon am Ziel liegen und
  nur gelesen wird, brauchte zwei Anläufe; zwischenzeitlich Frust
  („weiß nicht, ob ich doof bin") — Auslöser war Claudes
  Stapel-Erklärung (Temporär, Literal, Lebensdauer in einem Zug statt
  einer einzigen Unterscheidung). **Hilfe:** der Vergleich „zwei
  Adressen gegen eine Adresse — kopieren oder Hausnummer durchreichen"
  als Auflösung; Referenz als „Pointer im Autopilot" an das
  Ü2-Wissen gehängt; Vokabeltafel zu `*`/`&` nach Ort und die
  Literal-Definition an seinen eigenen Codebeispielen.
- 2026-09-12 · Lane Defender M1, Design-Auftakt — **Selbst:** den
  Programmablauf eigenständig als Szenen-Modell entworfen (Hauptmenü →
  Namenseingabe → Spiel → Endszene, hergeleitet aus der
  Unity-Szenen-Analogie) samt Bedienkonzept (Pfeile/W+S,
  Auswahlmarker) — trägt direkt den Zustandsautomaten des M1-Gerüsts;
  dazu die Highscore-Idee, die sich mit Ausbau A2 der ROADMAP deckt;
  beim Gegenlesen des Ablaufs die fehlende Steuerungs-Anzeige selbst
  bemerkt und als Zwischenszene nachgezogen.
- 2026-09-12 · Lane Defender M1, Abnahme Console-Baustein — **Selbst:**
  den Header ohne Anleitung als „Versprechen, Definition in der .cpp"
  gedeutet (Transfer aus den Ü3-Prototypen), `&lConsoleMode` als
  Schreiben über die Adresse gelesen (L3-Transfer),
  `INVALID_HANDLE_VALUE` korrekt als −1 getippt, Guard-Struktur und
  die Scan-Code-Übersetzung erkannt; Includes selbst mit C#-usings
  verknüpft. **Fehlerbild:** „if-Schleife" als Wort; die Prefix-Codes
  224/0 zunächst als „nicht legitime" Tasten gedeutet statt als
  Ankündigung des zweiten Codes; `#define`, Header-Rolle und `flush`
  unbekannt — neuer Stoff, kein Verwechsler. **Hilfe:**
  Compiler/Linker-Diagramm (C- gegen LNK-Fehler an den eigenen Fällen
  C2084/LNK2005), define = Textersetzung, flush = Sammelmappe leeren,
  Out-Parameter als Tür für die Antwort. Transferfrage danach: .h/.cpp-
  Zuordnung sicher; die fehlende Einlösung aber als Compiler- statt
  Linker-Fehler getippt (LNK2005 aus UE 1 nicht mehr abrufbar). Dazu
  offen benannter Motivationsknick: der WinAPI-Teil wirkt „kryptisch,
  in C# würde ich das verstehen" — Auslöser ist die
  Betriebssystem-Schicht des gelieferten Bausteins, nicht der eigene
  C++-Code (dieselbe Quelle wie das SAE-Hemmnis vom 2026-09-08).
- 2026-09-12 · Lane Defender M1, Vertiefung InitConsole (interaktive
  Stationen-Maschine) — **Selbst:** den Out-Parameter präzise erklärt
  („Adresse ist der Ort, an den GetConsoleMode schreiben soll, keine
  Kopie") und dazu eigenständig das richtige API-Schnittstellen-Bild
  gebildet; den Zweck des VT-Bits in eigenen Worten („Befehle bleiben
  unsichtbar und wirken"); die Fail-Pfade der Guards korrekt gelesen.
  **Fehlerbild:** Bit-Wert mit Bit-Position verwechselt („Bit 4" als
  viertes Bit gelesen); die Codepage als weiteres Modus-Bit
  einsortiert, obwohl sie ein eigener Schalter ist; den bool-Rückgabewert
  an „alle Bits gesetzt" geknüpft statt an „alle Handgriffe geklappt";
  führende Null in 0111 unklar. Teils von Claudes Lampen-Beschriftung
  und einer verunglückten Rechenfrage mitverursacht. **Hilfe:**
  Stellenwert-Tafel 8/4/2/1 samt 007-Vergleich für die führende Null,
  Trennung der zwei Ebenen (Handgriff-Erfolg gegen Schalter-Inhalt),
  Bytes-Brille für die Codepage (226/148/140 als Ôöî gegen ┌).
- 2026-09-12 · Lane Defender M1, Bit-Oder an InitConsole — **Selbst:**
  2 | 4 = 6 samt richtigen Lampen; nach der Spalten-Erklärung offen
  gesagt „ich verstehe | nicht" — präzises Selbst-Markieren der Lücke.
  **Fehlerbild:** | zunächst als + gedeutet (ging bei getrennten Bits
  zufällig auf); 4 binär als 0011 geschrieben (das wäre 3); die
  Folge-Antwort „bzw 0110" blieb mehrdeutig (Korrektur der eigenen
  Binärdarstellung oder 7|4-Versuch mit verrutschter 1er-Spalte).
  **Hilfe:** Spaltentafel mit Stellenwerten 8/4/2/1, Merksatz „an oder
  an = an", und das Plus-lügt-Beispiel 7+4 = 1011 (Übertrag verstellt
  Schalter, die niemand angefasst hat). Auflösung danach: die
  Kern-Einsicht „7 | 4 bleibt 7" selbst gezogen; hartnäckig blieb nur
  die Binär-Schreibweise — 7 zweimal als 0110 notiert, die 1er-Spalte
  fällt wiederholt weg. Gegenmittel: Merksatz „ungerade Zahl = letzte
  Stelle 1".
- 2026-09-12 · Lane Defender M1, SetConsoleMode-Zeile selbst zerlegt —
  **Selbst:** `ENABLE_VIRTUAL_TERMINAL_PROCESSING` = 0x0004 eigenständig
  in VS nachgeschlagen und richtig als „da kommt immer 4 raus" gedeutet;
  die Kette „SetConsoleMode gibt bool, darf nicht FALSE sein, sonst
  Abbruch" korrekt nacherzählt; die eigene Unsicherheit präzise benannt
  („was gerade im Modus drinsteht, weiß ich ja nicht") — genau die
  Lücke, die das Lesen-Oder-Zurückschreiben-Muster schließt.
  **Fehlerbild:** Rollen kurz vertauscht (Handle als „das Ausgelesene"
  statt als Ansprechpartner); `SetConsoleOutputCP` als „.cpp" gehört
  (Diktat); der Dreifachschritt der return-Zeile (Aufruf, Vergleich,
  return in einem) unklar. **Hilfe:** Wer/Was-Trennung
  (Handle = welche Konsole, Mode = was eingestellt ist),
  Hex-Kurzerklärung zu 0x, Get/Set-Anker an C#-Properties, die
  return-Zeile in Langform, BOOL als Zahl-Wahrheit an Ü2 angebunden.
  Fortsetzung nach eigener Gesamt-Nacherzählung: Ablauf Ausweis → Guard
  → Karton füllen sowie „dritte Stelle dazu, von 3 auf 7" jetzt korrekt
  wiedergegeben, „0 heißt automatisch false zurück" selbst gefolgert,
  und das eigene Nicht-Sitzen ehrlich markiert. Hartnäckig zwei
  Lese-Fehler mit derselben Wurzel (mehrere Schritte in einer Zeile):
  das `|` im if als Vergleich gelesen und `return X != FALSE` als
  bedingtes return („sonst gebe ich gar nichts zurück"); der Handle
  blieb „irgendwas von Windows". Gegenmittel: Zeitlupen-Langform beider
  Zeilen, Garderoben-Marke als Handle-Bild, Umleitung `> log.txt` als
  echter Fall, in dem die Guards greifen.
- 2026-09-12 · Lane Defender M1, ClearScreen und ReadKey — **Selbst:**
  das Tempo selbst gedrosselt („Halt, stopp, du bist zu schnell") —
  wie am 09.09. den eigenen Lernraum verteidigt; ClearScreen-Zweck
  (leeren plus Cursor setzen) und den ReadKey-Grundablauf samt
  Guard-Rückgabe und Neu-Mapping korrekt erklärt. **Fehlerbild:**
  `flush` mit dem Bildschirm-Löschen vermengt („sammelt und cleart
  dann alles") — das Wort „leeren" war doppelt belegt (Bildschirm
  gegen Mappe); der Zweck der Prefix-Werte 224/0 unklar („für was habe
  ich die?"). **Hilfe:** WhatsApp-Bild (cout tippt den Entwurf, flush
  drückt Senden, endl ist Enter mit Auto-Senden), 224/0 als „Achtung,
  Durchsage"-Ankündigung samt Pflicht zum zweiten _getch gegen
  liegengebliebene Geistertasten (Anker: das liegengebliebene \n bei
  cin). Nachgang: die Geistertasten-Folge im Kern selbst formuliert
  („der nächste Lesevorgang bekäme den falschen Wert in iKey") — die
  Ursache dabei an der Variablen-Adresse verortet statt in der
  Tastatur-Warteschlange; Auflösung über das Bild der Warteschlange,
  aus der jedes _getch nur den vordersten Wert nimmt. Zur
  flush-Kontrollfrage kam „der Befehl würde gelöscht, aber die Message
  kommt noch" (Diktat, mehrdeutig) — die Hälfte „kommt später noch an"
  stimmt; klargestellt, dass dabei nichts verloren geht: Der Entwurf
  wartet und reist mit dem nächsten Auto-Senden mit. Nach einer Pause
  das Ansammeln-Modell selbst sauber formuliert (Container füllt sich,
  gesendet erst bei endl oder flush) und die Restlücke präzise benannt:
  Unterschied endl gegen flush — Vermutung „flush macht mehr", richtig
  ist das Gegenteil. Auflösung: endl = "\n" + flush, flush sendet nur;
  ClearScreen darf gerade keinen Umbruch anhängen, weil der den frisch
  gesetzten Cursor eine Zeile nach unten schöbe.
- 2026-09-12 · Lane Defender M1, Abschluss-Siegel Console-Baustein
  (je ein Satz je Funktion, frei formuliert) — **Selbst:** ClearScreen
  fehlerfrei (leeren, Cursor an den Start, mit flush senden); das
  ReadKey-Konzept richtig (normale gegen Spezialtasten, Scan-Codes auf
  eigene Konstanten ummappen, Unbekanntes als I_KEY_UNKNOWN);
  eigenständig beschlossen, die M1-Arbeitszeit ab jetzt mit Grindstone
  zu tracken — deckt genau die Ist-Spalte des ZEITPLANs.
  **Fehlerbild:** InitConsole als „stoppt mein Programm automatisch"
  erklärt — Melden mit Entscheiden verwechselt (die Funktion gibt nur
  bool zurück, der Aufrufer entscheidet; derselbe Ebenen-Mix wie bei
  bool gegen Bits), dazu „guckt, ob die Konsole ausgeben kann" statt
  „stellt sie um"; im ReadKey-Satz iKey und iScanCode einmal verdreht
  (Konzept dahinter stimmte). **Hilfe:** Merksatz „Funktionen melden,
  Aufrufer entscheiden"; Dreizeiler-Ablauf zum Geradeziehen der
  Variablenrollen. Console.h/.cpp hatte er zu diesem Zeitpunkt bereits
  eigenständig in VS eingebunden und gebaut, ohne den Klickpfad zu
  brauchen.
- 2026-09-12 · Lane Defender M1, Entwurf Zeichentest-Szene (Entwurf
  vor Gerüst) — **Selbst:** über die Vorgabe hinaus einen eigenen,
  zweiten Test erfunden: ein Symbol läuft Tick für Tick eine Mini-Lane
  mit Wänden hinab, um die Stabilität beim Neuzeichnen zu prüfen —
  nimmt exakt die M2-Rendering-Situation vorweg; die Lane-Breite mit
  zwei Plätzen deckt sich ungeplant mit der beschlossenen
  Doppelzellbreite; C#-Brücke Console.SetCursorPosition selbst
  gezogen. **Fehlerbild:** das Symbol einzeln per Cursor setzen wollen
  statt des beschlossenen Ein-Puffer-Renderings (ganzer Frame als ein
  String, Cursor-Home, einmal senden); ein Feld-Array angesetzt, wo
  als Zustand eine einzige Zahl reicht. **Hilfe:** Merksatz „der
  Zustand ist die Zahl, das Bild wird jeden Tick frisch daraus
  gebaut"; Home-statt-Löschen als Flacker-Schutz aus den DECISIONS.
- 2026-09-13 · Lane Defender M1, Output-Umzug (erster eigener Header) —
  **Selbst:** die Datei-Trennung selbst eingefordert und mit der
  eigenen C#-Regel begründet (eine Zuständigkeit je Klasse → in C++ je
  .h/.cpp-Paar); die Kontrollfrage zu LoseLives richtig beantwortet
  (Spiellogik, keine Ausgabe) und es konsequent ganz entfernt statt es
  herrenlos liegen zu lassen; beide Dateien über VS angelegt
  (Projekteintrag automatisch); Default-Argumente beim Umzug korrekt
  nur im Header belassen. **Fehlerbild:** beim Ausschneiden
  Nachbarzeilen mitgerissen — das Console-Include und die
  LoseLives-Definition verschwanden still, und der Build blieb grün,
  weil die leere main nichts ruft („kompiliert ist nicht fertig" in
  neuer Form: Der Linker sucht nur Gerufenes); Includes zunächst
  weiter über die Console.h-Textkopie geliehen. **Hilfe:** Erklärung
  der stillen Grün-Falle; SAE-Köpfe und Summaries übernahm Claude —
  nach Isors berechtigter Rüge, sie standen fälschlich in seiner
  Aufgabenliste (Arbeitsteilung aus CODE_GUIDELINES).
- 2026-09-13 · Lane Defender M1, Zeichentest gebaut und gemessen —
  **Selbst:** Init-Guard mit Meldung und Fehler-Rückgabe allein, dazu
  unaufgefordert die Design-Frage nach benannten Exit-Codes (eigene
  Fehlerliste ab 1000) — nach Bewertung selbst auf eine lokale
  Konstante mit Wert 1 entschieden; die Array-Klammer-Position über
  den Compiler-Fehler gefunden; die Doppelschleifen-Struktur (Wände
  außen, zehnmal innen) stand im ersten Entwurf; das foreach nach der
  Zerlegung korrekt eingebaut; am laufenden Test die Schach-Doppelbreite
  selbst vermessen („braucht 2 Zellen") und daraus live ein
  Lane-Layout entworfen (Wand + vier Leerzellen, Figur mittig, Schuss
  zwei Zellen breit — als M2-Merker in der ROADMAP). **Fehlerbild:**
  `S_SYMBOL_CANDIDATES->length()` — das Array zerfiel still zum
  Pointer aufs erste Element, gemessen wurde die Textlänge von „A",
  die Schleife endete nach zwei Zeilen; die Bewerberliste zunächst als
  „je Rolle ein String" gebündelt und die Kommentar-Aufzählung als
  Unicode-Bauteile gedeutet; PrintMessage ohne zweites Argument — der
  Default machte je Symbol einen Umbruch; Überforderungs-Frust, als
  Meta-Umbauten und neuer Stoff sich stapelten („bin komplett
  draußen") — Auslöser war die Menge zugleich, nicht der Stoff.
  **Hilfe:** die foreach-Zeile zerlegt mit C#-Spiegel (foreach/in ↔
  for/Doppelpunkt); die Bewerberliste als Tabelle (drei Kandidaten je
  Rolle, einer gewinnt); Rest-Feinschliff (Lineal, Literal-Wände,
  ReadKey) übernahm Claude auf Zuruf; Step-für-Step-Modus mit
  Einzelvorlage je Schritt eingeführt.
- 2026-09-13 · Lane Defender M1, SymbolTest-Auslagerung (unaufgefordert,
  am Abschnittsende) — **Selbst:** die Test-Szene komplett
  selbstständig in ein eigenes Paar `SymbolTest.h`/`SymbolTest.cpp`
  ausgelagert — die Dateipaar-Regel vom Vormittag aus eigenem Antrieb
  angewandt und damit die Szenen-Struktur von M2 vorweggenommen; alle
  vier Includes der neuen .cpp selbst getragen (das Include-Fehlerbild
  trat nicht wieder auf); Prototyp samt Summary korrekt mitgezogen.
  **Fehlerbild:** die Exit-Konstante von main im SymbolTest-Header
  geparkt (fremde Zuständigkeit — die Utils-Falle im Kleinen), dadurch
  lieh sich der Header int32_t über die Include-Kette; der eigene
  Header fehlte als erster Include der .cpp (Signatur-Abgleich
  entfällt). **Hilfe:** beide Funde über Isors eigene Dateipaar-Regel
  erklärt, Rückverlegung und Köpfe im Kommentar-Pass durch Claude.
- 2026-09-13 · Lane Defender M1, Szenen-Zustandsautomat (Abend) —
  **Selbst:** enum class, switch und alle Szenen-Stubs eigenständig
  aufgesetzt (mündlicher Entwurf vorab korrekt); die
  Architektur-Anforderung selbst formuliert („main clean, Szenen
  gehören später zu eigenen Controllern") und damit das Melde-Muster
  begründet; beim Umbau in acht Einzel-Steps jede Bewegung selbst
  vollzogen, die Namenseingabe-Station nach Muster allein ergänzt und
  den Symbol-Test eigenständig konsistenter gelöst als vorgeschlagen
  (Szene meldet selbst „danach Menü" statt Sonderweg im case); die
  Pointer-Konzeptfrage präzise gestellt („immer neuer Inhalt — warum
  kein Pointer?"). **Fehlerbild:** Zustandsvariable im Header
  definiert (Include-Textkopie → Doppel-Definition beim Linken); das
  Shadowing ein zweites Mal (lokale Neu-Deklaration in main neben der
  globalen); im Exit-case Rückgabewert verfallen lassen und ohne break
  in default durchgefallen (beide bekannten Muster in einer Zeile);
  ChangeScene setzte anfangs die Hausnummer der Parameter-Kopie
  (toter Zettel nach Funktionsende); „Wert wechselt im Karton" mit
  „Ziel wechselt zwischen Kartons" verwechselt. **Hilfe:**
  Header-Regel („Zusagen, keine Kartons") und return-Regel („nur main
  beendet main") je an seinem Code; Muster A gegen B als Klickfrage
  mit Codebildern; Acht-Step-Führung auf seinen Wunsch („Step für
  Step, sonst komme ich nicht sauber weiter"); Widget zur
  Variable-gegen-Pointer-Unterscheidung.
- 2026-09-13 · Abend-Reflexion (Isors eigene Einschätzungen) —
  **Selbst:** die Acht-Step-Führung als „sehr leicht" bewertet und
  den eigenen Arbeitsmodus präzise formuliert (Korrekturen
  kleinschrittig; beim Neu-Bauen erst Aufbau-Gespräch, dann eigenes
  Gerüst, dann Einigung, Hilfe erst beim Festhängen); die eigenen
  Lücken exakt benannt — foreach „noch nicht drin, sieht abstrakt
  aus", Klassen-Syntax fehlt komplett (Hinterkopf-Bild von
  class/public:/private: vorhanden), Stern und Und-Zeichen „strengt
  extrem an" („wann existiert was, wann hole ich die Adresse, wann
  den Wert"); die Zeitlage selbst gemessen und offen angesprochen
  (10:22 h auf M1 gegen 6 h Schätzung, Grindstone) samt eigener
  Hypothese, dass spätere Meilensteine schneller laufen. **Hilfe:**
  Einordnung der Zeit (Einmal-Lernkosten in M1, Budget-Polster,
  Schnittlinien als Vorsorge — entschieden wird am M2-Trend); Rüge an
  Claude angenommen: beim Zeichentest die Wunsch-Symbole nicht zuerst
  getestet — als Arbeitsregel in Claudes Gedächtnis übernommen.
- 2026-09-14 · Lane Defender M1, Aufbau-Gespräch Hauptmenü — **Selbst:**
  die Menü-Architektur eigenständig entworfen: Output als reiner
  Zeichner („bekommt Was und Wo, holt sich nichts"), Trennung von
  Logik und Darstellung, je Szene eine eigene Einheit — knüpft an den
  eigenen „main clean"-Satz vom 13.09. an; Ein-Puffer fürs Menü selbst
  bestätigt und den Zeichenweg der übrigen Szenen bewusst offen
  gelassen („entscheiden wir je Szene"); die Titelwahl pragmatisch an
  der Terminalbreite entschieden (Blockschrift 128 Zeichen verworfen,
  Linien-Fassung ~72 gewählt — Linien-Schrift-Beschluss bleibt gültig).
  **Fehlerbild:** „Klasse" als Default-Baustein aus der C#-Gewohnheit
  (Klassen-Syntax laut eigener Reflexion vom 13.09. noch nicht da; V1
  bleibt beim Dateipaar-Muster des Bestands); den Auswahl-Marker per
  SetCursor setzen wollen — zweite Auflage des Einzel-Cursor-Musters
  vom Zeichentest-Entwurf (12.09.), der Merksatz „Zustand ist die
  Zahl, das Bild wird frisch daraus gebaut" ist noch nicht verankert.
  **Hilfe:** Vergleichs-Diagramm Entwurf gegen Bestand (main / MainMenu
  / Output / Console); SetCursor-Vorschau als Escape-Text-Erklärung;
  Marker-im-Frame statt Cursor-Sprung eingeordnet.
- 2026-09-14 · C++-Unterricht Chapter 1.4–2.1 (Stoff nur gehört, Folien
  als Screenshots nachgereicht: true/false, Systems Hungarian, Strings,
  abstrakte Datentypen, Initialisierung, Von-Neumann) — **Selbst:** den
  Großteil als bereits vorgearbeitet eingeordnet (.h/.cpp, Klassen,
  struct); die eigenen Lücken präzise markiert (typedef offen, union
  halb, Initialisierungsformen nicht auswendig); für typedef die
  richtige Brücke selbst gebildet („wichtig über mehrere
  Betriebssysteme"); Architektur-Theorie bewusst niedrig priorisiert,
  Fokus auf Lane Defender gesetzt. **Fehlerbild:** union als „enum, bei
  dem ich die Datentypen verändern kann" gedeutet — zwei unverwandte
  Bausteine über das ähnliche Stichwort verknüpft (Muster vom
  2026-09-08: bekanntes Wort auf neue Bedeutung gelesen); dazu
  Entmutigung, weil die Viewer-Bibliothek in C geschrieben ist („noch
  eine Sprache"). **Hilfe:** Speicher-Widget struct (nebeneinander)
  gegen union (dieselben 4 Bytes, zwei Lesarten; f = 1.0f → i liest
  1065353216) samt Abgrenzung zu enum; typedef/using an Unreals int32
  angebunden; Initialisierung auf zwei Regeln verkürzt (`int k = 1337;`
  schreiben, uninitialisiert = Müll) statt Liste lernen; zwei
  Folienfehler benannt (`INT_MAX == true` ist false — ungleich 0 zählt
  nur als Bedingung wahr; sz-Präfix gehört zu `const char*`, nicht
  `std::string`); C als aus C++ direkt aufrufbar eingeordnet, GLSL als
  einzige echte Zusatzsprache.
- 2026-09-18 · Lane Defender M1, Menü-Frame allein gebaut (zwischen den
  Sessions, 14.–18.09.) — **Selbst:** `MainMenu.h`/`.cpp` eigenständig
  angelegt und den Ein-Puffer-Frame über Get-Funktionen komponiert
  (Titel, Start- und Exit-Button als Bausteine, GetMainMenuScene setzt
  zusammen); Raw-String-Literale selbst gefunden und damit das
  angekündigte Backslash-Problem des ASCII-Titels gelöst, bevor Claudes
  escaped Array nötig war; Start/Exit ungefragt gleich als
  Linien-Schrift-Blöcke; `BuildEmptyNextline` als eigener Helfer; den
  Rechts-Versatz des Titels selbst entdeckt, eingegrenzt
  (LaneDefender.cpp geprüft, ClearScreen als Verdacht benannt) und zur
  Diskussion gestellt statt drüberzubauen. **Fehlerbild:**
  VS-Auto-Einrückung im Raw-String übernommen (Tabs — der Raw-String
  nimmt sie wörtlich, Ursache des Versatzes), Verdacht stattdessen bei
  der Konsolen-Technik; Off-by-one in `BuildEmptyNextline` (`i <= n`
  liefert n+1 Zeilen); `PrintMainMenu` in Output gebaut — der Zeichner
  kennt damit eine konkrete Szene, gegen den eigenen Satz „Output ist
  nur der Zeichner"; eigener Header erneut nicht erster Include; das
  Flacker-Modell „ganze Page neu = flackert" (dritter Anlauf zum
  Einzel-Cursor — Home-statt-Löschen ist als Flacker-Lösung noch nicht
  verankert). **Hilfe:** Tab-Sprung am Spaltenraster samt
  View-White-Space-Handgriff; Clear-gegen-Überschreiben als
  Frame-Folge visualisiert; Block-Zentrierung als Padding-Rechnung auf
  die 120er-Breite statt SetCursor; Umbau-Pfad benannt (Szene zieht
  nach MainMenu, Output wird wieder generisch).
- 2026-09-18 · Lane Defender M1, Rückfragen zum Feinschliff —
  **Selbst:** die Grenze der Literal-Regel eigenständig hinterfragt
  („ist die 1 im Schleifenkopf eine Magic Number?") und den
  Off-by-one-Fix davor allein gezogen (Schleifenstart auf 1); die
  Zuständigkeit des Automaten aktiv geklärt („gehört RunMainMenuScene
  nicht zur State Machine in LaneDefender.cpp?") statt den
  vorgeschlagenen Umzug blind auszuführen. **Hilfe:** Faustregel „eine
  Zahl braucht einen Namen, wenn der Name mehr sagt als die Zahl";
  Schalter-gegen-Station-Trennung, belegt am eigenen
  SymbolTest-Präzedenzfall vom 13.09.
- 2026-09-18 · Lane Defender M1, Szenen-Umzug und Include-Detektiv —
  **Selbst:** `RunMainMenuScene` eigenständig nach MainMenu verschoben
  und dafür `LaneDefender.h` in MainMenu.h selbst als nötig erkannt
  (das Enum im Prototyp); die ReadKey-Herkunftsfrage allein aufgelöst —
  Hypothese gebildet (Console), Console.h included, Build bestätigt:
  erste eigene Include-Ketten-Analyse, das Leih-Fehlerbild vom 13.09.
  trat nicht wieder auf; nebenbei das Szenen-Enum eigenständig auf
  `uint8_t` umgestellt. **Fehlerbild:** der alte Stub-Prototyp blieb
  doppelt in LaneDefender.h stehen, und LaneDefender.cpp rief die
  Szene weiter über diesen Alt-Prototyp, statt MainMenu.h zu includen —
  das Leih-Muster eine Ebene höher (Prototyp statt Include); der
  PrintMainMenu-Rückbau war nicht zu Ende gezogen. **Hilfe:** Regel
  „jede Datei includet selbst, was sie benutzt"; Restaufräumen durch
  Claude (Prototyp-Doppel raus, PrintMainMenu entfernt, Include-Gruppen
  geordnet, Summaries nachgezogen), /W4-Build grün.
- 2026-09-18 · Lane Defender M1, Einstieg Auswahl-Schleife —
  **Selbst:** die eigene Render-Idee (nur den geänderten Bereich
  löschen und neu zeichnen) klar formuliert und aktiv zur Prüfung
  gestellt („oder liege ich da falsch?") statt sie still einzubauen;
  den Transfer zur späteren Spielersteuerung selbst gezogen — der
  Instinkt trifft eine echte Technik (dirty rectangles, ncurses).
  **Fehlerbild:** das Flacker-Modell „alles neu zeichnen = Flackern"
  hielt sich im vierten Anlauf (Löschen als eigentliche Flacker-Quelle
  noch nicht verankert); dazu die Annahme, Teil-Zeichnen mache
  Bewegung flüssiger — Konsolen-Bewegung ist aber zellweise, und der
  Voll-Frame liegt weit unter dem Refresh-Budget. **Hilfe:**
  Zell-Zeitachse Löschen-gegen-Überschreiben als Widget; Kernsatz
  „gleiches Zeichen erneut gezeichnet ist unsichtbar — sichtbar ändert
  sich nur die Diff-Zelle"; Kostenrechnung 3600 Zeichen ≪ 1 ms gegen
  16,7 ms Terminal-Takt; Einordnung, wann Diff-Senden wirklich lohnt
  (langsame Leitung, gemessene Ruckler).
- 2026-09-18 · Lane Defender M1, Gerüst der Auswahl-Schleife —
  **Selbst:** die case-Syntax nach dem Anker am eigenen Automaten
  allein repariert (feste Kandidaten statt Variable hinter case); die
  Controller-Schleife mit ReadKey, switch und Druck je Richtungstaste
  gebaut; den Umlauf eigenständig versucht (zweimal ↑ wird über die
  gemerkte Vorgängertaste zu ↓); die Sprite-Frage selbst erkannt und
  offen gestellt statt die Doppel-Sprite-Lösung still zu bauen.
  **Fehlerbild:** der Zustand ist der Tastencode statt der
  Auswahl-Zahl (Parameter heißen …KeyValue, gedruckt wird je Taste,
  der Umlauf braucht darum die Tastengeschichte); `GetMainMenuScene`
  in drei Fassungen — Header ein Parameter, Definition zwei, Aufruf
  ein Argument: die Versprechen-gegen-Lieferung-Familie vom 11.09.,
  diesmal als Linker-Fehler; „theoretisch geht es" ohne Build
  gemeldet. **Hilfe:** die drei Indizien auf die fehlende Auswahl-Zahl
  zurückgeführt; Platzhalter-Verfahren als Marker-Option neben
  Doppel-Sprite und Index-Konstante vorgelegt, Entscheidung bei Isor.
- 2026-09-19 · Lane Defender M1, Marker-Optik entschieden —
  **Selbst:** die Darstellungsfrage selbst aufgeworfen, bevor gebaut
  wurde („erst entscheiden, wie wir es darstellen — sonst sind die
  Funktionen komplett anders"), mit eigenen Vorschlägen (Balken,
  großer Pfeil); Entscheidung: Balken unter dem gewählten Button plus
  gelbe Färbung — der eigene Balken-Vorschlag, kombiniert.
  **Fehlerbild:** der find-/Index-Baustein vom Vortag trug nur
  minimal — String als nummerierte Zellreihe samt npos war als Bild
  erklärt, blieb aber wackelig; durch die Marker-Entscheidung entfällt
  das Verfahren ohnehin. **Hilfe:** vier Optik-Kandidaten als
  Konsolen-Mockups mit Bau-Preis vorgelegt (Balken · Farbe · Pfeil ·
  Rahmen), Empfehlung auf Isors eigenem Balken-Vorschlag; Hinweis,
  dass die Wahl den `>`-Beschluss vom 12.09. legitim überholt
  (Linien-Schrift kam später) — DECISIONS-Eintrag folgt beim Sichern.
- 2026-09-19 · Lane Defender M1, Auswahl-Schleife läuft erstmals —
  **Selbst:** eigene Abstraktion `AddSelectedMarker(bool, string)`
  erfunden und in beide Getter eingebaut („später nur eine Methode");
  den kompletten Schleifen-Refactor umgesetzt und die Fälle ↓/Enter/
  ESC/T selbstständig gespiegelt; den VS-Encoding-Dialog nach
  Anleitung gemeistert (UTF-8 ohne Signatur); Balken-Konstanten selbst
  getippt (Zentrierung dann von Claude ausgezählt: 47+25, 51+18).
  **Fehlerbild:** Loch in der eigenen Abstraktion — die gemeinsame
  Methode hängt fest den Start-Balken an, was je Aufrufer verschieden
  ist, kam nicht als Parameter mit; beim Spiegeln des Umlaufs das
  Vergleichszeichen nicht mitgedreht (`<` statt `>` nach dem ++);
  kein Modell für Terminal-Scroll — Frame füllte mit dem
  PrintMessage-Extra-`\n` exakt die 30 Terminal-Zeilen, jeder Frame
  schob um eins und Home zielte daneben. **Hilfe:** Merksatz „was
  sich je Aufrufer unterscheidet, wird Parameter"; Zeilen-Budget als
  Tabelle vorgerechnet (29+1 gegen 30), Regel „nie über den unteren
  Rand schreiben" mit drei Handgriffen (bNextLine false, Luft 6→4,
  Cursor verstecken); Fenster-Wächter als Härtungspunkt vorgemerkt.
- 2026-09-19 · Lane Defender M1, klebender Balken und Zellen-Gedächtnis —
  **Selbst:** die drei Scroll-Handgriffe, den ↓-Umlauf und die
  Enter-Verzweigung eigenständig umgesetzt; das Fehlverhalten präzise
  beschrieben und eine eigene Hypothese samt Gegenrede formuliert
  („String wird doch jedes Mal neu gebaut") — die Gegenrede war
  richtig. **Fehlerbild:** Zustand im falschen Ort vermutet (String
  statt Terminal) — das Modell „nicht geschriebene Zellen behalten
  ihren Inhalt" fehlte als Kehrseite der Flacker-Lektion; die
  Leerzeile des else-Zweigs schreibt null Zellen, der alte Balken
  blieb stehen. **Hilfe:** Kehrseiten-Merksatz „der Bildschirm ist
  ein Zellen-Gedächtnis — stehen bleibt, was du nicht schreibst;
  Löschen ist Schreiben von Leerzeichen"; Putz-Zeile (72 Leerzeichen)
  als Konstante ausgezählt, Umbau auf den dritten Parameter samt
  else-Putz an Isor übergeben.
- 2026-09-19 · Lane Defender M1, Beeps und der Weg zum Sound-Paar —
  **Selbst:** den dritten Parameter samt beiden Aufrufen allein fertig
  gebaut (Falsch-Balken-Bug damit selbst erledigt); WinAPI-`Beep` auf
  eigene Faust gefunden und in die cases eingebaut; die eigenen
  Literale sofort als Magic Numbers erkannt (SAE-Regel griff von
  allein) und daraus selbstständig den richtigen Schnitt abgeleitet —
  eigenes Header/CPP-Paar mit Funktionen je Ton-Bedeutung, bewusst
  ohne Klasse („kein Zustand"): das Output-Muster vom 13.09. aus
  eigenem Antrieb wiedererkannt und übertragen. **Fehlerbild:**
  `windows.h` direkt in MainMenu.cpp gezogen (Schichten-Regel „WinAPI
  wohnt im .cpp der Technik-Schicht" noch nicht verankert — Console
  macht es vor); Ton-Dauern ohne Blockade-Bewusstsein gewählt (Beep
  blockiert 200–250 ms je Tastendruck). **Hilfe:** Benennung nach
  Bedeutung statt Ton (PlayMenuMoveSound statt BeepHigh) mit dem
  Ein-Datei-Argument; Zahlen-Rat 50–80 ms und 200–400 Hz;
  Datei-Namen und Konstanten-Muster vorgeschlagen, Isor tippt.
- 2026-09-19 · Lane Defender M1, Sound-Paar fertig und Include-Frage —
  **Selbst:** Sound.h/Sound.cpp komplett allein gebaut — Namen nach
  Bedeutung übernommen, alle acht Zahlen als Konstanten, Fehler-Sound
  als eigene zweistufige Idee („dü-dü", zwei fallende Beeps),
  `windows.h` selbst aus MainMenu.cpp entfernt, default-Fall
  eigenständig mit PlayErrorSound versorgt; die Include-Ordnung aus
  eigenem Antrieb hinterfragt, Vermutung fast richtig (eigene Header
  vor Standard — nur die Stufe „die EIGENE .h zuerst" fehlte).
  **Fehlerbild:** Begriff „zwei Klassen" für ein Datei-Paar mit
  freien Funktionen (Terminologie fürs Verteidigen); ein geliehenes
  Include (MainMenu.h nutzt int32_t über LaneDefender.h) — sonst
  war die Include-Lage entgegen seinem „Knoten"-Gefühl sauber.
  **Hilfe:** Drei-Gruppen-Regel mit Begründung „eigene .h zuerst als
  Selbstständigkeits-Test"; Unterscheidung Redundanz (harmlos) gegen
  Leihen (gefährlich); Review-Pass durch Claude (Datei-Köpfe,
  Summaries, Kosmetik, cstdint), Prüf-Build grün ohne Warnungen.
- 2026-09-19 · Lane Defender M1, Standortbestimmung an der Baustein-Grenze —
  **Selbst:** eigene Zwischenbilanz formuliert: Header/CPP-Modell
  sitzt („im Header steht das Versprochene, die Definition wohnt im
  CPP"), eigene Konstanten-Praxis (alles ins .cpp) selbst zur Prüfung
  gestellt — sie war richtig; offene Baustellen selbst benannt
  (Console.cpp-Innenleben nur grob → M7-Verstehens-Runde; Pointer/
  Referenzen werden mit den Klassen ernst) und vorausgedacht, dass
  der Name zum Player-Objekt gehört. **Fehlerbild:** Meilenstein-
  Modell „jedes M = eine Szene" (M1 ist das Gerüst samt aller
  Rahmen-Szenen, M2–M6 füllen die Game-Szene) — Überblick war weg;
  Unsicherheit global-gegen-const (Gefahr ist Veränderlichkeit, nicht
  Sichtbarkeit — eigenes 13.09.-Erlebnis als Beleg gezeigt).
  **Hilfe:** M1–M7-Tabelle; Schaufenster-Regel für Konstanten
  (Nutzerzahl entscheidet, const im .cpp ist datei-sichtbar);
  Merksatz „Werte dürfen global sein, Zustand wohnt lokal oder im
  Objekt"; Wechsel in den Design-Abschnitt Namenseingabe empfohlen.
- 2026-09-19 · Lane Defender M1, Design der Namenseingabe —
  **Selbst:** eigenen Screen-Entwurf als Paint-Skizze geliefert
  (Dialogfenster-Metapher, Regeln vor dem Fehler, Fehlerzeile am
  Feld, Button-Zeile unten) und die Implementierungsfrage bewusst
  hinter das Design gestellt; das Unbehagen am zweiphasigen Ablauf
  präzise artikuliert („man müsste wählen können, ob man im Feld
  ist") — das ist der Kern des beschlossenen Fokus-Modells; vor dem
  Kippen des getline-Beschlusses von sich aus die Sicherheitsfrage
  gestellt („machen wir gerade etwas kaputt?") — Beschluss-Hygiene
  aus eigenem Antrieb. **Fehlerbild:** Rot als Fehlerfarbe erneut
  vorgeschlagen, ohne die 12.09.-Verwerfung präsent zu haben —
  diesmal trug allerdings das neue Zwei-Signale-Argument, und der
  Vorschlag wurde mit Grund angenommen statt wiederholt abgelehnt;
  Unsicherheit, wie das Fenster in Code entsteht („Array oder
  Schleife?" — es ist derselbe statische Raw-String-Block wie beim
  Menü). **Hilfe:** getline-gegen-Selbst-Zeichnen als
  Tastatur-Besitz-Frage erklärt (modal: die Konsole hält die
  Tastatur, bis Enter fällt); Verlust-Bilanz als Tabelle (drei
  Schutzaufgaben von getline, drei benannte Nachfolger; Preis nur
  Backspace statt Zeilen-Editing); Fokus-Modell als Diagramm,
  Layout mit Zahlen (Fenster 62 Spalten, Zeilen-Budget der 30).
- 2026-09-19 · Lane Defender M1, Solo-Umbau vor der Namenseingabe —
  **Selbst:** parallel zur Doku-Runde allein umgebaut: `S_COLOR_RED`
  korrekt angelegt (samt hellem 91er-Code aus der Design-Runde),
  MainMenu aus eigenem Antrieb auf MainMenuScene umbenannt
  (Konsistenz-Naming) und die NameInput-Szene in ihr eigenes Paar
  gezogen — diesmal **ohne** das Leih-Fehlerbild vom 13./18.09.:
  alter Prototyp raus, Stub raus, alle Includes nachgezogen, eigene
  .h zuerst; die Baureihenfolge selbst richtig eingeschätzt
  (SetCursorPosition vor dem Szenen-Bau). **Fehlerbild:** beim
  Umbenennen die `File:`-Zeilen der Datei-Köpfe nicht nachgezogen
  und die neuen Dateien ohne Köpfe angelegt — der Kommentar-Pass
  fing es ab, wofür er da ist. **Hilfe:** Kommentar-Pass durch
  Claude (File-Zeilen, Köpfe, History, Include-Ordnung in main).
- 2026-09-19 · Lane Defender M1, SetCursorPosition und die Anatomie
  der Escape-Sequenzen — **Selbst:** die Funktion nach Vorlage allein
  gebaut und mit eigenem Testaufruf (5,10 + X) verifiziert; dann
  nicht weitergerannt, sondern aktiv um Tiefe gebeten („ich möchte
  den Code einen Tick besser verstehen") — Verstehen vor Tempo aus
  eigenem Antrieb; das Semikolon als Trenner selbst richtig
  gedeutet. **Fehlerbild:** `\x1b` als „Flush-Befehl" gelesen (es
  ist ein einzelnes Zeichen, Nummer 27 — dieselbe wie die eigene
  I_KEY_ESCAPE-Konstante), die Klammer als Zahlen-Lese-Helfer, das
  `H` als Abschlusszeichen — das Verb-Konzept fehlte (Argumente
  zuerst, Befehlsbuchstabe zuletzt, erster Buchstabe beendet die
  Sequenz); flush als Absender statt als Puffer-Leerung. **Hilfe:**
  Anatomie-Zerlegung als Bild, Decoder-Tabelle der eigenen
  Console.h-Konstanten (m/H/J/l als Verben), ESC-Taste-27-Anker.
  **Zweite Runde (Selbst):** die Anatomie korrekt in eigenen Worten
  rekonstruiert und die richtige Anschlussfrage gestellt („woher
  weiß die Konsole, dass m Farbe heißt?") samt eigener
  Mapping-Vermutung — der Verdacht, das hänge mit der noch unklaren
  Console.cpp zusammen, stimmte exakt. **Fehlerbild:** das
  Wörterbuch im eigenen Code vermutet statt im Terminal; die
  Konstanten für Definitionen gehalten (sie sind Vokabelkarten).
  **Hilfe:** Dolmetscher-Modell als Pipeline-Bild (Terminal führt
  intern einen switch über den Verb-Buchstaben — dasselbe Konstrukt
  wie der eigene Szenen-switch); VT100/ANSI-Standard von 1978 als
  Herkunft; InitConsole als Dolmetscher-Einschalter erkannt — die
  halbe Console.cpp ist damit verstanden, offen bleibt die
  Lese-Seite (ReadKey/_getch) für den M7-Termin.
- 2026-09-19 · Lane Defender M1, Fenster-Rahmen per Schleife —
  **Selbst:** nach zwei Anläufen die Zerlegung in drei Zeilen-Typen
  übernommen und sauber umgesetzt (drei kleine Get-Bauer plus ein
  Stapler, FRAME_OFFSET bei der Höhe richtig eingesetzt); das
  Versatz-Problem präzise beschrieben und Hilfe geholt, statt zu
  raten. **Fehlerbild:** erster Rahmen-Wurf in Einzelzell-Logik
  (Doppel-Inkrement im Schleifenrumpf, unerreichbare
  x==Ende-Bedingung bei <-Schleife — Zaunpfahl, Ecken/Kanten-Rollen
  vermischt); SetCursorPosition als Fenster-Platzierer gedacht —
  die Regel „\n springt auf Spalte 1, nur die erste Zeile beginnt
  am Cursor" fehlte; die (5,10)-Testzeile blieb trotz Ansage
  liegen und wurde zur Versatz-Ursache. **Hilfe:** Drei-Zeilen-
  Typen-Rezept als Bild mit Zaunpfahl-Zahlen; Merksatz „was sich
  wiederholt, kommt in die Schleife — was einmal passiert, davor
  oder dahinter"; \n-Spalte-1-Regel mit Bild; Ein-Byte-Grenze von
  std::string(n, zeichen) erklärt (UTF-8-Striche brauchen die
  Schleife, Leerzeichen nicht); Positions- gegen Größen-Konstanten
  getrennt (Isors Inhalts-Konstanten bleiben, fenster-relativ
  empfohlen).
- 2026-09-19 · Lane Defender M1, Textzeilen-Bauer und Autopilot-Stopp —
  **Selbst:** den Fenster-Versatz sauber gemeldet statt zu raten;
  Angleichen/Polster/Naming bewusst delegiert („Naming ist nicht
  meine Stärke" — Selbsteinschätzung); den SetCursor-statt-Polster-
  Einwand vertreten und den Anker-Gegenbeleg akzeptiert; beim zu
  kompakten Dreifach-Ausdruck sofort Einspruch erhoben (eigener
  Ein-Schritt-je-Zeile-Stil eingefordert) und bei static_cast aktiv
  nachgefragt; GetMessageWindowTextRow danach fehlerfrei gebaut
  (Cast, Guard, Zusammenbau); am Ende den eigenen Autopilot bemerkt
  und benannt — Metakognition statt Weitertippen. **Fehlerbild:**
  SetCursorPosition erneut als Layout-Werkzeug gedacht (dritter
  Anlauf der Einzel-Cursor-Idee — der Ein-Puffer-Anker musste
  wieder gezeigt werden); „alles gebaut" gemeldet, als erst eines
  von drei Stücken stand; interne Helfer erneut in den Header
  gestellt (Schaufenster-Regel frisch, greift noch nicht von
  selbst). **Hilfe:** Anker-Zitat der Padding-Entscheidung vom
  18.09.; size_t/Unsigned-Kippen mit Zahlenbeispiel und
  static_cast als „suchbare Unterschrift"; Text-Konstanten
  ausgezählt geliefert; Verteiler-Gerüst mit einem vorgemachten
  Fall; Schnitt-Empfehlung beim Autopilot-Signal statt Durchziehen.
- 2026-09-19 · Lane Defender M1, statischer Namenseingabe-Screen steht —
  **Selbst:** nach dem Autopilot-Stopp bewusst „weiter" entschieden
  und gezielt um ein Bild gebeten; die Sinnfrage zum Textzeilen-Bauer
  gestellt und die richtige Lesart selbst formuliert („Text rein,
  Rest auffüllen"); den Verteiler halb gebaut, bevor Stück 1 stand,
  mit gutem DRY-Instinkt (TextRow auch für die Trennlinie — an der
  Byte-Falle gescheitert, Instinkt trotzdem richtig); Screen
  fertiggestellt, rechter Rand bündig; die überzählige Zwischenzeile
  selbst bemerkt und die Suche begonnen. **Fehlerbild:** vierter
  SetCursor-Reflex, diesmal als Welten-Vermischung erkannt
  („Bildschirm überschreiben" gegen „String anhängen" — Fließband-
  Bild); die Byte-Falle live erlebt (length() zählt Bytes: Striche
  wiegen 3 → Füllung 0 → Randloch), trotz ASCII-Kommentar über den
  Konstanten; im Verteiler unabhängige ifs plus bedingungslose
  Leerzeile (zwei Zeilen je Treffer-Runde — die gelobte Luftigkeit
  war der Bug) und Schleife 0-basiert gegen fensterzeilen-basierte
  Konstanten (alles zwei Zeilen tiefer). **Hilfe:**
  Vorher/Nachher-Bild mit Zeilenkarte; Runden-Tabelle; Drei-Sorten-
  Leerzeichen-Tabelle; Byte-Rechnung am Fall; Grundsatz „jede Runde
  hängt genau eine Zeile an — die Leerzeile ist der Sonst-Fall";
  Luftigkeit als Design-Regler statt Bug angeboten.
- 2026-09-19 · Lane Defender M1, Feinschliff-Runde zum Tagesende —
  **Selbst:** die überzählige Zwischenzeile am Bild selbst bemerkt;
  das Unbehagen an der Aufteilung geäußert und das Balance-Urteil
  nach Erklärung mitgetragen; die Zeilen-Umverteilung selbst
  eingetragen, bevor Claude sie anfasste; die Schreiblinien-Frage
  selbst aufgeworfen (blinkt der Cursor auf einem Slot überhaupt
  sichtbar?) — ein Laufzeit-Risiko im statischen Bau vorausgesehen,
  die robuste Formular-Lösung kam aus seinem Einwand; die restlichen
  Statik-Stücke bewusst delegiert und den Schnitt zum /harness:ende
  selbst gesetzt. **Fehlerbild:** eine ungenutzte Strich-Konstante
  angelegt, die durch den Textzeilen-Bauer gelaufen wäre
  (Byte-Falle im zweiten Anlauf — als Muster benannt);
  Unsicherheit, was die Rückgängig-Schaltfläche der App bedeutet
  (bot an, Claudes Fix zurückzunehmen). **Hilfe:** Kopflastigkeit
  als Benennung fürs Bauchgefühl (Zeilen-Bilanz 1 oben gegen 4
  unten); Umbau durch Claude auf Zuruf (Balance-Konstanten waren
  schon Isors, kurze Trennlinie mit Rand-Rechnung, Schreiblinie,
  Button-Zeile mit 103er-Füllung); Label-Empfehlung Confirm statt
  Start Game mit Begründung.
- 2026-09-19 · Lane Defender M1, Eigenversuch Steuerungs-Schleife der
  Namenseingabe — **Selbst:** die komplette Auswahl-Schleife ohne
  Gerüst nach dem Hauptmenü-Muster gebaut (while/ReadKey/switch,
  Auswahl-Konstanten 0–2, Sound je Fall, InputIsValid und
  ClearNameInput im Header versprochen); das Dreieck-Fokusmodell
  selbst erdacht (hoch/runter nur Feld↔Confirm, links/rechts nur
  Confirm↔Back); den Schnellweg Enter→Confirm aus den DECISIONS
  eingebaut; die WASD-Tipp-Kollision selbst entdeckt, bevor Claude
  sie nannte; Gelb als Fokusfarbe nach Zahlen- und Bildvergleich
  bestätigt (Grün verworfen — Rot-Grün-Paar mit der Fehlerfarbe).
  **Fehlerbild:** switch-Fallthrough unbekannt — zwei fehlende
  breaks (Rechts-Fall läuft in Enter weiter, Enter-Sonst-Zweig in
  default), die Warnung C26819 als „fehlendes default" gedeutet;
  das Dreieck als +1/−1 mit Klemmen auf der Zahlenlinie gebaut,
  wodurch links/rechts das Feld verlassen; fehlendes else lässt
  den Fehlerpfad auch bei gültiger Eingabe laufen; Funktionsname
  ohne Klammern in der Bedingung (prüft die Adresse, nicht die
  Antwort); Confirm zielt auf GS_GAME statt GS_TUTORIAL — die
  Zwischenszene des eigenen Automaten übersprungen; der
  Einmal-Druck vor der Schleife statt Home-Frame je Tastendruck.
  **Hilfe:** Fallthrough am eigenen Code erklärt (Korridor-Bild
  samt Spur „Taste → startet das Spiel"); Dreieck gegen
  Zahlenlinie als Bild; TODO-Marken an alle Fundstellen;
  Arrow-Tasten als kollisionsfreie Feld-Navigation benannt
  (eigene Codes ab 1000, nie tippbar).
- 2026-09-19 · Lane Defender M1, erste eigene C++-Klasse (CPlayer) —
  **Selbst:** die Ablage-Frage selbst aufgemacht und für die
  Mini-Klasse jetzt entschieden (gegen Claudes String-Empfehlung, mit
  eigener Begründung „einmal richtig angehen"); Player.h nach Gerüst
  fehlerfrei getippt; den .cpp-Versuch ungefragt gestartet, bevor die
  Erklärung da war; ein eigenes Steuerungs-Modell vorgeschlagen
  (Enter als einziger Ausgang aus dem Feld, ↑/W zurück) und
  Step-by-Step-Arbeit für sich eingefordert. **Fehlerbild:**
  C#-Reflex im .cpp — Klassenblock samt public: erneut aufgemacht
  statt freier Körper mit Nachnamen (dazu falscher Klassenname
  Player statt CPlayer); Rückgabetyp weggelassen; die Signaturen
  beider Methoden zu einer vermischt (GetName mit SetName-Parameter);
  Include-Tippfehler <strring> und unnötiges <cstdint>; der
  +1/−1-TODO blieb unverständlich, bis die Zahlenlinie gegen sein
  Fokus-Modell erklärt war. **Hilfe:** Versprechen-und-Bau-Muster als
  Bild an CExample (Nachname orange, wanderndes const blau);
  Brücke zu den freien Funktionen, die er schon trennt;
  Fehlermeldungs-Decoder für die drei typischen Compiler-Meldungen;
  Datei-Köpfe und Summaries von Claude nachgetragen. **Nachtrag im
  selben Zug:** zweiter Anlauf saß — beide Körper korrekt (freie
  Körper, Nachname, Signaturen, wanderndes const); die const-Frage
  („nach den Klammern — ist das ein Cast?") selbst präzise gestellt,
  Drei-Zuhause-Antwort samt const-Referenz-Nutzen nachvollzogen;
  Kuriosum CPlayer:: auch vor den Membern (legal, aber unnötig) als
  Stilpunkt erklärt und von Isor selbst bereinigt; VS-Editor-Puffer überschrieb Claudes Datei-Kopf
  in Player.h beim Speichern (Editor-gegen-Platte-Falle, erklärt).
- 2026-09-19 · Lane Defender M1, Schritt 2 — Verschachtelungs-Falle —
  **Selbst:** die Verwirrung sofort gemeldet und die eigene Idee klar
  beschrieben (switch im switch, „damit ich unten aussuchen kann"),
  statt still weiterzubauen. **Fehlerbild:** den ganzen Dialog-Fluss
  in einem einzigen Tastendruck behandeln wollen — innerer switch auf
  dieselbe Taste im Enter-Fall (sieht immer nur Enter, alle inneren
  cases toter Code); äußere Verzweigung wieder auf die Taste statt
  auf den Fokus; Kern-Lücke: dass die while-Schleife je Runde genau
  eine Taste verarbeitet und der Zustand das Wissen in die nächste
  Runde trägt. **Hilfe:** Karussell-Bild (Zeichnen → eine Taste lesen
  → Fokus → kleine Reaktion) plus Filmstreifen über drei Runden;
  Anker an seinen eigenen Szenen-Automaten in main (Szenen schachteln
  sich auch nicht ineinander); Gerüst zum Selbsttippen mit
  vorgemachtem Enter-Fall. **Nachtrag:** Gerüst gefüllt und alle
  Review-Funde in zwei Runden selbst gefixt; der Fallthrough entstand
  beim Füllen zweimal neu (Enter-Fall im Feld ohne break; im
  Button-Enter das falsche break gelöscht, nachdem der
  Kosmetik-Hinweis „break nach return ist tot" zu weit ausgelegt
  wurde) — Faustregel gesetzt: jeder case endet auf jedem Weg mit
  break oder return. Eigenständige Design-Überlegung: den Fehlerton
  im Feld-default bewusst gestrichen, weil Buchstaben dort später
  Tipp-Eingaben sind — Vorausdenken auf die Zeichen-Aufnahme; die
  Sound-Frage für die Button-Zeile selbst zur Entscheidung gestellt.
- 2026-09-19 · Lane Defender M1, Schritte 3 und 4 — **Selbst:**
  Schritt 4 (Referenz-Verdrahtung über drei Dateien: Signatur in
  Header und .cpp, Instanz und Aufruf in main) komplett selbst und
  fehlerfrei getippt, dazu ungefragt der Vorgriff `S_DEFAULT_NAME`
  für die kommende Zeichen-Aufnahme; Rundgang-Test selbst gefahren
  (Enter/Pfeile/ESC, Sounds als Beleg). **Fehlerbild:** keines —
  nur Kosmetik (fehlendes Leerzeichen im Include). **Hilfe:**
  Schritt 3 als reine Mechanik von Claude auf Zuruf (Umbenennung
  I_SELECTION_CONFIRM, Header entrümpelt, Datei-Köpfe); Hinweis auf
  die erwartete C4100, damit die Warnung nicht als Fehler erschrickt.
- 2026-09-20 · Lane Defender M1, Schritt 5 Button-Färbung (müder Tag,
  Umbau auf Zuruf durch Claude) — **Selbst:** trotz „nicht fit" einen
  eigenen Färbungs-Anlauf gebaut, und die Putz-Mechanik darin selbst
  konstruiert (beide Marker-Zeilen decken die volle Breite und putzen
  den je anderen Slot — die Terminal-Lektion angewendet); das eigene
  Unbehagen präzise gemeldet („nicht wunderschön, Konstanten nicht
  gut") und gezielt Korrekturhilfe statt Lösung light angefordert.
  **Fehlerbild:** beim Zerlegen der Button-Zeile den linken
  3-Spalten-Rand verloren; den Bauplan dreimal kopiert statt einmal
  gebaut (drei if-Blöcke); Feld-Fall ohne Marker-Zeile (alter Marker
  blieb kleben); Konstantennamen gegen MACRO_CASE und mit
  Tippfehlern; Kompensations-Offsets 107/110 statt Wiederverwendung
  des Zeilen-Skeletts. **Hilfe:** Skelett-Gedanke („Marker-Zeile =
  Button-Zeile mit anderen Slots"); Umbau komplett durch Claude auf
  Zuruf (AddFocusColor, GetButtonRow/GetMarkerRow, Konstanten);
  W4-Befund am Rande: Projekt stand seit je auf /W3 — Warnstufe auf
  Level4 gehoben, totes Doppel-return in InitConsole entdeckt und
  entfernt.
- 2026-09-20 · Lane Defender M1-Abschluss (Zeichen-Aufnahme bis
  Endszene, überwiegend Zuruf-Modus wegen Formtief) — **Selbst:**
  die Whitelist-Idee „Bereiche statt cases" mit eigenen Zahlen
  vorgedacht (Richtung und Operatoren kippten, Prinzip stimmte); die
  const-Frage und die Header-Inkonsistenz selbst aufgeworfen (Antwort
  war das Schaufenster-Prinzip — Richtung andersherum als vermutet);
  Figlet-Kerning der neuen Schriftzüge selbst gerichtet; den gesamten
  Szenen-Code gelesen und als eigenes Muster eingeordnet („eigentlich
  Copy & Paste, nicht schwer"); das Kommentar-Stil-Urteil gefällt
  (zu lang, wirkt KI-generiert → neue Zwei-Zeilen-Regel); Zeitdaten
  getrackt und selbst eingeordnet (20 h gegen 6 — bewusst besser
  ausdesignt, Gerüst für M2+ vorbereitet); Vorschau-vor-Code als
  Arbeitsweise eingefordert und die Einblendung als Zierrat selbst
  gestrichen. **Fehlerbild:** Blacklist mit unmöglichen &&-Paaren
  (De-Morgan-Kipper, still immer falsch); Rückerklärungs-Fragen
  (Leertaste, verschwundene C4100) blieben unbeantwortet — offen für
  eine wache Runde. **Hilfe:** Zeichen-Aufnahme, Färbungs-Umbau,
  Tutorial- und Endszene als erklärte Zuruf-Bauten in Happen; die
  drei Tür-Varianten (Kopie, const&, &) als Bild mit Anker an seine
  eigenen L3-Seiten.
- 2026-09-20 · Lane Defender M2-Design (Screen-Layout, Sprite,
  Symbole, Tastenabfrage) — **Selbst:** das M2-Screen-Layout als
  eigene Skizze mitgebracht (HUD oben, Shop unten, Korridore) und
  den Live-Shop als Vereinfachung erkannt (spart die Shop-Szene);
  das Sprung-Modell eigenständig hergeleitet samt Überdruck-Argument
  (Position = Lane-Index, nichts kann überprintet werden); die
  Lane-Progression selbst zugeschnitten (2/3/4 an den Boss-Siegen).
  **Hilfe:** Zellrechnung und Zeilenbudget (drei Design-Beispiele
  als Render), Zuschnitt des kbhit-Wächters samt Drain-Argument.
- 2026-09-20/21 · Lane Defender M2 B1 Lauf-Test (erste eigene
  Tick-Schleife, selbst getippt mit Schritt-Führung) — **Selbst:**
  GetLane mit Figur-Parameter und if/else eigenständig vorgebaut
  (Figur im String — den Kern des Ein-Puffer-Musters selbst
  umgesetzt); Spalten der drei Lane-Teile selbst nachgezählt;
  ++/Wrap eigenständig aus der Drain-Schleife gezogen, bevor der
  Schritt dran war; Wandbündigkeit empirisch selbst gefixt (ein
  Leerzeichen mehr in der Bauer-Zeile). **Fehlerbild:** break im
  switch als Schleifen-Ausgang gedacht (eigene Knowledge-Seite
  „break ist die Tür im switch" existierte schon); while-Bedingung
  ohne ! (Schleife lief nie); Erstwurf zeichnete per
  SetCursor-Overlay statt im Menü-Muster (Wiedererkennung des
  eigenen Beschlusses vom 18.09. fehlte); doppeltes row++ in
  for-Kopf und -Körper. **Hilfe:** Flag-Muster für den
  Drain-Ausgang, Home-ohne-Umbruch-Erklärung, Schritt-für-Schritt-
  Begleitung auf Zuruf (Formtief am Vorabend).
- 2026-09-23/25 · Lane Defender M2 B2 Spielfeld-Zeichner
  (BuildFrame im Schritt-Modus, Isor tippt) — **Selbst:** Ecken-
  und Symbol-Konstanten als eigene Idee ergänzt, die 118er-Breite
  selbst benannt; das Copy&Paste-Muster der Zeilen-Schleifen
  erkannt und übertragen (Kappe → Körper); den /2-Fix parallel zur
  Korrektur selbst gemacht; die Zaunpfahl-Lücke auf Anhieb richtig;
  nach der Abnahme selbst die DRY-Frage zur vierfachen
  Lane-Schleife gestellt samt der besseren Nachfrage, ob der Umbau
  warten sollte, weil B4/M3 die Zeilen-Logik ohnehin ändern.
  **Fehlerbild:** Rückgabewerte der Bauer verworfen statt
  eingesammelt (Korb-Muster fehlte); \n zweimal an der falschen
  Stelle (an der Lücke, am return) — Regel „jede Bildschirmzeile
  schließt sich selbst" erst im zweiten Anlauf; Einzelzeilen
  (Spieler) in 18er-Schleifen verpackt und Shop samt return in der
  Schleife (Klammer-Struktur); deutsches VERTIKAL im englischen
  Code. **Hilfe:** Schritt-Modus 3a–3d mit Zwischenlesen,
  Soll-Visuals (Zonen-Render, \n-Bild), Klammer-Entwirrung auf
  Zuruf.
- 2026-09-25 · Lane Defender M2 B3 Spieler (CPlayer-Ausbau, Isor
  tippt im Schritt-Modus) — **Selbst:** im Entwurf die Trennung
  „Methode beim Spieler" schon halb richtig vorgedacht;
  MoveLeft-Beispiel eigenständig zu MoveRight gespiegelt (nach
  Zaunpfahl-Korrektur); Fall-Stapel im Switch selbst platziert;
  das Referenz-Muster der Namenseingabe wiedererkannt.
  **Fehlerbild:** neue Methoden im private-Block angelegt
  (Schaufenster/Lager verwechselt); MoveRight-Wächter `>= Count`
  statt `>= Count-1` (T wäre aus dem Feld gesprungen — am
  Zahlenbeispiel gefunden); die Referenz-Reise nur an 1 von 3
  Stellen umgesetzt (Header), dabei die Überladungs-Falle erklärt
  bekommen (baut fehlerfrei, reist aber nie); IntelliSense-Kringel
  als Compiler-Urteil gelesen („er kennt CPlayer nicht" — Build
  war grün). Mentaler Knoten „String manipulieren" durch das
  Wegwerf-Frame-Bild gelöst (Bewegung = Zahl ändern + neu bauen —
  der eigene Bauer machte es längst vor). **Hilfe:** MoveLeft als
  vorgemachtes Beispiel, Wegwerf-Frame-Visual, Zeilen-Verortung
  des Eingabe-Switch.
- 2026-09-26 · Lane Defender M2 B4 Schießen (CShot + erster
  vector, Isor tippt im Schritt-Modus) — **Selbst:** im Entwurf
  mit der Dictionary-Idee den M4-Kollisionscheck vorweggedacht
  („gleiche Position → handeln") und selbst gespürt, dass es
  einfacher gehen muss; die kritische Nachfrage zum Range-for
  („muss ich nicht sagen, bis wohin?") — führte zur
  Klemmen-gegen-Sterben-Unterscheidung; Leertaste-Case und
  Beutel-Zustand selbst platziert; erster eigener Konstruktor.
  **Fehlerbild:** der Methoden-Nachname `CShot::` fehlte komplett
  (zweites Mal, dass die Antwort auf einer eigenen Knowledge-Seite
  stand); das IntelliSense-Echo im gesunden Header als
  Header-Fehler gelesen; die Drei-Stellen-Kette erneut
  unvollständig (Aufruf vergaß den Beutel — Wiederholung des
  B3-Musters Header/Definition/Aufruf); Update-Block zunächst
  hinter Zeichnen/Warten platziert (Tick-Ordnung). **Hilfe:**
  vector als C#-Übersetzungstabelle, Rückwärts-erase mit
  Zahlen-Trace, Konstruktor-Erklärung, CShot-Körper als Vorlage
  nach dem Parse-Chaos.
- 2026-09-27 · Lane Defender M3-Design (Gegner-Hierarchie,
  Spawn-Plan, Speicher, Figuren) — **Selbst:** den
  Hierarchie-Zuschnitt komplett selbst mitgebracht (Normal/Tank/Boss
  als Dreier-Modell; den Runner als globalen Level-Effekt erkannt
  statt als Klasse — eigene Vereinfachung); das Spawn-System als
  Level-Budget selbst entworfen (Max-Zahl je Level, Level-Ende,
  Boss-Ausnahme) und den Durchbruch bewusst einfach gehalten; im
  Verständnis-Check die delete-vor-erase-Regel selbst richtig
  begründet (Adresse weg = Objekt unerreichbar). **Hilfe:** den
  Spawn-Abstand als Lücke des Plans benannt bekommen; Tabelle statt
  Zufalls-Zuwachs, Rest-Wahrscheinlichkeit und Belegt-Wächter als
  Vereinfachungen; das Speicher-Thema nach ehrlichem „bin mir nicht
  sicher" komplett erklärt bekommen (C#-GC-Brücke, Slicing als
  Karton-Bild, die drei Lebensenden). **Fehlerbild:** keines —
  reine Design-Runde ohne Code.
- 2026-09-27 · Lane Defender M3 B1 Klassen (CEnemy + zwei Erben,
  Isor tippt im Schritt-Modus) — **Selbst:** das komplette
  CEnemy-Gerüst ungefragt selbst vorgebaut, SAE fehlerfrei
  (Präfixe, private unten, Erstinitialisierung, Dateipaar) — erste
  eigene Klasse ohne Vorlage; den Tank eigenständig als Spiegel
  gebaut; mitten im Umbau die SAE-Pointer-Regel selbst aufgerufen
  und den neuen Code dagegen gehalten (nullptr-Familie geklärt:
  Platzhalter nur, wenn der echte Wert später kommt); Kringel
  gemeldet statt weitergebaut. **Fehlerbild:** Startzeile blieb -1 —
  das eigene -1-Muster machte es sichtbar; Setter-Reflex aus C#
  (drei Hintertüren → Schaufenster-Bild); die Erbschafts-Zeile im
  Header vergessen und nur die Übergabe gebaut (Erben heißt zwei
  Stellen — diesmal hatte der Kringel recht: Meldung wörtlich
  lesen); das „mal zwei" in der Übergabe versteckt (Konstante trägt
  die Wahrheit); zweimal ungespeichert prüfen lassen (Claude liest
  nur die Platte). **Hilfe:** Erbschafts- und Übergabe-Zeile erklärt
  (private wirkt auch gegen Kinder), virtual als
  „Wer antwortet?"-Bild, erster new/delete-Lebenszyklus samt
  ESC-Aufräumzeile; der Doppel-Geburtsorte-Moment (ein Durchgang
  Turm, dann Bauer — derselbe Zeiger, zwei Objekte) als ungeplantes
  Polymorphie-Experiment gedeutet.
- 2026-09-27 · Lane Defender M3 B2 Liste und Spawner (Regler mitten
  im Baustein auf Zuruf gedreht: Claude tippt, Isor liest gegen —
  Abgabedruck) — **Selbst:** Beutel-Deklaration und
  Bewegungs-Schleife noch selbst getippt; die
  Compiler-Fehlerliste als Landkarte des Umbaus benutzt; die
  Abnahme über den Fünf-Punkte-Testbogen selbst gefahren (Turm
  wandert je Neustart — Saat-Prinzip erkannt); danach aktiv das
  gemeinsame Durchgehen des gelieferten Codes eingefordert („damit
  ich alles verstehe"). **Hilfe:** Rückwärts-Schleife mit
  delete-vor-erase, ESC-Aufräum-Schleife, BuildFrame-Zellsuche
  (pEnemyHere-nullptr-Muster), Schrittintervall am virtual-Hook
  und der komplette Spawner (Abstand-Zähler, Lane-Würfel mit
  Belegt-Wächter, Typ-Würfel als Rest-Wahrscheinlichkeit,
  srand/rand) geliefert und erklärt bekommen. **Fehlerbild:**
  Überforderung beim Listen-Umbau ehrlich gemeldet („ich komme
  nicht mehr mit") statt weiterzuwursteln — der Regler-Wechsel war
  die Antwort des Harness, kein Versagen.
- 2026-09-28 · Lane Defender M3, Vormittag (Pointer-Klärung +
  Tick-Aufräumen, Isor tippt wieder) — **Selbst:** den
  Lesbarkeits-Befund selbst erhoben („jeder Block sollte heißen,
  was er macht") und den kompletten Umbau in fünf benannte
  Funktionen selbst getippt, ab Runde 3 mit selbst gebildeten
  Köpfen; die SAE-Präfixfrage selbst gestellt (gibt es a_v für
  Vector? — Liste ist abgeschlossen, nein); F12-zur-Deklaration als
  Reflex übernommen und im Selbst-Check richtig gelesen.
  **Fehlerbild:** die gelernte Member-nullptr-Regel auf alle
  Pointer verallgemeinert („Pointer gehören in die Klasse") —
  aufgelöst über das Wohnungs-Bild (Lebensdauer wählt den Wohnort;
  die Regel gilt und kommt beim M5-Skill-Slot); beim Kopf-Bilden
  den Stern in die Schuss-Köpfe mitkopiert (Kopf erzählte
  Adressen, Körper Werte — Compiler als Schiedsrichter); Wurzel
  benannt: C# hat die Wert/Adresse-Wahl nie gezeigt, Klassen waren
  immer unsichtbar Referenzen. **Hilfe:** Wohnungs-Diagramm und
  Beutel-Beschriftungs-Bild, Kopie-Desaster-Beispiel für die
  int&-Zähler der Königsrunde (Spawner-Extraktion), Erinnerung,
  dass der Aufrufer kein & schreibt (anders als C#s ref).
- 2026-09-28 · Lane Defender M3 B3 Lebensenden (Isor tippt) —
  **Selbst:** den CPlayer-Ausbau komplett ungefragt vorgebaut —
  Handlungen statt Setter, Klemm-Gedanke, Konstanten, und AddLife
  als eigener Vorgriff auf den M4-Shop-Kauf; die Debugger-Abnahme
  selbst gefahren (Breakpoint fünfmal, Watch 20 → 15).
  **Fehlerbild:** Konstante „I_ZERO_LIVE = 1" — der Name log, und
  die Untergrenze 1 hätte den Spieler unsterblich gemacht
  (Design-Anker: Niederlage bei 0); Startwert 30 statt der
  beschlossenen 20; Live/Life-Wortfamilie verwechselt; Parameter
  erst ohne, dann mit halbem SAE-Präfix — samt Entdeckung, dass
  der Compiler Parameter-NAMEN zwischen Header und cpp nicht
  vergleicht (a_value gegen value, Build grün). **Hilfe:**
  Befundliste mit Begründung je Fund, Durchbruchs-Kosten als
  benannte Konstante, Debugger-Testplan.
- 2026-09-28 · Lane Defender M4-Design (Kollision, Feuerrate, Gold,
  Shop) — **Selbst:** den Kollisions-Aufschlag mit dem richtigen
  Kern-Instinkt gemacht (im Bewegungs-Moment prüfen — „der Schuss
  prüft seine nächste Position"); die eigene
  Schuss-Geschwindigkeits-Idee selbst angezweifelt und damit
  richtig gelegen (kein Schadens-Gewinn, nur Tunnel-Risiko); den
  Spielgefühl-Einwand gegen Cooldowns präzise formuliert und damit
  die Schlucken-Lösung provoziert; „immer kaufen, einfach Keys"
  deckungsgleich mit dem eigenen Live-Shop-Beschluss vom 20.09.
  erinnert. **Hilfe:** die zweite Tunnel-Richtung gezeigt (Gegner
  tritt auf wartenden Schuss) und zum Doppel-Prüfungs-Zuschnitt
  verallgemeinert; Arcade-Muster „geschluckt statt bestraft" samt
  Zahlenstaffel; Gold- und Schadens-Werte als Rechenbeispiel
  (130 G je Level gegen 100 G Erstpreis). **Fehlerbild:** keines —
  Design-Runde.
- 2026-09-28 · Lane Defender M4 B1 Spieler-Werte und HUD-Zeile
  (Isor tippt) — **Selbst:** im Entwurf mitten im Satz selbst
  korrigiert (void-Update verworfen, String-Bauer gewählt — das
  Build-Muster der Datei erkannt); die drei Shop-Stats samt
  Konstanten und Gettern exakt nach dem m_iLives-Muster gebaut;
  den BuildFrame-Umbau auf const CPlayer& allein durchgezogen
  (Signatur, beide Vergleiche, Aufrufstelle). **Fehlerbild:**
  „std::string += int" — die char-Überladung schluckt die Zahl als
  unsichtbares Steuerzeichen, und beide Versuche (direkt und
  to_string) blieben als Doppelzeilen stehen; die fertige Funktion
  nicht eingehängt — der Aufruf am Tick-Ende verwirft den
  Rückgabewert, die HUD-Zeile druckt weiter die Konstante (der
  void-Gedanke des ersten Entwurfs). **Hilfe:** Review-Runde mit
  der char-Überladung als Erklärstück (C# ruft ToString, C++
  deutet die Zahl als Zeichencode) und der Einhäng-Kette (Standort
  über BuildFrame, Zeile 113, toter Aufruf weg).
- 2026-09-28 · Lane Defender M4 B2 Kollision (Regler-Wechsel
  mittendrin: bis zur Schleifen-Hülle Isor, ab der Gegner-Suche
  Claude auf Zuruf — Energie am Abend aufgebraucht) — **Selbst:**
  Entwurf mit exakt richtiger Parameter-Wahl (Player, Gegner-,
  Schuss-Liste) samt Selbstkorrektur „Enemy, nicht Player"; die
  Vorarbeiten weitgehend allein (Reward-Feld und -Konstanten,
  TakeDamage mit ungefragter Null-Klemme nach dem eigenen
  RemoveLife-Muster, AddGold); Hülle und Rückwärts-Schleife aus dem
  eigenen RemoveFinishedShots-Muster abgeleitet. **Fehlerbild:**
  das vierte Startwert-Feld zweimal halb — erst Konstanten ohne
  Konstruktor-Weg (Feld blieb −1, Gold wäre gesunken), dann
  Parameter angenommen, aber nicht zugewiesen (C4100 als Beleg am
  Build vorgeführt); „Hülle steht" gemeldet, als die Schleife noch
  fehlte; einmal Ungespeichertes als fertig gemeldet (VS-Puffer).
  **Hilfe:** Zerlegung in Einzel-Handgriffe nach „zu viel auf
  einmal"; Gegner-Suche (Index statt Pointer, −1 statt nullptr),
  Treffer-Block (Schaden zur Trefferzeit, Gold vor delete, Schuss
  immer verbraucht) und Tick-Doppelruf von Claude getippt.
- 2026-09-29 · Lane Defender M4 B2-Abnahme (Erklär-Runde vor dem
  Test, Isor spielt selbst) — **Selbst:** im Verstehens-Check die
  Gold-Bedingung exakt begründet (Turm nach dem ersten Treffer
  nicht tot, die Health-Frage entscheidet) und die Zweistufigkeit
  des Turms erklärt; F5-Testbogen komplett bestanden — alle fünf
  Punkte, HUD-Soll 130 Gold erreicht. **Hilfe:** das Tick-für-Tick
  des Doppelschuss-Falls nachgezogen (zwei Drücke im selben Tick =
  deckungsgleiche Schüsse, ein HandleCollisions-Aufruf erledigt
  beide; vorwärts würde der zweite übersprungen und flöge für
  immer am Turm vorbei); davor die Erklär-Runde mit Tick-Bild,
  Treffer-Kette und Platztausch-Stepper samt Handy-Seite.
  **Fehlerbild:** keines — Abnahme-Runde.
- 2026-09-29 · Lane Defender M4 B3 Feuer-Sperre und Shop (Isor tippt
  die Sperre, ab den Shop-Cases Claude auf Zuruf) — **Selbst:** das
  Zwei-Werte-Modell im Entwurf benannt (Stat im Player, Zählen in
  der Szene), die Sperre komplett selbst getippt (stilles Schlucken,
  Neustart aus dem Stat, Zählstelle nach dem Drain); die Try-Idee
  selbst eingebracht — RemoveGold als bool, besser als der
  vorgeschlagene GetGold-Check in der Szene; zwei eigene
  Game-Design-Befunde am laufenden Spiel (Kauf ohne Sound,
  AtkSpeed-Anzeige läuft verkehrt herum). **Fehlerbild:** der
  unbewachte Runterzähler (lief ins Minus, „genau 0" nie wieder
  wahr — Fix nach Verweis aufs eigene Spawner-Muster);
  I_BASE_ADD_DAMAGE = 0 als stiller No-Op-Kauf; die VS-Puffer-Falle
  in Gegenrichtung (alter Puffer überschrieb den frischen Stand auf
  der Platte). **Hilfe:** Minus-Verlauf als Zahlen-Tabelle; die
  Try-Grenze erklärt (kein zweites Try nach dem Gold-Abzug —
  Rückbuchungs-Falle); Shop-Cases, Sounds und Stufen-Anzeige von
  Claude getippt, Builds über MSBuild geprüft.
- 2026-09-30 · Lane Defender M5-Design (Boss und Skill-Slot) —
  **Selbst:** den kompletten Boss-Zuschnitt vorgeschlagen (zufällige
  Lane, Durchbruch −5 Leben, Gold 500 mit Verdoppler — die eigene
  Reihe 500/1000/2000 war der Skalierer schon); den polymorphen
  Skill-Slot ohne Gerüst richtig entworfen: Zeiger wohnt im Spieler,
  startet auf null, eigene Basisklasse mit Multishot-Erben, die
  Leertaste prüft den Zeiger, das Objekt lebt auf dem Heap (Heap
  selbst richtig verortet); Multishot bewusst simpel geschnitten
  (rechte Nachbar-Lane, am Rand kein Zusatzschuss) und das
  JSON-Leaderboard selbst als zu teuer eingestuft; im Gegenhalten
  die Entweder-oder-Delegation selbst verteidigt (künftige Skills
  verändern den Schuss, statt nur zu ergänzen — Claudes
  Zusatz-Hook-Vorschlag verworfen, Isors Schnitt wurde der
  Beschluss). **Fehlerbild:**
  Begriffe vermischt — „Referenz im Pointer" (ein Zeiger speichert
  eine Adresse; die Referenz ist das andere, das Alias-Konstrukt aus
  L3) und „abstrakte Klasse" als Wort für jede eigene Klasse (der
  Fachbegriff meint nur Klassen mit rein-virtueller Methode, die
  sich nicht instanziieren lassen). **Hilfe:** Begriffs-Sortierung
  Pointer/Referenz/abstrakt mit Diagramm am eigenen Entwurf.
- 2026-09-30 · Lane Defender M5 B1 Boss (Development, Isor tippt) —
  **Selbst:** CBoss als Startwert-Erben ungefragt komplett allein
  vorgebaut (Muster und Werte exakt, eigener cstdint-Include
  sauberer als der Altbestand); den ersten Override des Projekts
  nach der Fallen-Erklärung fehlerfrei getippt (Signatur samt
  const, override-Schlüsselwort); Balance.h angelegt und den
  Include eigenständig in die .cpp statt in den Header gelegt —
  besser als Claudes Vorschlag; die Fünf-Parameter-Frage selbst
  aufgeworfen (Antwort: ok bei drei festen Aufrufern,
  Parameter-Objekt wartet nach YAGNI); die
  delete-Reihenfolge-Falle beim Durchbruch-Umbau erstmals **selbst**
  erkannt (Getter nach dem delete = Frage an ein gelöschtes Objekt)
  und die Zwischenspeicher-Lösung hergeleitet — Claudes Zusatz nur,
  dass die Effekt-vor-delete-Umstellung aus dem eigenen
  M4-Kollisionsblock dieselbe Falle eine Zeile billiger löst; einen
  Bool-Rückgabewert für RemoveLife erwogen und im Gespräch
  einsortiert (Try-Muster nur für Operationen, die scheitern
  können). **Fehlerbild:** die
  Tempo-Konstante erst definiert, aber nicht benutzt (Override
  fehlte, Boss fiel mit Basis-Tempo 3); beim fünften
  Konstruktor-Feld die zuvor angekündigte Vertauschungs-Falle in
  anderer Gestalt — Step-Interval-Konstanten (3/3/6) an die
  Durchbruch-Position gereicht statt 1/1/5, dazu zwei
  Doppel-Konstanten in Balance.h und den Getter vergessen; alles
  kompiliert grün, gefunden nur im Gegenlesen; beim Boss-Spawn den
  Würfelwurf per erneutem int32_t in eine Verschattung gelegt
  (zweite iBossLane nur im if-Block, die äußere bliebe −1) und den
  Boss-Spawn zunächst in den RunSpawner statt in die
  Levelbeginn-Vorbereitung gedacht — dort löste die Trennung
  „Tick-Maschine gegen Einmal-Vorbereitung" den Knoten; die
  Verschattung direkt danach ein zweites Mal gebaut (bool in beiden
  if/else-Zweigen des Sperr-Wächters — das äußere true hätte immer
  gewonnen, der Wächter wäre wirkungslos; im Gegenlesen gefunden,
  dazu die Kurzform gezeigt: ein Vergleich ist schon ein bool; auf
  die Nachfrage „nur eine andere Schreibweise?" den toten Wächter
  per Zeilen-Trace belegt — verdeckt hatte ihn der Zufall, denn der
  Boss blockiert Zeile 0 selbst und das Testlevel hat nur fünf
  Spawns). **Hilfe:**
  Override-Fallen-Tabelle; Geschwister-Includes auf Zuruf von
  Claude nachgezogen; MSBuild-Prüfläufe durch Claude.
- 2026-10-01 · Semester-3-Neuausrichtung (Brainstorm/Design) —
  **Selbst:** unaufgeforderte, ehrliche Selbsteinschätzung der
  KI-Arbeitsteilung im Lane Defender: eigene Schätzung ~80 % Isor /
  20 % Claude, wobei vom Claude-Anteil der Großteil reine Schreib-
  und Pflegearbeit sei und nur ~3–4 % echte Codestücke — zwei, drei
  Fälle, jeweils danach gemeinsam durchreflektiert; die eigene erste
  Schätzung (95/5) von sich aus nach unten korrigiert.
  Lern-Selbstbild: „ein paar Knoten lockerer geworden, zwei Steps
  vor dem Klick" — Pointer, Includes, Klassen sitzen gefühlt;
  Vermutung, C# fühle sich durch den C++-Umweg jetzt leichter an
  (ausdrücklich ungetestet, prüfbar beim Engine-Hands-on Ende
  Oktober). **Hilfe:** keine — reine Selbstauskunft; Abgleich mit
  dem Zeugnis vom 2026-09-30 durch Claude (deckt sich mit dessen
  Befundlage).
- 2026-10-03 · Lane Defender M5 B2, Einstieg (Development) —
  **Selbst:** den Kern von `CSkill` allein gebaut (abstrakte Klasse
  mit rein-virtuellem `Fire() = 0`, pragma once, Konvention), dazu
  allein den Slot-Einbau in `Player.h` begonnen — beides zwischen
  den Sessions, krank und ohne Vorlage. **Fehlerbild:** den
  virtuellen Destruktor trotz Enemy-Vorbild ausgelassen; `Fire`
  ohne Parameter deklariert (woher Lane, Beutel, Startzeile kommen,
  war nicht durchdacht); in der cpp eine freie Funktion `Fire()`
  statt der Member-Methode angelegt (fehlendes `CSkill::`);
  `#include <CSkill>` in Spitzklammern mit Klassen- statt Dateinamen;
  Zeiger-Member ohne Stern (`CSkill m_pSkill = nullptr;`) — der
  Name sagte `m_p`, der Typ folgte nicht. Nach dem Review-Gerüst
  alle Korrekturen an Skill.h/.cpp selbst sauber umgesetzt; den
  Sieben-Punkte-Testbogen der B2-Abnahme allein durchgeführt, alles
  grün; auf die Nachfrage zur Tilde den Destruktor selbst richtig
  geraten. Zweites Fehlerbild danach: das Test-Gold
  (`I_DEFAULT_GOLD` 2500) nach dem Testbogen nicht zurückgedreht —
  im Gegenlesen durch Claude gefangen, das M4-Muster „hochsetzen
  und zurückdrehen" war benannt, der Rückweg fehlte trotzdem.
  **Hilfe:** Review mit Gerüst-Vergleich durch Claude; wegen
  Erkältung und Abgabedruck Regler umgestellt — Rest von B2 tippt
  Claude auf Zuruf, Isor liest gegen; MSBuild-Prüfläufe durch Claude.
- 2026-10-03 · Lane Defender M6-Design (Brainstorm/Design) —
  **Selbst:** die vier Vorlage-Entscheidungen geprüft und per
  Auswahl entschieden (Tabelle, Zwischenstand, Reset, Endszene);
  den eigenen Anlauf zu einem Tabellen-Vorschlag erkältungsbedingt
  abgebrochen und bewusst delegiert („mach du mal"). **Hilfe:**
  anders als bei den Design-Momenten M2–M5 kam die komplette
  Vorlage von Claude (Anker-Logik, Kassensturz, drei
  Zusatzpunkte) — krankheitsbedingte Ausnahme, kein neues
  Arbeitsmuster.
- 2026-10-03 · Lane Defender M6-Bau (Development, Claude tippt) —
  **Selbst:** beide F5-Testbögen (B1-Zwischentest bis Level 9,
  M6-Bogen komplett) allein durchgeführt; die zwei Test-Schrauben
  (Leben 2, Sieg nach Level 2) ohne Erinnerung sauber
  zurückgedreht — am Vortag war das vergessene Test-Gold noch
  Claudes Fang; dazu einen eigenen Code-Befund gefunden, den der
  Testbogen nicht fragte: Die Sieg-Zeile schrieb die Konstante
  `I_LEVEL_COUNT` ins Ergebnis, statt den Zustand
  (`iLevelIndex + 1`) auszulesen — im echten Lauf wertgleich,
  im Test-Dreher sichtbar falsch; Fix auf seinen Zuruf.
  **Hilfe:** den M6-Code (Tabelle, Level-Lauf, Reset,
  Ergebnis-Transport) tippte durchgehend Claude auf Zuruf, Isor
  las gegen; MSBuild-Prüfläufe durch Claude.
- 2026-10-03 · Lane Defender M7, Datei-für-Datei-Durchgang
  (Development, Claude tippt) — **Selbst:** alle 18 Dateipaare in
  sieben Runden durchgesehen und drei eigene stilistische Befunde
  gestellt: Balance-Kurve zu flach gegen die unbegrenzten Käufe
  (aus dem eigenen Voll-Spieltest), NameInput-Konstanten
  „chaotisch, zu viele Kommentare, nicht geordnet", GameScene
  „unnötige Leerzeilen und Kommentare" — alle drei trafen; die
  Kommentar-Mengen-Frage an Balance.h selbst gestellt (Antwort:
  Menge trägt, nur der Doku-Verweis flog). Den alten
  DRY-Befund an BuildFrame bewusst ruhen gelassen (Klarheit vor
  Abstraktion). **Fehlerbild:** das Tutorial mit „sollte passen,
  erklärt sich selbst" freigegeben, ohne den Text zu prüfen — der
  kannte weder Shop-Tasten noch ESC noch das echte Spielziel;
  Claudes Quell-Gegenlesen fing es. **Hilfe:** Umbauten tippte
  Claude (Regler unverändert); Belege der Nur-Ordnung-Umbauten
  über die Linker-Meldung „0 von 744 Funktionen neu".
- 2026-10-04 · Model-Viewer Design-Session (Brainstorm/Design,
  erkältet) — **Selbst:** alle Design-Entscheidungen per Auswahl
  getroffen und den Rahmen selbst gesetzt („Mini-Crash-Kurs: genau
  erklären, aber nichts über das Abhak-Kriterium hinaus bauen");
  den Unterrichts-Code der ersten OpenGL-Stunde eingebracht — er
  bestätigte den geplanten Technik-Stack und hob die Versionswahl
  auf 4.6. **Fehlerbild:** Ausgangslage vor dem Crash-Kurs offen
  benannt: von zwei OpenGL-Unterrichten einen gesehen, „nichts
  mitgenommen"; dazu die Annahme, OpenGL müsse installiert und in
  VS eingerichtet werden (es steckt im Treiber, GLAD holt die
  Funktionen zur Laufzeit). **Hilfe:** Pipeline-Bild mit den zwei
  selbst zu schreibenden Stationen (Vertex-/Fragment-Shader),
  Doppelpuffer-Erklärung am SwapBuffers des Unterrichts-Codes,
  RAII-Vorschau am Programmaufbau.
- 2026-10-04 · Model-Viewer V1, Fenster-Crash-Kurs (Development,
  Isor tippt nach Vorlage) — **Selbst:** das komplette
  Fenster-Programm (Init, Hints, Fenster samt Guard, GLAD,
  Render-Schleife, Esc, Resize-Callback) in vier Häppchen selbst
  getippt und je Station nacherzählt; den Fenster-Blitz-Effekt vorab
  korrekt erklärt (main erreicht return, Programm endet) und die
  while-Schleife als Lösung selbst gefordert, inklusive der
  X-Drücken-Bedingung; den Doppelpuffer aus der SwapBuffers-Zeile
  eigenständig rekonstruiert („einen zeige ich, am anderen arbeite
  ich, dann getauscht"); constexpr-Kontrollfrage richtig (Laufzeitwert
  darf nicht hinein). **Fehlerbild:** glClearColor als
  „Randfarben/Mischbereich" gedeutet statt als eine Wischfarbe (vier
  Werte = eine RGBA-Farbe); glfwPollEvents zunächst als wartend
  gedacht (ReadKey-Analogie) — Auflösung über das eigene
  kbhit/getch-Paar; die GLAD-Zeile fast richtig, nur „holt eine
  Adresse" statt des übergebenen Nachschlage-Werkzeugs
  (Funktionszeiger). **Hilfe:** Zeile-für-Zeile-Vorlage je Häppchen
  mit Erklärung, Eimer-Bild für ClearColor/Clear als Zustand-und-Tat,
  DLL-Umstellung gegen LNK4098 samt Laufzeitbibliotheks-Erklärung und
  Kommentar-Pass durch Claude.
- 2026-10-04 · Model-Viewer, Window-Umzug in CWindow (Development,
  Abend, erkältet) — **Selbst:** den Umzugs-Entwurf im Kern richtig
  geschnitten („alles außer der Schleife gehört dem Fenster, die
  Schleife bleibt in main"); Konstruktor, Destruktor, IsValid und den
  Callback-Umzug eigenständig vorgezogen, bevor die Steps angesagt
  waren; den Rest nach Ansage-Zettel selbst getippt; das Formtief
  offen gemeldet und den Abschluss-Modus selbst gewählt („zusammen,
  aber ich tippe wenigstens selbst"). **Fehlerbild:** Verschattung,
  vierte Auflage — `GLFWwindow* m_pWindow = …` deklarierte einen
  neuen lokalen Namen, der Member wäre leer geblieben; glfwTerminate
  trotz Ansage in beiden Konstruktor-Wächtern (RAII noch nicht
  verankert — das Wort kam per Diktat als „RA2" gar nicht erst an);
  ShouldClose rief die Funktion, verwarf die Antwort und gab fest
  true zurück (bekanntes Rückgabewert-verfällt-Muster); Tipp-Rest `/`
  in main. Gegenlesen der Funde bewusst auf den Folgetag vertagt.
  **Hilfe:** RAII neu erklärt am Lane-Defender-delete (der Destruktor
  als die Stelle, die immer läuft); Zuordnungstabelle main-Zeilen →
  Klasse; Ansage-Zettel mit mechanischen Einzelschritten; Gegenbau
  warnungsfrei durch Claude.
- 2026-10-05 · Unterrichts-Screenshots im Modelviewer-Unterricht
  (Kurz-Konsult aus dem Unterricht heraus) — **Selbst:** die
  Unterrichts-Schnipsel von sich aus als Referenz eingebracht und die
  Komplexitäts-Vermutung („zu deep") vorab richtig gelegt — das
  Engine-Framework des Dozenten (IRenderObject, CShaderHandle) ist
  Überbau, der OpenGL-Kern der Schnipsel deckt sich mit unserem V2.
  **Fehlerbild:** die DLL-Umstellung gegen LNK4098 aus V1 war nicht
  mehr abrufbar („das weiß ich nicht was du da gemacht hast") — die
  Erklärung vom 2026-10-04 lief im Crash-Kurs nur nebenbei mit und
  hat nicht gehalten. **Hilfe:** Laufzeitbibliotheks-Erklärung neu
  und einzeln, mit Vorher/Nachher-Diagramm (statisch gegen DLL) und
  einem Verteidigungssatz für Rückfragen des Prüfers.
- 2026-10-05 · C++-Unterricht 2, Präprozessor & Kompiliervorgang
  (Kurz-Konsult zu den Unterrichts-Screenshots) — **Selbst:** Folien
  und mitgetippten Unterrichts-Code (Defines.h mit ADD/MULTIPLY/
  STRINGIFY, GetName über #x) von sich aus eingebracht; STRINGIFY im
  Unterricht selbst benutzt. **Fehlerbild:** im Unterricht nicht
  mitgekommen; die Einschätzung „zu nerdig, nicht was ich brauche"
  trifft nur die Compiler-Innereien (Lexer/Parser/AST, .obj-Hexdump)
  — Pipeline, Include-Schutz und Macro-Klammern braucht der
  Model-Viewer direkt (Fehlerpräfixe C… gegen LNK…), und Unreal-Code
  besteht ab dem Unterrichtsblock aus genau diesen Macros
  (UPROPERTY & Co., <Modul>_API = dllexport-Muster des Dozenten).
  **Hilfe:** Triage der Folien (jetzt/später/parken),
  Zahlenbeispiel zur MULTIPLY-Klammer-Falle (2,67 gegen 0,67),
  Pipeline-Diagramm am eigenen LNK4098 verankert; drei
  Folien-Korrekturen (#elif statt #elseif, #pragma once nicht nur
  Microsoft, Leerzeichen-Regel); neu veröffentlicht als
  „💡 Lernstück · Kompiliervorgang & Präprozessor".
- 2026-10-05 · Model-Viewer Warmup, Gegenlesen der Window-Umzug-Funde
  (Development) — **Selbst:** Fund 1 selbst zusammengefasst („lokal
  neu erstellt statt den originalen benutzt") und daraus eine eigene
  Transferfrage zur Forward-Declaration entwickelt, mit richtiger
  Vermutung, dass ein GLFW-Include im Header theoretisch auch ginge;
  Fund 2 im Kern selbst erklärt (Wächter räumte doppelt auf, der
  Destruktor als die eine Stelle, die immer läuft); bei Fund 3 die
  int-Rückgabe von glfwWindowShouldClose selbst korrigiert (erst bool
  vermutet) und GLFW_TRUE als 1-Definition richtig gedeutet.
  **Fehlerbild:** Fund 1 zuerst mit „was ist GLFWwindow*" beantwortet
  statt mit dem, was die Zeile tut — der Kern (Typ vor dem Namen =
  neue Variable) kam erst mit dem Merksatz; „aufräumen durch den
  Konstruktor" gesagt, Destruktor gemeint; bei Fund 3 die Mechanik
  erklärt, aber den sichtbaren Effekt (Schleife läuft nie,
  Fenster-Blitz) nicht zu Ende verfolgt. **Hilfe:** Speicher-Diagramm
  Member gegen Lokal samt Merksatz und CPlayer-Zahlenbeispiel;
  Include-Ketten-Diagramm zur Forward-Declaration samt Grenze (reicht
  nur für Zeiger und Referenzen); Trace-Tabelle der kaputten
  ShouldClose-Fassung bis zum Fenster-Blitz.
- 2026-10-06 · Model-Viewer V2, Shaderpaar und CShader (Development,
  Isor tippt; begonnen am Abend des 05.10., weiter erkältet) —
  **Selbst:** triangle.vert nach Vorlage, triangle.frag allein
  geschrieben; den CShader-Entwurf vor dem Gerüst zu vier Fünfteln
  selbst diktiert (Pfade in den Konstruktor, Fehler-Wächter mit
  Ausgabe und return, Destruktor, IsValid — offen nur der Member);
  das cpp-Gerüst ungefragt vorgezogen; die Auslagerung des
  Link-Blocks selbst vorgeschlagen und mit dem Lesbarkeits-Argument
  durchgesetzt (LinkProgram-Helfer — der Vorschlag hat das Design
  verbessert); den Destruktor-Befehl nach der Welten-Sortierung
  selbst aus dem eigenen LinkProgram-Wächter geholt; constexpr-
  Konstanten für die Shader-Pfade eigenständig eingeführt;
  Unterrichts-Screenshots eingebracht, deren Shader-Code sich als
  zeilengleich mit unserem CompileShader erwies; OpenGL als
  State-Machine von sich aus benannt; beim sz-Klären das Nullzeichen
  in den Längen (13/22) unaufgefordert mitgezählt; F5-Beweis
  bestanden (Fenster bleibt — gefunden, kompiliert, gelinkt).
  **Fehlerbild:** das const der IsValid-Signatur auf dem Weg in die
  cpp verloren; //-Platzhalter innerhalb der if-Klammer (frisst die
  schließende Klammer); cout-Alarm in IsValid (Frage gegen Meldung);
  Tippfehler fstream statt ifstream und iSucess; glShaderSource
  rückwärts gelesen („schreibt die ID auf unsere Adresse");
  c_str als String-Rückgabe gedeutet; Compiler/Linker-Merkregel
  schief gespeichert („Linker = Includes"); beim Destruktor in den
  falschen Welten gesucht (GLAD/Terminate statt GPU-Marke);
  sz-Präfix als „von S bis Z" gedeutet; Namens-Inkonsistenz
  S_/SZ_ bei den Pfad-Konstanten; Selbstbild „erste 5 %" gegen
  tatsächlich rund ein Drittel der Bausteine (6,5 h laut
  Grindstone). **Hilfe:** Zwei-Welten-Bild mit Garderoben-Marke
  (RAM gegen GPU, IDs statt Zeiger); Ablauf-Diagramm Programmstart
  bis Dreieck; Übersetzungstabelle der fünf gl-Aufrufe („Marke 17");
  Dreier-Regel und „DRY gilt für gleichen, nicht für gleich
  aussehenden Code"; sz/s/p-Klärung am Speicherbild; Welten-Tabelle
  fürs Aufräumen; Hinweis auf die kostenlose GLSL-VS-Extension aus
  seinem eigenen Unterrichts-Screenshot.
- 2026-10-06 · Model-Viewer V2-Abschluss, CMesh und erstes Dreieck
  (Development, Isor tippt; Tippfehler/Konstanten seit heute durch
  Claude direkt — Regel auf Isors Wunsch, LRS) — **Selbst:** das
  RAII-Formular im dritten Anlauf weitgehend selbst ausgefüllt
  (Draw-Methode, Destruktor, Vertices-im-Array, Quad = zwei Dreiecke
  aus dem Unity-Wissen); IsValid allein gebaut — getippt richtiger
  als diktiert (|| statt „und"); zwei Magic-Number-Befunde selbst
  gestellt (die 3 und die Steckdosen-0), beide trafen und wurden
  Konstanten; Konstruktor-Nacherzählung mit Treffern (Wächter,
  Gen-Schreibrichtung, Bind-Konzept, einmal hochladen / oft
  zeichnen); erstes eigenes Dreieck per F5 (orange, kompletter
  Pipeline-Beweis); die Kanten-Treppchen selbst bemerkt.
  **Fehlerbild:** der Mesh-Entwurf wollte Typ-Enum und
  Shader-Kopplung in die Klasse (gegen den Modul-Beschluss; am
  eigenen Austausch-Ziel aufgelöst: dummes Mesh frisst Generator-,
  Haupt- und Loader-Daten gleichermaßen); die 3 als „drei Ecken"
  statt „drei Zahlen pro Ecke" gedeutet; die 1 in glGen als Typ
  gelesen (ist Anzahl der Marken); Enable(0) als „weglegen" gedeutet
  (schaltet Steckdose 0 scharf); glBufferData für Kompilieren
  gehalten (Umzug, kein Übersetzen); „wohin gespeichert wird" erst
  übers Anschluss-Bild verankert; Vertex als „das Dreieck" gedeutet
  (ein Vertex = ein Eckpunkt). **Hilfe:** Diagramm „Weg der
  36 Bytes" (RAM → Anschluss GL_ARRAY_BUFFER → VBO);
  AttribPointer-Parametertabelle gegen die layout-Zeile;
  Plural-API-Tabelle zur 1; Konstanten I_FLOATS_PER_VERTEX und
  I_POSITION_LOCATION durch Claude eingebaut; GLSL-Extension-
  Kompatibilität mit VS 2026 per Marketplace-Quelle belegt
  (Eintrag „for VS2022", Feld „Works with").
- 2026-10-06 · Model-Viewer V2, Sabotage-Test und Eigenreflexion
  (Development) — **Selbst:** alle drei Test-Aufgaben bestanden:
  Farbwechsel über die frag-Zeile (RGBA selbst erklärt), Spitze über
  die erste Array-Zeile (Zeilen-zu-Ecken-Zuordnung selbst), beide
  Treiber-Fehlertexte richtig gelesen — inklusive der Einsicht
  „gemeldet wird die Stolperzeile, der Fehler wohnt davor"; dabei
  eigenen Befund gestellt (Meldung nennt die Datei nicht; Fix durch
  Claude, Pfad-Parameter); per eigenem Experiment die w-Division
  entdeckt (w 0.5 → doppelt so groß, 2 → halb) — der
  Perspektiv-Teiler von V3; Alpha-Wirkungslosigkeit richtig auf
  fehlende Verarbeitung getippt (Blending aus); lange Eigenreflexion
  über den Gesamtaufbau mit vier Architektur-Befunden
  (Settings-Auslagerung, Guard-Bündelung, Konstruktorlänge,
  Array-Umzug nach V3) — zwei trafen, zwei wurden begründet
  gegengehalten (Wächter am Entstehungsort wegen
  Konstruktions-Reihenfolge; RAII-Konstruktoren tragen die
  Beschaffung); die Sabotage-Semikolons ohne Erinnerung selbst
  zurückgedreht, Farb-/Positionswerte bewusst delegiert.
  **Fehlerbild:** die zwei vec4 verwechselt (Position-w als
  Farb-Alpha gelesen, „Alpha geht verloren"); glClear als
  Einmal-Reset statt Pro-Frame-Wischen gedeutet; Laden/Kompilieren
  in die Schleife erzählt (läuft einmal im Konstruktor); layout-Zeile
  und gl_Position als am wenigsten verstanden benannt.
  **Hilfe:** Parameterlisten-Analogie für die layout-Zeile und
  gl_Position als eingebaute Pflichtvariable; Perspektiv-Ausblick
  zur w-Division; Blending-Einordnung; Einordnung der
  Architektur-Befunde nach Stand / geplant / mögliche Erweiterung;
  die 0 in „0(5)" als Textstück-Index an glShaderSource
  zurückgebunden.
- 2026-10-07 · Model-Viewer V3-Warmup, Fachwort-Landkarte (Development,
  krankgeschrieben) — **Selbst:** im freien Durchgang vor dem Lesen
  fünf der sieben Fachwörter richtig am eigenen Projekt verortet
  (Compiler, Linker samt C-/L-Fehler-Trennung, exe, Laufzeit mit den
  Shader-Textdateien, GPU als Ziel von Shadern/Buffern/Texturen); im
  zweiten Durchgang die F5-Reihenfolge komplett richtig (Compiler →
  Linker → exe → Start → RAM → Shader-Text → Treiber → GPU) und die
  offene RAM-Frage selbst aufgelöst (Adressen zur Laufzeit, vorher
  liegt alles auf der Festplatte) samt eigenem Aufräum-Argument
  (voller RAM — Anschluss ans RAII-Wissen); Bind in eigenen Worten
  als „richtiger Steckplatz"; bewusst aus dem Kopf gearbeitet statt
  nachzuschlagen; zum Abschluss den Treiber-Satz frei formuliert und
  getroffen (Übersetzungsprogramm — das eigene Programm ruft
  Treiber-Funktionen, die GPU-Hardware führt aus, das Ergebnis geht
  zum Monitor). **Fehlerbild:** der Treiber-Ort — als Teil der
  Grafikkarten-Hardware gedacht („läuft nicht auf der CPU"), beim
  Herleiten CPU und GPU verwechselt und die Fluss-Richtung einmal
  umgedreht („am Schluss wird's zur CPU geschickt"), mit benanntem
  Durcheinander-Gefühl; im ersten Durchgang zusätzlich „Adressen zur
  Compilezeit" (im zweiten selbst korrigiert); in der
  Schlussformulierung GL einmal als direkte GPU-Sprache gefasst (die
  GPU bekommt die Treiber-Übersetzung, nicht GL). **Hilfe:**
  Bewertungstabelle der sieben Einordnungen mit zwei offenen Fragen
  statt Antworten (wann? wo?); Theorie-Happen „Treiber = Software,
  GPU = Hardware" an konkreten Ankern (Treiber-DLL wird in die
  eigene exe geladen; die 0(5)-Fehlertexte schrieb der Treiber, als
  auf der GPU noch nichts existierte; Monitorkabel steckt an der
  Karte); Landkarten-Diagramm F5 bis Monitor mit CPU-Seite gegen
  Grafikkarte.
- 2026-10-07 · Model-Viewer V3, Matrizen-Theorie und vert-Umbau
  (Development; Aufteilung neu: Lernkern tippt Isor, Fließband
  schreibt Claude — Isors Go nach Empfehlung, Wechsel jederzeit) —
  **Selbst:** im Entwurf den Ist-Zustand exakt getroffen („w ist im
  vec4 drin, aber wir beeinflussen es nicht") und Mausrad-Zoom
  richtig als Kamera-Abstand geplant (deckt den Orbit-Plan); eine
  View-/Kamera-Klasse geahnt, bevor sie dran war; selbst benannt,
  Matrizen nie benutzt zu haben, und die Überforderung klar gemeldet
  statt zu raten. **Fehlerbild:** als Kanal für die Matrizen einen
  neuen Steckplatz angesetzt (Attribut mit Uniform verwechselt — das
  Uniform-Wort aus dem V2-Lichtplan kam nicht); die w-Richtung
  umgedreht („mit w die Kamera verschieben" statt Kamera-Abstand →
  Projection rechnet w); bei der Gerüst-Ansage überfordert — „der
  Punkt" nicht auf a_Position zuordenbar, das Vertex-Array im Shader
  gesucht (liegt in main, der Shader sieht je Lauf eine Zeile) und
  die w-Division als eigene Tippaufgabe verstanden (macht die GPU
  automatisch). **Hilfe:** Zahlen-Trace der Dreiecksspitze durch
  M/V/P bei Kamera 3 gegen 6 (doppelte Entfernung → doppeltes w →
  halbe Größe, angebunden an sein w-Experiment); Tabelle Attribut
  gegen Uniform (pro Ecke gegen für alle gleich);
  Maschinen-Diagramm des vert-Shaders mit seinen eigenen Zahlen;
  die gl_Position-Zeile nach der Überforderungs-Meldung gegeben
  statt raten zu lassen, Abnahme über Rückwärtslesen der Zeile.
- 2026-10-07 · Model-Viewer V3, MVP am Dreieck — Umsetzung und
  Lese-Runde (Development) — **Selbst:** vert-Umbau und MVP-Block
  nach Vorlage fehlerfrei getippt (Includes, vier Konstanten, Block
  an der richtigen Stelle zwischen Use und Draw); in der Abnahme die
  Kette korrekt nacherzählt und das Reihenfolge-Gesetz selbst
  gefolgert („nicht mehr egal, in welcher Reihenfolge" — Matrizen
  sind nicht kommutativ), ohne es zu kennen; F5-Beweis bestanden und
  die Zahlen-Vorhersage (kleiner und schmaler) selbst bestätigt;
  danach ungefragt eine Lese-Runde über die VS-Tooltips: die
  lookAt-Parameter im Kern entschlüsselt (eye als Kameraposition, up
  als Oben), das Resize-Problem der Projection-Konstanten
  vorhergesagt, den Umzug der View in eine Kamera-Klasse mit
  Input-Steuerung vorhergesagt, bei nah/fern die
  Culling-Verwandtschaft erkannt, und den eigenen center-Gedanken
  („Objekt woanders placen?") selbst angezweifelt — der Zweifel war
  berechtigt. **Fehlerbild:** GLM als „Bibliothek für den Treiber"
  einsortiert (sie rechnet nur im RAM; die Treiber-Brücke ist erst
  der gl-/SetMat4-Aufruf); fov als Drehung gedeutet; nah/fern als
  Zoom-Grenzen statt Schneidegrenzen; mat4(1.0f) als „überall
  Einsen" (nur die Diagonale); glm:: als Klasse statt Namespace;
  daneben das Selbstbild „Mathe kriege ich nicht in den Kopf" im
  selben Diktat wie das selbst gefolgerte Matrizen-Gesetz.
  **Hilfe:** Einordnung Rezept statt Herleitung (Unity hat dieselben
  drei Matrizen ein Jahr lang unsichtbar multipliziert; zwei Sorten
  Wissen: was/warum gegen wie-innen); Identitäts-Diagonale als „die
  1 der Matrizenwelt"; Trennung GLM (RAM) gegen gl-Aufrufe
  (Treiber); fov als Öffnungswinkel, nah/fern als Schneidegrenzen
  des Sichtkegels samt Frustum-Wort zum Unity-Culling-Anker;
  History-Zeile und Datei-Köpfe durch Claude.
- 2026-10-07 · Model-Viewer V3, Kugel, Tiefenpuffer und die
  Datenfluss-Frage (Development) — **Selbst:** die
  Normalen-Durchreiche in vert und frag getippt (erste eigene
  out/in-Strecke), F5 zeigte die Normalen-Kugel; den Maler-Fehler im
  eigenen Screenshot im Kern richtig gedeutet („untere Hälfte
  Rückseite bemalt, oben nur manchmal"); die zwei
  Tiefenpuffer-Zeilen getippt (glEnable vor der Schleife, Depth-Bit
  im Clear per Bit-Oder aus dem Lane-Defender-Wissen), Riss und
  Zacken weg; das 8er-Layout im Mesh selbst korrekt gelesen (3+3+2);
  danach ungefragt beide Shader-Dateien durchgetracet — frag (vec3
  rein, vec4 raus) und vert (Steckdose 0 Position, Steckdose 1
  Normale, v_Normal = a_Normal) fehlerfrei — und die exakt richtige
  Restfrage gestellt: woher kommen die Werte in den Steckdosen?
  Weiterarbeiten trotz Frust selbst entschieden („wir schneiden
  nicht"). **Fehlerbild:** die Quelle der Attribut-Daten nicht
  gefunden — in Shader.cpp gesucht, kurz bei glClearColor abgebogen,
  dann den Matrizen zugeschrieben (sie verwandeln nur, sie liefern
  nichts); der Frag-Mix wirkte „automatisch", weil die drei
  Farbschlitze aus einer Variablen statt aus Literalen gefüllt
  werden; der Kugel-Generator als „zu viel Mathe" abgebrochen
  (Kugelkoordinaten — Rezept-Niveau reicht, Verteidigungs-Satz
  geliefert); zweimal das Selbstbild „das liegt mir nicht", während
  der eigene Trace fast vollständig stimmte; klar benannt: „kein
  visuelles Feedback, alles im Kopf vorstellen" — der wunde Punkt
  (Aphantasie), die Bilder kamen heute teils nach statt vor der
  Überforderung. **Hilfe:** Datenfluss-Bild mit den echten Zahlen
  des ersten Päckchens (Nordpol 0·1·0 → Steckdosen → Staffelstab →
  Schieber → der hellgrüne Pixel oben im eigenen Screenshot);
  mesh.Draw als Startschuss und die AttribPointer-Zeilen in Mesh.cpp
  als Steckdosen-Verkabelung benannt; Matrizen ausdrücklich vom
  Datenliefern entkoppelt.
- 2026-10-07 · Model-Viewer V3, Stationen-Durchgang der drei
  Fließband-Klassen (Development, Abschluss) — **Selbst:** alle drei
  Stationen bestanden — CCamera selbst als „drei Zahlen plus drei
  Handgriffe" durchgetracet (Zoom-Empfindlichkeit und
  Min/Max-Anschläge als Stellschrauben erkannt; das Yaw-Vorzeichen
  vorab eigenständig nach Gefühl gedreht); bei CTexture
  glTexImage2D als „das glBufferData der Texturen" auf Anhieb
  gefunden; bei Geometry den Vergleich SpherePoint gegen
  GetViewMatrix richtig gezogen (gleiches Rezept, anderer Rahmen);
  zum Abschluss den ganzen Frame frei erzählt und dabei selbst
  entdeckt, dass der Scroll über einen im Konstruktor registrierten
  Callback läuft statt über ProcessInput; die KI-Deklarations-Linie
  selbst gesetzt (nur Geometry — Kriterium: was er nicht verteidigen
  kann). **Fehlerbild:** static_cast unbekannt (als C#-Cast samt
  Ganzzahl-Divisions-Grund aufgelöst, 3/4 = 0); `pSelf->` für ein
  Lambda gehalten (Pfeil = Member-Zugriff über die Hausnummer,
  L3-Anker); das Textur-Fach „Steckdose" genannt (Fach ≠ Steckdose
  nachgeschärft); #define STB_IMAGE_IMPLEMENTATION und das
  Vertikal-Flip unbekannt (Ein-Datei-Bibliothek am LNK2005- und
  Präprozessor-Anker aufgelöst; Bildzeilen zählen von oben, UV von
  unten); beim Pitch-Limit zuerst „nahtlos weiterrollen" statt
  Stopper (am laufenden Viewer gefühlt statt gerechnet).
  **Hilfe:** Stationen-Format mit je einer Such- oder
  Vergleichsaufgabe; CShader-gegen-CTexture-Tabelle; Landkarte
  „Start gegen Schleife" als Spickzettel der Frame-Erzählung.
- 2026-10-07 · Model-Viewer V3-Abschluss, Textur und Orbit-Kamera
  (Development) — **Selbst:** die Rote-Kugel-Frage gestellt („wo mixe
  ich selbst, mit Verlauf?") und damit das Licht-Konzept von V4
  vorweggenommen; die vec4-Baustein-Frage präzise markiert („nur noch
  zwei Ziffern drin") und nach der 3+1-Auflösung die eigene
  vert-Zeile als dasselbe Muster wiedererkannt; beim
  ClearColor-Experiment Hypothese, Test, Alte-Fenster-Falle und
  Rückbau komplett allein (ClearColor = Fensterhintergrund selbst
  bewiesen); UV-Durchreiche und Textur-Nachschlagen getippt
  (texture() an den Dictionary-Anker gehängt), Gras-Kugel per F5;
  die fünf Orbit-Verdrahtungsstellen in main getippt, Drehen und
  Zoomen laufen — V3 damit vor dem Jam-Briefing fertig; zum
  Lernprozess zwei klare Ansagen: keine Zwischen-Experimente mitten
  im Baustein (verwirrt, Dateistand muss vertrauenswürdig bleiben)
  und am Tagesende „zu viel gemacht, wir müssen das zusammen
  durchgehen" — Durchgang eingefordert statt weitergerannt.
  **Fehlerbild:** v_Normal für eine vordefinierte Farbpalette aus
  Shader.cpp gehalten (es sind die Richtungs-Zahlen aus Steckdose 1;
  die Palette war nur das Rezept der FragColor-Zeile); Sorge, die
  geplanten Zwischenstufen seien „falsch gebaut" und wieder
  abzureißen (Beweisbild-Prinzip je Stufe war nicht als Plan
  erkennbar gemacht). **Hilfe:** Farbfabrik-Satz (der frag ist der
  einzige Ort, an dem Farbe entsteht; Normale/UV sind
  Zutaten-Angebote); 3+1-Befüllung des vec4 an seiner eigenen
  vert-Zeile; UV als Weltkarten-Bild vor dem Tippen; Orbit als
  „Kamera reitet auf unsichtbarer Kugel" an den Kugel-Generator
  gehängt; CTexture, CCamera, Fenster-Eingabe und GetAspectRatio als
  Fließband durch Claude (Builds grün); Stationen-Durchgang in
  Runden für den Tagesstoff angesetzt.
- 2026-10-07 · Pflegetag der Artifact-Seiten (Harness) — **Selbst:**
  den Konstruktionsfehler des Pflegetags gespürt, bevor er benannt war
  („dass beim Pflegetag die halt immer wieder wiederholt werden") — die
  Auswahl nach ältestem Stand prüfte tatsächlich jede Seite etwa alle
  zwölf Wochen erneut; das Ziel selbst formuliert: nur pflegen, was sich
  verändert, Abgeschlossenes heraus. **Fehlerbild:** Registerpflege
  (Zeilen im Verzeichnis) für Seitenpflege gehalten und deshalb das
  ganze Verfahren in Frage gestellt. **Hilfe:** Telefonbuch-Bild (der
  Index ist das Verzeichnis, die Seiten bleiben unberührt) und die
  Tabelle der nächsten sieben Pflegetage mit ihren eingefrorenen Quellen.
- 2026-10-07 · Model-Viewer V4, Richtungslicht im frag (Development;
  auf Isors Zuruf vorgezogen, zurück im V2-Modus — er tippt alles) —
  **Selbst:** die zwei Licht-Uniforms fehlerfrei nach dem
  u_Texture-Muster getippt; den brightness-Dreizeiler aus dem
  Pseudorezept selbst konstruiert (einziger Patzer ein Int-Literal
  statt 1.0) und dabei ungefragt auf die unäre Minus-Form umgebaut;
  den FragColor-Fehler vorab selbst gespürt („denke ich habs
  falsch"); SetVec3 komplett vorausgebaut (Deklaration und
  Implementierung nach SetMat4-Muster), bevor das Häppchen kam; am
  Schieberegler die Halbkugel-Einsicht selbst formuliert („die halbe
  Kugel ist schwarz"); nach dem F5-Beweis die erste eigene
  Shader-Design-Entscheidung: max-Untergrenze 0.35 statt 0.0 als
  Grundhelligkeit, mit Spielbegründung (nachts sichtbar, Toon
  braucht kein Vollschwarz) — Ambient selbst erfunden.
  **Fehlerbild:** den vec4-Konstruktor mit 3+4 Fächern befüllt
  (ganzes texColor statt Alpha-Float); im vorausgebauten SetVec3 den
  Matrix-Lastwagen glUniformMatrix4fv stehen gelassen (16 Floats für
  ein 3er-Paket — der stille Fehler ohne Konsolen-Text); Winkel
  ausdrücklich nicht vorstellbar (Aphantasie) — trug erst, als dot
  als Fach-mal-Fach-Rechnung ohne Winkel stand; mitten in der fast
  fehlerfreien Strecke das Selbstbild „Shader ist gar nicht meins"
  samt klarer Meldung „zu wenig Hilfe, ich verstehe immer weniger".
  **Hilfe:** Kugel-Querschnitt mit dot-Werten an drei Punkten;
  interaktiver Schieberegler mit Live-Rechnung und Pixel-Farbfeld
  statt Winkeln; Lastwagen-Tabelle glUniform1i/3fv/Matrix4fv; nach
  der Meldung Hilfe-Regler hoch: Vorlagen zum Abtippen statt
  Selbst-Herleiten (glUniform3fv-Zeile, main-Konstanten und
  -Aufrufe), Messzettel gegen das Selbstbild; Beweisbild-Vorhersage
  vor dem F5; Tippfehler- und Kommentar-Pass durch Claude.
- 2026-10-07 · Model-Viewer V4, Licht-Durchgang am lebenden Bild
  (Development) — **Selbst:** Experiment 1 mit Lesart A vorhergesagt
  („y = −1 heißt Sonne unten") und nach dem Gegenbeweis des Bildes
  beide Lesarten im eigenen Code verortet (u_LightDirection =
  Flugrichtung, toSun = Sonnenstand); den Orbit-Befund präziser
  formuliert als die Frage danach („die helle Seite bleibt am
  gleichen Punkt der Kugel, weil ich mich im 3D-Raum bewege, nicht
  die Kugel"); ungefragt die physikalische Grundfrage gestellt (ein
  echter Ball wäre rundum hell) — Auflösung indirektes Licht, die
  eigene 0.35 als Industrie-Antwort wiedererkannt; die
  Entfernungs-Idee selbst eingebracht (Vorgriff auf Punktlichter);
  die litColor-Kette korrekt gelesen (färbt alle Kanäle jedes
  Pixels, brightness skaliert) und die Mitfärbung der 0.35-Zone
  richtig vorhergesagt; Abendsonnen-Test und Rückbau selbst
  gefahren. **Fehlerbild:** Richtung gegen Position beim Licht
  (Lesart A statt B — dieselbe Falle, die beim Tippen das Minus
  trägt); der Orbit fühlt sich optisch falsch an trotz korrekter
  eigener Erklärung (Museum- gegen Drohnen-Modell benannt, Umbau
  geparkt); Lichtstärke und -farbe zunächst als getrennte Größen
  gesucht (ein vec3 trägt beides). **Hilfe:**
  Zwei-Lesarten-Tabelle vor dem F5, Bild als Schiedsrichter statt
  Claude; Nordpol-Zahlenkette ((0,−1,0) → Minus → (0,1,0) =
  Nordpol-Normale → dot 1.0); Directional-gegen-Point-Tabelle am
  Unity-Anker; Gras-Pixel-Rechnung für beide Zonen unter
  Abendsonne.
- 2026-10-07 · Model-Viewer, Abend-Marathon: Stufen → Stylized, V5
  Skybox, Boden und Optik-Stücke (Development; V4-Stufen und V5 auf
  Isors Zuruf vorgezogen, Session lief auf seinen Wunsch bis in die
  Nacht — „ich bin in Fahrt") — **Selbst:** floor-Stufen getippt und
  am Bild als „zu hart" verworfen, Ziel selbst benannt (Stylized
  Richtung Genshin); die alte max-Zeile nach dem Umbau selbst als
  Doppel-Deklaration erkannt („float davor wäre eine neue Lokale");
  beim CSkyBox-Abtippen die Konstruktions-Frage gestellt, warum
  glGenTextures diesmal VOR der Lade-Schleife kommt (CTexture-Muster
  gegengelesen); SetVec3-Namenskollision „skybox" nach Hinweis selbst
  aufgelöst und die Regel nachgefragt (Name zählt, nicht Typ); das
  Tiling-Problem der Wiese eigenständig per Seamless-Textur gelöst
  (eigene Quelle); die UV-Kachel-Frage fast richtig verortet (suchte
  in glTexImage2D — der Regler war die eigene Tiles-Konstante); den
  Rand-Fade als eigene Idee vorgeschlagen (statt Claudes
  Kamera-Nebel), komplett selbst getippt, selbst getunt
  (Start/End/Farbe) und die Alpha-Variante als zu teuer selbst
  vertagt; Zaun-gegen-Seil nach Widget und Bild in eigenen Worten
  fehlerfrei zurückerklärt; die Kamera-Bodengrenze (eigener Entwurf
  „Pitch je nach Zoom") nach Vorlage gebaut, F5 bestanden; beim
  Sonnen-Gizmo die Positions-Übersetzung selbst geahnt („−1 bis 1
  muss man übersetzen") und den Pfad-Kopierfehler allein über die
  eigene Uniform-not-found-Meldung gefunden und behoben; Blob-Schatten
  und Licht-Gizmo unabhängig selbst erfunden (Industrie-Standards);
  Settings-UI korrekt als „alles Float-Werte" durchschaut.
  **Fehlerbild:** die 36 Würfel-Ecken zunächst als „8 Flächen"
  verrechnet (danach selbst hergeleitet: 6×2×3); UV als
  „oben/unten am Objekt" statt Bildachsen gelesen; beim
  Richtungslicht Position mit Neigung verwechselt („wenn der Ball
  vorne Licht kriegt, müsste die Wiese davor auch…") — aufgelöst
  über die positionsfreie dot-Zeile und den Hauswand-Anker; length
  gegen max(abs) lange nicht greifbar (Interpolations-Niveau:
  Staffelstab mischt linear — Claudes Vorlagen-Fehler beim
  Kamera-Nebel auf der 4-Ecken-Platte sichtbar geworden); Frust-Spitze
  „verstehe immer weniger" mit klarer Regler-Ansage, danach stabil.
  **Hilfe:** Vorlagen-Niveau durchgehend; Türsteher-Skala als Bild
  für F_SHADOW_EDGE; interaktive Draufsicht mit Live-Pixel-Rechnung
  und Messregel-Umschalter; Zaun-gegen-Seil-Doppelbild mit
  Schritt-Zahlen; Lastwagen-/Netz-Anker wiederverwendet; Claude
  übernahm Konstanten, Kreuz-Zerschneiden, Toon-Ball-Textur,
  Kommentar-Pässe und zwei Direkt-Fixes auf Zuruf („mach du das
  kurz").
- 2026-10-07 · Model-Viewer, Nachtschicht-Ausklang: Gizmo-Feinschliff
  und Schatten-Experiment (Development) — **Selbst:** die
  Gras-auf-dem-Fleck-Idee als lückenlose Logik-Kette hergeleitet
  (Mesh → texturierbar → Farbe abdunkeln; die Kette stimmt) und im
  eigenen Experiment die beiden Mauern selbst benannt (Pol-Strudel
  der Kugel-UVs, fehlende Muster-Deckung — dabei wörtlich „damit es
  sich **einblendet**" gesagt und so das fehlende Blending selbst
  benannt); den Weiß-Entscheid für die Sonnenscheibe mitgetragen und
  die Grenze der flachen Scheibe verstanden (Bloom braucht
  Nachbar-Pixel); den Pfad-Kopierfehler am Unlit-Shader allein über
  die eigene Uniform-not-found-Meldung gefunden. **Fehlerbild:**
  Multiply und Additiv noch als ein Topf („normalerweise über
  Multiply"); die VS-Puffer-Kollision zunächst als eigener
  Kopierfehler gesucht (war keiner — `Kern/STOERUNGEN.md`).
  **Hilfe:** Experiment statt dritter Erklärung (der eigene Befund
  trug sofort); Mischmodi-Tabelle (Multiply dunkelt, Additiv hellt);
  VS-Reload-Regel benannt.
- 2026-10-08 · Model-Viewer, Outline-Baustein O1 (Development) —
  **Selbst:** das Kernproblem des naiven Inverted Hull selbst
  gefunden („die größere Hülle deckt den Ball zu"), bevor die
  Technik erklärt war; eigenen Gegenentwurf „Skalierung statt
  Normalen-Versatz" eingebracht (bei der Kugel mathematisch
  identisch) — übernommen, der Baustein schrumpfte damit von einem
  neuen Shader auf rund sieben Zeilen; die Transfer-Frage „dreht
  Culling mit der Kamera mit?" selbst gestellt; beim
  glDepthFunc-Warmup den Tiefentest selbst als „näher oder
  gleichauf" zusammengefasst. **Fehlerbild:** Inverted Hull brauchte
  drei Anläufe (Querschnitt zu abstrakt; erst Filmstreifen plus
  Zwei-Filter-Trennung trugen); Culling und Tiefentest anfangs zu
  „Tiefen-Culling" verschmolzen; MVP-Uniforms und der Zweck von
  matShadowModel zwei Tage nach V3 nicht mehr abrufbar
  (Frust-Spitze); Aufgabenrahmen-Sorge („ist ein zweites Objekt
  überhaupt erlaubt?") am Originaltext der Aufgabe aufgelöst.
  **Hilfe:** Filmstreifen-Diagramm, Zwei-Frames-Kamerabild und
  Glasuhr-Anker für die Wickelrichtung; MVP-Refresher als
  Fototermin-Tabelle; Konstanten und TODO-Führung in main.cpp durch
  Claude. Beim F5-Test deckte Isors korrekt getippter Culling-Block
  einen schlafenden Fehler in Claudes V3-Kugel-Generator auf
  (Dreiecke CW statt CCW gewickelt — ohne Culling nie sichtbar);
  Isors Diagnose am Bild („es macht kein Culling") traf den Kern,
  Fix im Generator durch Claude. Im V6-Review-Durchgang hielt Isor
  seinen Duplikations-Verdacht am Rest-Guard der Set-Methoden gegen
  Claudes „Parallelität"-Einschätzung — zu Recht: glUniform
  ignoriert −1 laut Spezifikation, der Guard fiel ersatzlos; eigene
  Funde dort: 512er-Log-Puffer, −1 als API-Faktum, Fallback-1.0,
  „könnte CWindow static sein?" selbst problematisiert.
- 2026-10-08/09 · Model-Viewer, Nachtteil: CApplication-Architektur,
  Review-Abschluss, Abgabe und Zeugnis (Development → Zeugnis) —
  **Selbst:** die Architektur dreimal zurückgewiesen, bis sie dem
  eigenen Denkmodell entsprach (Kommaliste „eindeutig nicht solid",
  Regions abgelehnt, Zeiger-Design nach C#-Lebenslauf eingefordert —
  „main nur erzeugen und Run"); im Stationen-Durchgang alle
  Prüffragen bestanden (this als Adresszettel aufs Objekt selbst
  nachgeschärft, Stack-Regel beim Rückwärts-Löschen selbst benannt,
  „Pointer sind auf null" als Kern der Teilabbruch-Sicherheit); die
  Unterrichtsregel „Zeiger nullen" selbst an den richtigen Platz
  geschoben (nur wer das delete überlebt); die Literale-Triage in
  der Geometry-Runde selbst angewendet und die Include-Trennung
  (extern gegen eigen) selbst gefordert; zum Abschluss die Pipeline
  frei und im Kern korrekt erzählt — inklusive Double Buffering —
  samt ehrlicher Selbstquote (90 % GL-Lesen, 70 % mit Vokabeln);
  Energie-Reflexion klar („im Defizit lerne ich langsamer, aber
  zuverlässig — Disziplin ist mein Ausgleich"). **Fehlerbild:** die
  Initialisierungsliste als Vererbung gelesen (C#-Doppelpunkt-Anker)
  und „Member mit Klammern" nicht einzuordnen; this zuerst auf „die
  Datei" statt das Objekt gezeigt; „erst löschen, dann deleten" als
  zwei Schritte gedacht und die Leak-Folge als „bis der Strom weg
  ist" (das Betriebssystem räumt beim Prozessende); in der
  Abschluss-Reflexion „macht ja alles der Konstruktor" — Stunden
  nach dem eigenen Leerer-Konstruktor-Beschluss; #define und
  value_ptr als offene Posten selbst benannt. **Hilfe:**
  Drei-Spalten-Vergleich der Member-Lebensläufe (C#-Feld /
  Wert-Member / Zeiger), Besitz-Tabelle roh/unique/shared,
  Fünf-Schritte-Lebenslauf eines Zeigers, MSAA-Proberaster;
  Zeugnis samt eigener Handy-Seite als Projekt-Abschluss.
- 2026-10-09 · Game Pitch, Ideenrunde (Brainstorm/Design, Start der
  Schicht Isor's Outbreak) — **Selbst:** das Marktsegment eigenständig
  recherchiert und als Profil formuliert (Koop-Kleinspiele, eigene
  Referenzliste mit Screenshots); den Core-Loop selbst entwickelt
  (Sammeln → Bauen → Outbreak) und dabei die beiden Schwächen des
  klassischen Pfad-TD selbst erkannt (Nahkämpfer läuft hinterher, enge
  Gänge töten die Physik) samt 7DtD-Blutmond als selbst herangezogener
  Lösung; Scope-Disziplin durchgehend selbst gehalten (Dungeons als
  Teil 2 geschnitten, „wir müssen klein bleiben", Insel als billigste
  Weltgrenze); die Werkbank-Gründung samt Auto-Timer im Gespräch selbst
  zu Ende gedacht; das Performance-Risiko (200 Gegner × Physik) selbst
  als Frage aufgemacht statt es zu übergehen. **Hilfe:** Einordnung der
  Gegner-Zielmodelle (Pfad/Belagerung/Aggro), Eskalationskurve als
  Antwort auf die Partielängen-Sorge, Dreistufen-Physikmodell,
  Genre-Referenzen (Dome Keeper, Dungeon Defenders, Solo Leveling,
  KonoSuba). **Fehlerbild:** keines — Design-Session ohne Code.
- 2026-10-10 · Game Jam, J1 bis J5a (Development, Lernmodus; ab J5b
  auf Isors Wunsch Claude als Schreiber wegen Erkältung) — **Selbst:**
  `IInteractable` angelegt und `CanInteract` als Sperre selbst
  vorgesehen; das Eimer-Muster (Schutz-Bool, Prompt leer nach Benutzung)
  ohne Anleitung aufs Portal übertragen; den Portal-Ablauf selbst
  entworfen (Spawn beim Gegner-Tod, Gegenportal in der anderen Welt,
  Zerstören nach Benutzung) und die Prüffrage „woher kennt B sein Ziel"
  in einem Satz vollständig beantwortet; die Anmal-Architektur selbst
  hergeleitet (Objekt kennt beide Sprites, ein allgemeines Skript,
  Spieler kennt nur eine Zahl); Gegner-Entwurf mit `IDamageable`,
  Enum Patrol/Attack und Raycast selbst; Patrol als Spawnpunkt plus eine
  Strecke mit Gizmo selbst vorgeschlagen; 2D-Physik auf 3D-Modellen
  selbst richtig eingeschätzt. **Hilfe:** Rolle des Aufrufer-Parameters
  (Truhen-Beispiel), TODO-Gerüst für `CanInteract` (Gedächtnis-Bool),
  Prefab hält keine Szenen-Objekte, Position statt Partner-Referenz
  (Zahlen-Tabelle), Rückgabe gegen Parameter, kleinschrittige TODOs für
  `Die()` bei Kopfschmerzen. **Fehlerbild:** Aufrufer-Parameter
  `Interactable` genannt; `Destroy(this)` statt `Destroy(gameObject)`;
  Inspector-Feld auf den Spieler statt `interactor`; `Mathf.Min` statt
  `Max` beim Begrenzen; Schaden als Rückgabetyp statt als Parameter;
  `Instantiate` ohne Position und `Init`-Ziele nicht über Kreuz.
- 2026-10-11 · Game Jam, J4 SceneLoader und J6 Paintable (Development,
  Lernmodus) plus Sandbox-Test — **Selbst:** den SceneLoader mit
  Helfer-Methode geschnitten und den Rückweg ins Menü selbst gefordert;
  für Paintable die Lösung „Spieler im Feld, `CanInteract` prüft das
  Inventar" selbst gefunden — besser als Claudes beide Vorschläge;
  Paintable Schritt für Schritt selbst getippt (Rückgabe von
  `FindWithTag` gespeichert, Alpha-Muster, Überblenden mit `Clamp01`);
  im Test den fehlenden Boden-Collider selbst gefunden; den Layer-Bedarf
  selbst hinterfragt und „Paintable geht genau einmal, wegen des Bools"
  selbst erklärt. **Hilfe:** `LoadScene` gegen `LoadSceneAsync`,
  Durchspiel-Tabellen je Fall für die Lade-Logik, Rückgabewert-Analogie
  zu `Instantiate`, Farbkopie-Muster für Alpha, Zahlenbeispiel zum
  Fortschritt; Test-Sandbox (TestPlayer, Kamera, Sprites) von Claude.
  **Fehlerbild:** Null-Prüfung verdreht (`==` statt `!=`), Laden synchron
  und im `if` versteckt, `LoadSceneAsync` danach doppelt; Menü-Sonderregel,
  wo die Null-Prüfung schon reicht; `GetComponent<Player>()` zur Suche in
  der Szene; Rückgabe von `FindWithTag` zuerst nicht gespeichert;
  einmal Review ohne vorheriges Speichern der Datei.
- 2026-10-12 · Game Jam, Fehlersuche Menü-Rückweg (Development, kurz,
  nachts und krank) — **Selbst:** die Ursache der Warnung „Can not play a
  disabled audio source" vorab richtig im Soundtrack-Manager des Teams
  vermutet, nicht im eigenen SceneLoader; selbst hergeleitet, dass beim
  Szenenwechsel alle Szenen-Objekte neu gebaut werden und ein frisches
  Awake bekommen; dass Destroy nicht sofort löschen kann; dass zwischen
  Skript und Engine ein Pointer stecken muss; dass reines C++ ohne Schutz
  weiterliefe und still Speicher beschädigen könnte. **Hilfe:** Ablauf
  der zwei Objekte (alter MusicManager mit DontDestroyOnLoad gegen neues
  Szenen-Objekt) als Tabelle; Destroy erst am Frameende; C#-Hülle gegen
  C++-Engine-Seite, Methoden als Code mit verstecktem `this`. **Fehlerbild:**
  angenommen, Destroy beende die laufende Methode, und der genullte
  Pointer sei der aufs Skript statt der vom Skript zur Engine.
- 2026-10-15 · Game Jam, Reflexionstext zur Review (Development, Text
  statt Code) — **Selbst:** den Arbeitsweg korrigiert, bevor er Arbeit
  kostete („ich sage was war und daraus machen wir ein text"); beim
  Gegenlesen drei Sachfehler im Entwurf gefunden (Board war Georgis,
  Asset-Vorgaben nicht vorab festgelegt, Absprache-Absatz falsch
  gewichtet); die Ursache der Art-Schnittstelle ohne Vorlage selbst
  benannt — nicht „Absprache gescheitert", sondern „die Rolle Technical
  Artist Lead fehlte, und die beiden Leads haben die technische Vorgabe
  nicht untereinander geklärt"; die eigene Kapazität vorab im Team
  angesagt und die Lead-Rolle bewusst an Unerfahrene abgegeben.
  **Hilfe:** Aufbau und Formulierung des Textes, Belege und Zahlen aus
  Repo und Schicht-Doku, Vorschlag zur Ablage außerhalb des Team-Repos.
  **Fehlerbild:** keines — kein Code.
- 2026-10-16 · Isor's Outbreak, GDD-Erstfassung (Brainstorm/Design,
  13.–16.10.) — **Selbst:** die Ressourcen-Verknappung als
  Spannungsquelle erfunden (abgebaute Quellen sind weg, die Laufwege
  wachsen von selbst) — sie ersetzte beide vorgeschlagenen Varianten
  einer festen Verteilungs-Regel; die Umfang-Schnitte nach dem
  Freigabe-Feedback durchweg selbst getroffen (Kampf auf den
  Basisangriff verkleinert, Fähigkeiten zu Erweiterungen, nur Mauern
  und eine Werkbank); Referenzen auf selbst Gekanntes begrenzt; selbst
  darauf bestanden, dass das GDD für sich steht (keine Uni-Sprache,
  keine Querverweise auf eigene andere Konzepte). **Hilfe:**
  Kapitelstruktur nach Aufgabenstellung und Recherche, Formulierung
  der Kapiteltexte, Konsequenz-Hinweise (Lücke statt Tor als Engpass,
  Hänger-Fall „alle am Boden", Pitch-Satz ans Verknappungs-Modell
  angepasst). **Fehlerbild:** keines — kein Code.
- 2026-10-16 · Pathmakers TD, GDD-Befüllung (Brainstorm/Design) —
  **Selbst:** das Wirtschaftssystem eigenständig entworfen (drei
  Ressourcen mit je einer Quelle, Income-Senden nach WMW-Vorbild,
  Arbeiter bauen Kacheln in der Mine ab) und Claudes einfacheres
  Modell begründet abgelehnt; das Rundenmodell mit
  Karte-leer-Bedingung selbst vorgeschlagen; die Oberfläche aus
  eigener Spielerfahrung korrigiert (Wirtschaftsbereich per Mausklick
  statt Hinlaufen, eingehende Sends bewusst verdeckt); eine
  Komfort-Mechanik (Beschleunigung gegen zähe Runden) bewusst
  herausgenommen; den überholten Engine-Rahmen im Session-Auftrag
  selbst erkannt. **Hilfe:** Genre-Einordnung und Referenzen (Legion
  TD 2, Isle of Arrows, Thronefall), Fairness- und
  Netzwerk-Konsequenzen, Formulierung der Kapiteltexte.
  **Fehlerbild:** keines — kein Code.
- 2026-10-17 · Pathmakers TD, GDD-Fertigstellung (Brainstorm/Design) —
  **Selbst:** das Wellenmodell beim Kapitel-Durchgang richtiggestellt
  (keine automatischen Wellen — die Sends sind die Wellen; das
  Festwellen-Modell stand als Missverständnis im GDD) und die Folgen
  mitentschieden; die Solo-Lösung erfunden (Selbst-Senden statt
  Sende-KI); den Standardweg als vorverlegte, versetzbare Kacheln
  vorgeschlagen; die Einkommens-Mechanik präzise spezifiziert (fester
  Wert je Monster, Grundeinkommen null, eigene Beispielrechnung); die
  eigene Idee eines zweiten Income-Timers aktiv zur Bewertung gestellt
  und nach der Gegenrechnung selbst zurückgezogen; Stil aus der
  eigenen Spiele-Linie begründet und den Toon-Shader bewusst aus dem
  Abgabetext gehalten. **Hilfe:** Konsequenz-Rechnungen (Früh-Rush →
  Gold-Startvorrat, Stillstand, Income-Farmen beim Doppel-Timer),
  Referenz-Recherche mit zwei Korrekturen (Rogue Tower, Thronefall),
  Asset-Kandidaten, Formulierung aller Kapiteltexte.
  **Fehlerbild:** keines — kein Code.
- 2026-10-17 · It's D.O.T, P1-Projektstart (Brainstorm/Design, bis in
  den 18.10.) — **Selbst:** den Migrations-Zuschnitt entschieden (nur
  MainMenu-Kette, Rest Neubau) und Claudes breitere Übernahme-Liste
  (Player, Health, Timer, Diagnostic) begründet abgelehnt; die beiden
  CS0246 nach dem Import selbst richtig diagnostiziert (fehlendes
  PlayerLook-Skript, fehlende Interfaces), bevor die Erklärung kam;
  die Editor-Fehler beim Erststart selbst auf den Layout-Altzustand
  zurückgeführt und per Default-Layout gelöst; Unity-Setup (Projekt,
  Pakete, UGS-Link) nach Checkliste eigenständig; die
  First-Selected-Lücke im Menü im Play-Test selbst gefunden.
  **Hilfe:** Versionslage einordnen (6000.5 gegen 6.3 LTS,
  Downgrade-Risiko), Export-Mechanik (Asset- gegen Code-Referenzen),
  Wiederfinden des Szenenwechsels (SceneLoader als ScriptableObject),
  Migrations-Edits, Header-Pflege und Schicht-Umzug durch Claude.
  **Fehlerbild:** Commit in GitHub Desktop mit altem Summary-Text
  abgeschickt (Titel-Dublette „V 0.0090"); die Szenenwechsel-Mechanik
  des eigenen Altprojekts nach sechs Wochen nicht mehr präsent —
  Suche in der Hierarchie statt im Project-Fenster.
- 2026-10-18 · It's D.O.T, Menü-Nacharbeit First Selected +
  SelectionGuard (Design/Development gemischt, Isor tippt) —
  **Selbst:** eingefordert, dass erst das Problem verstanden wird und
  er die Lösung zuerst sucht (Arbeitsweise-Korrektur an Claude); aus
  dem Fakten-Katalog den Weg B (Komponente je Panel) mitentschieden
  und den SelectionGuard als Update-Poll mit Last-Selected-Gedächtnis
  **selbst entworfen**; SelectOnHover selbständig gelesen
  (Unity-Interface erkannt) und das Single-Responsibility-Argument
  gegen ein Umschreiben selbst gebracht; Explicit-Navigation nach
  Anleitung komplett verdrahtet, Automatic-überspringt-Deaktivierte
  auf beide Restfälle angewandt, Automatic = Horizontal+Vertikal
  selbst erkannt; akzeptablen Restzustand selbst geschnitten.
  **Hilfe:** Fakten-Katalog zur EventSystem-Mechanik, Unterschied
  Inspector-Feld `firstSelectedGameObject` gegen
  `SetSelectedGameObject`, Automatik-überspringt-Regel (Fakt 7),
  `activeInHierarchy` gegen `activeSelf` erklärt, Gerüste und
  Header.
  **Fehlerbild:** Inspector-Feld statt Methode gesetzt (Konfiguration
  mit Aktion verwechselt); Guard ohne `return` (Meldung geloggt,
  dann trotzdem weitergelaufen); Gedächtnis-Variable vor dem
  Null-Check überschrieben (Merken und Wiederherstellen nicht
  getrennt) — nach Frame-für-Frame-Durchgang selbst verstanden.
- 2026-10-18 · It's D.O.T, Testarea-Design (Brainstorm/Design) —
  **Selbst:** die Systemliste der Testarea aufgestellt (Spieler,
  Nahkampf, simple KI, Portal, Loot, Quick-Slots — alles von Tag eins
  netzwerkfähig); die T1-Messung selbst als nicht
  entscheidungsrelevant herausgeschnitten; das Fall-Design entworfen
  (Wiederbeleben plus 10-s-Respawn am Herzobjekt, Loot-Container am
  Todesort) — löst den „alle am Boden"-Hänger aus dem GDD; die
  Quick-Slot-Hotbar als Minimalform gewählt und „Slot-Befüllung"
  aufgeklärt; eingefordert, dass jeder Baustein mit Design beginnt
  und NGO parallel neu gelernt wird. **Hilfe:** Budget-Rechnung
  (25–30 h realistisch neben Model-Viewer und Unterrichtsblock),
  Baustein-Schnitt B1–B7 mit Schätzungen, Konsequenz-Hinweise
  (Multiplayer-Aufschlag je System, Fernkampf als Reserve).
  **Fehlerbild:** keines — kein Code.
- 2026-10-19 · It's D.O.T, B1-Design-Runde (Brainstorm/Design) —
  **Selbst:** eigener Testarea-Entwurf als Startpunkt der Runde
  (Gym-Prinzip: alles existiert einmal, Zonen, Teleporter-Idee, wächst
  pro Baustein); Claudes CharacterController-Empfehlung mit extern
  eingeholtem Rat fundiert hinterfragt und den Rigidbody-Entscheid
  selbst getragen; die Erweiterbarkeits-Anforderung („Original-Code,
  später nur erweitern") selbst formuliert. **Hilfe:** Einordnung der
  Unity-Fallen (Editor-Ordner fliegen aus Builds,
  CC-Physik-Halbwahrheit, Terrain-Übertragbarkeit) und die
  Paket-Zerlegung des Movement-Umfangs kamen von Claude.
  **Fehlerbild:** keines — reine Design-Session.
- 2026-10-20 · It's D.O.T, B1-Blockout (Development, Isor baut) —
  **Selbst:** das Blockout eigenständig gebaut und das Raum-Konzept
  dabei selbst weiterentwickelt (komplett ummauerte Räume statt
  offener Zonen, daraus die Teleporter-Vorverlegung abgeleitet);
  Layer-Hygiene Ground/Wall unaufgefordert angelegt; Treppe exakt
  nach Maß; das Scene-Kamera-Problem präzise gemeldet („Boden wird
  weggecuttet"). **Fehlerbild:** „Editor-Wahrheit gegen
  Platten-Wahrheit" erneut (Szene ungespeichert gegengelesen —
  Wiederholung vom 2026-09-04); Maße nach Augenmaß statt Zahlen
  (Spawn-Abstände 29–43 m statt 2–3 m, Rampen 1 m kurz, beide
  Obstacles gleich hoch); versehentliche Verschachtelung (großes
  Herzobjekt als Kind des kleinen Parcours-Markers). **Hilfe:**
  Szenen-Gegenlesen direkt aus der Datei (Hierarchie mit
  Weltpositionen), Bauwerte-Tabellen, Dynamic-Clipping-Klickpfad.
- 2026-10-20 · Pathmakers TD, P1-Brainstorm (Brainstorm/Design) —
  **Selbst:** die Prototyp-Reihenfolge komplett selbst entworfen
  (Figur → Weg-Bau → Karte → Spawns → Gegner → Leben → Takt/Senden →
  Ressourcen → Wächter → Mine) und alle Schätzungen selbst gesetzt,
  bewusst mit Multiplayer-Aufschlag; Netz-first am eigenen Lernziel
  festgemacht; die Turm-Position gegen Claudes Einwand begründet
  gehalten (risikoarmer Baukasten, braucht die Systeme davor); die
  eigene Unsicherheit übers Abgabe-Soll selbst benannt und prüfen
  lassen. **Hilfe:** Abgabe-Soll aus dem Vorjahrestext (der Prototyp
  testet die Grundidee, Core-complete ist erst die Alpha), die
  Budget-Rechnung, Wächter-Lücke und Netz-Weggabelung als Einwände.
  **Fehlerbild:** keines — kein Code.
- 2026-10-21 · Pathmakers TD, P-B1 Projektstart und Übernahme
  (Development) — **Selbst:** Repo samt Unity-Projekt und eigenem
  UGS-Cloud-Projekt ohne Klickanleitung angelegt; Export/Import der
  Its-DOT-Basis eigenständig durchgeführt und die Build-Szenenliste
  selbst gefüllt; den NavMeshAgent fürs Klick-Movement selbst
  vorgeschlagen und tragfähig begründet (simpel, effektiv, kein
  Eigenbau); das eigene Steuerungs-Zielbild klar verteidigt (Modell
  B) und das GDD-Missverständnis offen benannt. **Fehlerbild:** beim
  Export die Abwahl-Liste nicht angewandt — alles importiert statt
  der Auswahl (NetTest, Alt-Szenen liefen mit; nachbereinigt); die
  eigene dokumentierte Steuerungs-Entscheidung vom 16.10. nicht mehr
  präsent. **Hilfe:** gitignore-Anker-Falle samt Gegentest,
  GUID-Abgleich der Übernahme, tote Verweise gefunden
  (NetworkManager-PlayerPrefab, Build-Liste), Modell-A/B-
  Gegenüberstellung mit GDD-Zitaten.
- 2026-10-21 · Pathmakers TD, Figur-Design-Runde (Brainstorm/Design) —
  **Selbst:** das Steuerungsmodell klar durchgesetzt und das
  GDD-Missverständnis offen benannt; den NavMeshAgent als Werkzeug
  selbst vorgeschlagen und tragfähig begründet; das Schalter-Prinzip
  (Komfort mit An/Aus als Settings-Vorsorge) selbst eingebracht,
  ebenso Status- und Steuerungs-Tafel als stehende Artefakte; den
  Komfort-Umfang bewusst abgewogen (Halten, Zoom, Marker gleich rein;
  Grenze und Edge-Pan schaltbar); das eigene Lernziel offen
  formuliert (länger raus aus C#/Unity, Multiplayer unverstanden,
  Step-für-Step, selbst tippen). **Fehlerbild:** NavMesh mit
  NavMeshAgent verwechselt — Agent-Werte für geteilt gehalten und
  deshalb Spiegel-Felder „zur Sicherheit" gewollt; am
  Komponenten-Bild aufgelöst, danach selbst für „direkt am Agent"
  entschieden. **Hilfe:** Agent-Feld-Tabelle mit Startwerten,
  Kamera-Geometrie als Skizze, das Ein-Besitzer-Argument samt
  Awake-Seed-Abgrenzung, die Modell-Gegenüberstellung.
- 2026-10-21 · Pathmakers TD, P-B1 Bau: Spawner, Motor, Klick-Befehl
  (Development, Isor tippt) — **Selbst:** PlayerSpawner nach eigenem
  Entwurf (Prefab-Zugriff und SpawnFor-Schnitt selbst vorgeschlagen);
  Motor-Entwurf im Kern richtig und zwei eigene Irrwege selbst
  zurückgenommen (Action im Motor, Rigidbody); die NGO-Kernlektion in
  drei Fragerunden selbst erarbeitet und fehlerfrei nacherzählt
  (16 Instanzen, je Rechner ein Agent, Input bleibt lokal, nur
  Positionen reisen, NetworkTransform als Radio); die Drossel-Idee
  fürs Halten selbst eingebracht, die Pixel-zu-Welt-Lücke selbst
  benannt; das Out-Parameter-Muster aus C++ selbst auf
  Physics.Raycast übertragen; den stummen Fehlversuch selbst aufs
  ungespeicherte Prefab zurückgeführt. **Fehlerbild:** Türsteher
  invertiert (IsServer statt !IsServer); fehlendes return im Guard
  und doppeltes if ohne else — das Fallthrough-Muster zweimal in
  einer Datei; GetComponent für die Szene-Kamera (Nachbar-Griff aufs
  falsche Ziel); Instantiate-Überladung mit Transform-Parent
  erwischt; ein Fix von drei ungespeichert und Prefab ungespeichert
  getestet (Editor-Wahrheit gegen Platten-Wahrheit, zweimal am Tag).
  **Hilfe:** Mathf.Infinity als Überladungs-Auflösung, Zeit- statt
  Frame-Drossel samt Zahlen-Trace und Reset-Ort, UI-Guard-Syntax,
  Debug-Leiter als Diagnose-Werkzeug, vier NGO-Schaubilder
  (Rechner-Kopien, Radio, Zeitleiste, Netz-Reisegut).
- 2026-10-21/22 · Pathmakers TD, P-B1 Bau: Kamera, Marker, Netz-Test
  (Development, Isor tippt) — **Selbst:** StrategyCamera-Erstwurf mit
  allen vier Aufgaben allein entworfen und getippt; Edge-Pan nach dem
  Streifen-Bild komplett selbst gespiegelt; Start-Snap und
  Zoom-Invertierung eigenständig ergänzt; den Plane-Bestand gegen
  Claudes Quad-Ansage verteidigt — und per Screenshot recht behalten;
  Marker-ohne-NetworkObject fehlerfrei hergeleitet; die Latenz selbst
  beobachtet, präzise beschrieben und die richtige Frage gestellt
  (Unity oder mein Code?); Zeiten eigenständig getrackt und als
  Messdaten geliefert. **Fehlerbild:** Bewegungsformel als „Position
  mal Richtung mal Zeit" gemerkt (Plus statt Mal); das +=-Delta
  zweimal mit Ist-Werten statt Nullen gefüllt; die vorgewarnte
  Color-Kopie-Falle trotzdem erwischt (Wert kopiert, nie
  zurückgeschrieben); beim else-if-Umbau das Halte-Reset verloren;
  falsche Action kopiert (Zoom statt Fokus) — durchweg benennbare
  Klassen, kaum Neues. **Hilfe:** Rand-Streifen-Bild mit
  Pixel-Vergleichen, Latenz-Zeitstrahl mit Millisekunden, Ring-Textur
  generiert, die out-Rollen-Trennung (Cache gehört der Methode),
  Zahlenbeispiele zu Formel, Drossel und Zoom-Schritt.
- 2026-10-22 · Pathmakers TD, P-B1-Reflexion (Isors eigene
  Einschätzungen) — **Selbst:** die eigene NGO-Faustregel destilliert,
  unaufgefordert und im Kern richtig („sehen das nur ich oder auch die
  anderen Rechner? → MonoBehaviour oder NetworkBehaviour"); die
  Motivation als zurückgekehrt benannt; die Abhängigkeit von
  gelieferten Vokabeln offen angesprochen und Wiederholung als eigenen
  Lernweg formuliert; den Design-Fortschritt selbst eingeschätzt
  („noch nicht gut, aber besser — ich denke an mehr Fälle"), was sich
  mit der Entwurfs-Reihe des Bausteins deckt; eigenständig einen
  Demo-Clip aufgenommen und im Datenbaum abgelegt; zum Abschluss eine
  eigene Zeit-Prognose gesetzt (alle Programmiersysteme bis Anfang
  Januar, danach Gestaltung und Feinschliff) — sie deckt sich,
  unbeabsichtigt, mit der Alpha-Linie des Moduls (08.01.,
  Core-Feature-Complete). Kein Fehlerbild — Reflexionsrunde ohne Code.
- 2026-10-23 · Pathmakers TD, P-B2-Design-Runde Weg-Bau
  (Brainstorm/Design) — **Selbst:** die Client-Vorhersage eigenständig
  hergeleitet (sofort beim Handelnden anzeigen, Host verifiziert
  nachträglich, die anderen bekommen es zeitversetzt — samt richtiger
  Einschätzung, dass der Cheat-Schutz dabei erhalten bleibt) und die
  Autoritätsfrage präzise gestellt („warum prüft der Host — woher kennt
  er die Daten?"); den Nahbau-Grenzfall gegen Claudes Hinlauf-Argument
  gefunden (berechtigt — dort ist die Latenz-Maske null); die
  Kategorie-Leiste als Lösung der eigenen Skalierungs-Sorge selbst
  entworfen (Slots für Kategorien, Auswahl am gebauten Platz —
  WMW-Sockel-Muster) und die Kachel-Frage (Textur gegen Objekt) als
  erste Design-Frage des Bausteins selbst erkannt; Portabilität des
  Systems und Zellgröße als Inspector-Wert als Anforderungen selbst
  formuliert. **Hilfe:** das Race-Beispiel mit Zahlen und die
  Stern-Topologie des Relays (warum Selbst-Verkünden nichts spart), der
  Rückroll-Preis der Vorhersage, die Trennung Quittung gegen Ergebnis,
  die Klick-Rechnung Leiste gegen Kreismenü, das Rig mit eigenem
  Ursprung als Umsetzung der Portabilität. **Fehlerbild:** keines —
  kein Code.
- 2026-10-23 · Pathmakers TD, P-B2 Bau: PathGrid (Development, Isor
  tippt; ~2 h, tief in der Nacht) — **Selbst:** Vector2Int für
  Rastergröße und Zellen als eigene, bessere Wahl; beide
  Übersetzer-Formeln im Kern auf Anhieb (Differenz, teilen, floor;
  Rückweg mit Zellenmitte); die GetLength-Frage präzise gestellt
  („.Length kann x und y nicht trennen" — richtig erkannt); die
  IsInside-gegen-IsOccupied-Verwechslung offen als Verständnisfrage
  markiert statt drumherum zu bauen; die eigene Müdigkeit als Ursache
  der späten Fehler selbst diagnostiziert. **Fehlerbild:** Adresse
  gegen Inhalt — die Zellposition als zu speicherndes Datum gedacht
  (Dictionary-Griff), am Schrank-Bild aufgelöst; Auto-using von VS
  unbemerkt übernommen (System.Drawing); SerializeField am falschen
  Feld (2D-Array statt Rastergröße — stille 0×0-Tabelle); die
  versteckte 2 in „mal 0,5f" (zweiter Besitzer der Zellgröße); an der
  Grenz-Prüfung drei Runden am selben if — Off-by-one an der Kante,
  dann zweimal Türrahmen statt Besucher geprüft (_gridSize statt
  gridPos — das Quelle-Ziel-Muster, diesmal beim Prüfen); die
  Türsteher-Ansage dreimal gelesen und nicht umgesetzt (Müdigkeit,
  selbst benannt). **Hilfe:** Schrank-Bild samt Widget (Index =
  Adresse, Inhalt = Zustand), Zahlen-Trace je Fehlrunde, Kontrollfrage
  „wen prüfe ich — Besucher oder Tür?", die zwei Türsteher-Zeilen nach
  dem dritten Anlauf vorgemacht; Kommentar-Pass wie vereinbart von
  Claude.
- 2026-10-24 · Pathmakers TD, P-B2 Bau: PathGrid-Gizmo und Sichtprüfung
  (Development, Isor tippt; müder Abend, Formeln auf eigenen Zuruf von
  Claude geliefert) — **Selbst:** die Drei-Blöcke-Struktur nach Gerüst
  gebaut und die Methode eigenständig an ihren Platz hinter Awake
  verschoben, ohne Zeilen zu verlieren; den Spawner-Türsteher nach
  Ansage selbst eingebaut; die Raster-Dichte-Täuschung selbst
  aufgeklärt (Boden-Textur trägt ihr eigenes Raster) und gewusst, dass
  Gizmos nur die Scene-View zeigt; alle Sichtprüfungen durchgeführt
  (Linien, Zieh-Test, am Ende zwei Würfel bei stiller Konsole).
  **Fehlerbild:** OnDrawGizmos in Awake von Hand gerufen (Unity-Events
  ruft die Engine — Transfer-Lücke „Methoden muss man rufen"); zweites
  Auto-using in zwei Tagen unbemerkt (Unity.VisualScripting);
  transform.y statt origin.y (CS1061); Linien- und Zellen-Logik in eine
  Doppelschleife vermengt (zwei verschiedene Obergrenzen in einem
  Loop, DrawLine fehlte ganz); beim Live-Dreh der Rastergröße im Play
  die IndexOutOfRange-Kaskade ausgelöst (Inspector-Soll gegen
  Array-Ist). **Hilfe:** das Drei-Blöcke-Gerüst, die Kanten-Formeln auf
  Zuruf („zu kaputt für Mathe" — legitime Regler-Nutzung), der
  GetLength-Fix auf „mach du bitte" von Claude ausgeführt, die
  Domain-Reload-Erklärung (Code-Tausch im laufenden Play tötet den
  Laufzeit-Zustand, Awake läuft nicht erneut — der eigene Null-Wächter
  maskierte den Verlust).
- 2026-10-24 · Pathmakers TD, P-B2 Bau: PathTileView, Abendabschnitt
  (Regler auf Zuruf: Claude schreibt, Isor klickt und redet; Durchgang
  in Stationen danach) — **Selbst:** im Abschluss-Durchgang alle drei
  Kontrollfragen im Kern richtig beantwortet (Start-gegen-Awake als
  Zustandsfrage, die Dicke gehört dem Prefab und nicht der Zellgröße,
  das Dictionary-Leck bei Destroy ohne Remove erkannt); Prefab-Bau und
  Verdrahtung nach Klickpfad selbst, Sichtprüfung bestanden (zwei
  Kacheln deckungsgleich mit den Gizmo-Würfeln). **Fehlerbild:** die
  View-Komponente zuerst aufs Kachel-Prefab gelegt statt aufs Rig
  (Verwalter mit Verwaltetem verwechselt) und dort das Grid-Feld füllen
  wollen — daran die Unity-Regel gelernt, dass Assets nie auf
  Szenen-Objekte zeigen können (Einbahnstraße Szene → Asset); viertes
  Auto-using in zwei Tagen (using static UnityEngine.UI.Image, von
  Claude geräumt). **Hilfe:** PathTileView komplett von Claude
  geschrieben (vereinbarter Abend-Regler), Einbahnstraßen-Erklärung,
  Klickpfade je Schritt.
- 2026-10-25 · Pathmakers TD, P-B2: PathTileView-Durchgang in vier
  Häppchen (Isor liest und erklärt, Claude korrigiert — auf Isors
  Einforderung: „Claude schreibt" war als gemeinsames Step-für-Step
  gemeint; als Arbeitsregel in Claudes Gedächtnis übernommen) —
  **Selbst:** Instantiate eigenständig in der Doku nachgeschlagen;
  Guard, Pivot-Halbhöhen-Hub und CellSize-Kopplung sauber erklärt;
  beide Synchron-Lecks als Paar verstanden (toter Eintrag gestern,
  herrenloses Objekt heute); bei der Reihenfolge-Frage den richtigen
  Instinkt („nach Remove fehlt der Griff") gegen das eigene
  „theoretisch egal" durchgesetzt und Destroy-markiert-erst korrekt
  übernommen. **Fehlerbild:** beim Nachschlagen die falsche
  Instantiate-Überladung erwischt und das Parent-Argument als Position
  gelesen (das Überladungs-Muster aus P-B1, spiegelverkehrt); das
  View-Dictionary als „eine Wahrheitsquelle" gelesen (die Tabelle
  führt, der Zettelkasten folgt) und die Leserichtung Grid-View
  verdreht (der View fragt das Grid, nie umgekehrt). **Hilfe:** die
  Überladungs-Gegenüberstellung, der Kopie-Dreischritt am
  Color-Falle-Anker vom 2026-10-21 (localScale liefert eine
  struct-Kopie, den Direktweg verbietet der Compiler), das
  Garderoben-Bild Tabelle-gegen-Zettelkasten.
- 2026-10-25 · Pathmakers TD, P-B2 Bau: TileGhost und
  BuildModeController (Development, Isor tippt) — **Selbst:** den
  TileGhost-Körper als ersten Step des Bausteins fehlerfrei im ersten
  Anlauf (ShowAt/Hide samt Ternary); den Skalierungs-Dreischritt vom
  Vortag korrekt übertragen; den UI-Schutz unaufgefordert aus dem
  eigenen ClickCommandInput übernommen; bei der Fehlersuche eigene
  Hypothesen angeboten (bools vertauscht? — Richtung richtig, Ebene
  falsch), die Debug-Zeile selbst eingebaut, abgelesen und wieder
  entfernt; die Log-Zellen 80+/−29 selbst vorgelesen — Schlussbefund:
  das System arbeitete korrekt, die Maus war nie über dem Rig-Raster
  (Doppel-Raster-Täuschung der Bodentextur, Game-View ohne Gizmos).
  **Fehlerbild:** NetworkBehaviour beim Abgucken vom ClickCommandInput
  mitkopiert (dort richtig, am Szenen-Rig falsch — über die eigene
  Faustregel aufgelöst); die Halbhöhen-Hub-Zeile zuerst ins falsche
  Skript gesetzt (Rig-transform statt Ghost — daraus die Regel „wessen
  Skript, dessen Transform"), dann hinter den Verbrauch der Kopie
  (Reihenfolge-Muster; Tausch blieb trotz zweier Ansagen liegen, im
  Kommentar-Pass von Claude gefixt); Begriffslücke „Rig" offen
  benannt; Prefab-Handgriffe halb ausgeführt (Box-Collider blieb dran,
  Surface Type blieb Opaque); „einigermaßen fertig" erneut nur im
  VS-Puffer (Editor-Wahrheit gegen Platten-Wahrheit). **Hilfe:**
  GameObject-gegen-Komponenten-Feld als Tabelle (Vorlage klonen gegen
  Instanz ansprechen), die Log-Deutungstabelle für die Diagnose,
  Klickpfade für Prefab und Materialien.
- 2026-10-25 · Pathmakers TD, P-B2 Bau: Bau-Modus-Schalter (Development,
  Isor tippt) — **Selbst:** die zwei Gameplay-Actions samt Reserve
  (Slot2/3) vorausschauend angelegt; OnEnable/OnDisable-Paar nach
  Guideline selbst gesetzt; den Bezeichner-Fix sauber mit Strg+R,R
  gezogen und die Inspector-Folge (leeres Feld nach Rename) nach
  Hinweis selbst geprüft; Kipp-Test eigenständig durchgeführt.
  **Fehlerbild:** IsPressed statt WasPressedThisFrame am Toggle (der
  Lichtschalter hätte je Frame gekippt — an der 12-Kipper-Rechnung bei
  0,2 s verstanden); der Türsteher-Block der Skizze beim Einbau
  ausgelassen (die bools kippten, niemand las sie — Wiederholung des
  Auslassen-Musters vom PathGrid-Abend); Tippfehler cancle im
  Feldnamen. **Hilfe:** die Update-Kopf-Skizze, das Lichtschalter-Bild
  für das Selbst-Umkippen, die Flacker-Rechnung.
- 2026-10-25 · Pathmakers TD, P-B2 Bau: Slot-Leiste (Development, Isor
  tippt; eigener Design-Feinschliff vorab: drei runde Panels, das linke
  als Grundzustands-Anzeige statt Pflicht-Modus) — **Selbst:** die
  Wer-kennt-wen-Frage richtig entschieden (die Leiste kennt den
  Controller — Einbahnstraße wie Grid und View am Morgen); die
  expression-bodied Property selbst vorgeschlagen und nach der
  Frisch-gegen-eingefroren-Erklärung eingeordnet; den UI-Bau samt
  Layout Group weitgehend allein; die BuildBarUI bis auf einen Punkt
  fehlerfrei; den unklaren Begriff („Klick-Türen") sofort nachgefragt
  statt zu raten; die eigene Ordner-Entscheidung Scripts/HUD (Ingame)
  gegen Scripts/UI (Menü) begründet verteidigt — Claudes
  Verschiebe-Ansage war die schlechtere Wahl und wurde zurückgenommen.
  **Fehlerbild:** das public an den beiden
  Relay-Methoden erst nach zweiter Ansage gesetzt; die
  Checkbox-vor-dem-Wert-Falle am Layout Element (Zahl eingetragen,
  Haken vergessen — Buttons kollabierten auf Textbreite). **Hilfe:** der
  Multi-Select-Griff für die Layout-Checkboxen, der OnClick-Klickpfad,
  das Färbe-Snippet mit gespiegeltem Ternary, die Alpha-0-Vorwarnung
  bei frischen Color-Feldern.
- 2026-10-27 · Pathmakers TD, P-B2: Eigendurchgang und Auftragskette
  (Development, Isor tippt) — **Selbst:** vor dem Weiterbauen einen
  kompletten Eigendurchgang aller sieben Skripte eingefordert und zu
  rund neunzig Prozent korrekt erzählt (die Array-gegen-Dictionary-
  Wahrheits-Trennung vom Vortag fest verankert, die Snap-Erklärung
  druckreif, OnNetworkSpawn als geerbte überschriebene NGO-Methode
  eingeordnet); die Orchestrator-Frage und die Event-Frage selbst
  gestellt und beide an den eigenen Regeln gemessen (Puls je Phase,
  Event erst ab dem zweiten Zuhörer); den Multiplayer-Knoten selbst
  benannt und am Welt-überall-komplett-Modell gelöst; die
  Dequeue-Mechanik selbst nachgeschlagen; beide Durchgangs-Fragen zur
  Kasse richtig (Abräumen in beiden Fällen, Zettel gegen Objekt selbst
  hergeleitet); den Bau-Test-Crash per Ausschluss-Kette mit auf das
  falsch verdrahtete Prefab eingegrenzt; erste End-to-End-Kachel
  gebaut. **Fehlerbild:** PathGrids Hauptjob als „anzeigen" gewichtet
  (Gizmo ist Editor-Röntgenbild) und den Anzeige-Job der BuildBar
  unterschlagen; „das Dictionary ist null"-Fehldeutung (Existenz gegen
  Zustand, erneut); EnqueueOrder zuerst mit Remove statt Add und ohne
  Enqueue; beim Verdrahten das falsche Prefab ins Queue-Feld gezogen
  (PathTile statt PathTileGhost). **Hilfe:** die Momente-Tabelle
  Bestellung/Antritt/Ankunft, die Soll-Struktur beider Methoden nach
  dem Verlaufen, die Klick-Block-Stationen samt isPressed-gegen-
  WasPressedThisFrame-Kontrast; Claudes früherer Crash-Trace zur
  Sammlungs-Wahl wurde beim Nachrechnen gemeinsam präzisiert (der
  Guard hätte gegriffen — die Regel „frage die Quelle, aus der du
  nimmst" bleibt).
- 2026-10-26 · Model-Viewer, Feedback-Kür: Ordnerstruktur + zwei neue
  Objekte (Development, Isor tippt alles) — **Selbst:** den kompletten
  Ordner-Umzug allein ausgeführt (Dateien verschoben, .vcxproj-Pfade
  und Include-Suchpfad als XML von Hand, beim Gegenlesen fehlerfrei;
  Filter in VS angelegt); die Filter-Lösung kritisch hinterfragt (ob
  die OCE Platte oder VS-Ansicht meint — berechtigte Frage, beides
  abgedeckt); den Würfel-Generator fehlerfrei getippt und die
  Zähl-Methode Flächen × Ecken = Listeneinträge selbständig auf die
  Pyramide übertragen; die Pyramiden-Verdrahtung ungefragt allein
  vorgezogen (Member, Destruktor, Stationen, Run — zu ~90 % richtig);
  die Schatten-Blob-Berührung am Würfel selbst entdeckt und die
  Design-Lösung (Abstand statt Grafikfeature) selbst vorgeschlagen.
  **Fehlerbild:** Normalen zunächst als „Richtung zur Sonne" gedacht
  (über das eigene toon.frag aufgelöst: Mesh liefert Flächenrichtung,
  Shader rechnet Licht); Pyramide erst als drei offene Seitenflächen
  entworfen (fehlender Boden — Körper müssen schließen); beim
  Solo-Verdrahten drei Copy-Paste-Reste (Pyramiden-Daten in
  m_pCubeMesh = Leck plus nullptr, RenderPyramid mit Würfel-Mesh und
  -Position, geliehene Würfel-Konstanten) — zwei Fehler verdeckten
  sich gegenseitig. **Hilfe:** die Drei-Welten-Tafel
  (Platte/vcxproj/Filter), die Ebenen-Tafel Punkt→Fläche→Würfel→Liste,
  der Normalen-Querschnitt Kugel gegen Würfel, die
  Ecken-Nummern-Bilder, die Rechenprobe 6 × 6 × 8 = 288.
- 2026-10-27 · Abend-Reflexion in zwei Teilen (Isors eigene
  Einschätzungen, auf eigenen Wunsch ausführlich besprochen) —
  **Selbst:** die Unreal-Erfahrung nüchtern eingeordnet (RAM-Hunger,
  dichtere Oberfläche, „aktuell nicht meins" — deckt die
  Stack-Entscheidung); die eigene Bauweise als „Einzweck-Komponenten,
  später verallgemeinern" beschrieben und damit unwissentlich die
  YAGNI-Regel der eigenen Guidelines formuliert; das
  Junior-Selbstbild („10 Prozent") offen benannt samt eigener Diagnose
  „Praxis-Volumen fehlt, nicht Arbeitsweise"; das Leere-Blatt-Problem
  präzise beschrieben und als Fortschritt festgehalten, Systeme
  inzwischen selbst aufbauen-sagen zu können; das Wochenziel nach
  Claudes Budget-Einwand mit den echten freien Stunden
  zurückkorrigiert (acht Stunden je Tag, Sockel P-B2 plus P-B3, Rest
  ist Vorsprung); die Langfrist-Last selbst sortiert
  (Selbstständigkeits-Fragen in die 2027-Planungsphase, Sparen als
  Brücke, Worst-Case-Pfad benannt); Equipment nach der eigenen
  Kaufregel vertagt; das Scharfschalten des Drei-Gewohnheiten-Plans
  bewusst abgelehnt mit der Begründung, genau an der Lerngrenze zu
  arbeiten — gut kalibrierte Selbsteinschätzung. Kein Fehlerbild —
  Reflexionsrunde ohne Code. **Hilfe:** Belege gegen das
  Impostor-Gefühl aus dem Lern-Log der Woche, die Budget-Rechnung,
  die Geparkt-mit-Adresse-Sortierung des März-Bergs, Zeugnis als
  angebotenes Werkzeug auf Zuruf.
- 2026-10-28 · Pathmakers TD, P-B2: Netz-Block — Szenen-Ordnung,
  Gym-Bootstrap, PathGridNet, Kassen-Umbau (Development, Isor tippt) —
  **Selbst:** den RPC-Entwurf eigenständig aufgestellt (zwei Methoden,
  Träger-Frage selbst mit „separates Netz-Objekt" beantwortet — wurde
  die Entscheidung); die API-Wende selbst gelöst (Obsolet-Hinweis der
  IDE gelesen, [Rpc(SendTo…)] samt InvokePermission eingebaut, die
  Server-Verriegelung der Durchsage aus eigenem Schluss); die
  Szenen-Aufteilung nach dem Drei-Körbe-Gespräch allein umgesetzt,
  inklusive Selbstkorrektur beim NavMesh; Durchsage-Rumpf und
  Kassen-Umbau fehlerfrei getippt; die richtige Systemfrage gestellt
  („kommt die Durchsage bei Clients je an?") und nach dem
  Zustell-Diagramm den Ablauf selbst sauber nacherzählt; das
  Vorlage-gegen-Instanz-Muster im Bootstrap nach Erklärung selbst
  gefixt; NetworkManager.Instantiate als Leser-Täuschung eingeordnet
  (geerbte statische Methoden). **Fehlerbild:** die zwei RPC-Regler
  (SendTo gegen InvokePermission) zweimal vermischt — „läuft nur beim
  Host" auf die Durchsage übertragen und einen Abfang-Ort für die
  Nachricht gesucht; im Bootstrap v1 ein Feld für Vorlage und Instanz
  zugleich (GetComponent überschrieb den Inspector-Wert, Instantiate
  fehlte); GameObject als Reisegepäck geplant (Geist-Buchhaltung mit
  Welt-Zustand verwechselt); redundanter IsHost-Guard im Brief.
  **Hilfe:** die Zwei-Regler-Tabelle, zwei Zustell-Diagramme
  (Brief-Weg, Postamt-Zustellung), die Weiche-Erklärung (kein Invoke —
  normaler Aufruf), Doku-Recherche zur NGO-2.7-API; Claudes Awake-Rat
  und das ServerRpc-Rezept waren veraltet — beide Fehlerrunden gehen
  auf Claude, Isors Umsetzungen waren jeweils korrekt.
- 2026-10-28/29 · Pathmakers TD, P-B2: Abbau-Panel, Lauf-Storno,
  Relay-Beweis (Development, Isor tippt) — **Selbst:** den bisher
  besten Entwurf vorgelegt (Klassen, Zuständigkeiten, Methoden und
  Reisegepäck vorab benannt; die einzige Lücke — das Zwischenspeichern
  der Zelle — später selbst wiedergefunden; Isors eigene Einschätzung
  deckt sich mit Claudes); das View-Dictionary-Aha selbst
  durchgearbeitet (Prefab gegen lebende Instanz) und die
  Layer-Skalierungs-Frage selbst aufgeworfen; den HasArrived-Exploit
  beim freien Testen selbst gefunden und selbst diagnostiziert
  (zielbezogen gegen auftragsbezogen); Claudes Rückkehr-Empfehlung mit
  einem Spielgefühl-Argument begründet überstimmt (die Figur gehorcht
  dem letzten Befehl); CancelAllOrders fehlerfrei getippt; den
  Return/Out-Irrweg an der Button-Methode selbst aufgelöst (void, die
  Zelle reist im Brief); die On…Clicked-Namensgrenze selbst gezogen
  (ShowPanel ist kein Button); beide Relay-Testläufe selbst geplant
  und gefahren; die Abschluss-Reflexion selbst einsortiert (Verstehen
  vor Tempo als bewusste Wahl, der Block-Zuschnitt als eigentliche
  Quelle des Schätzfehlers). **Fehlerbild:** ClosePanel mit SetActive(true)
  (Kopier-Falle); im Verwalten-Klick die Klick-Abfrage vergessen (lief
  jeden Frame — Hover hätte das Panel dauergeöffnet); Camera.current
  statt des gecachten Felds, im zweiten Anlauf Camera.main (erst der
  dritte nahm _camera); ein redundantes inneres if; ein
  Sicherheits-Reset der Zelle auf (0,0) erwogen (ein gültiger Wert
  taugt nicht als Leer-Marke); die Geister- und Kachel-Dictionaries
  zwischenzeitlich zu einem verschmolzen. **Hilfe:** das
  Stationen-Diagramm des Abbau-Klicks, die Drei-Sorten-Tabelle
  (Hover-Geist, Quittungs-Geister, echte Kacheln), die
  Objektmitte-statt-Treffpunkt-Regel, die OnClick-String-Warnung vor
  dem Umbenennen, das Klickfeld zur Lauf-Konflikt-Gabel.
- 2026-10-29/30 · Pathmakers TD: P-B3-Design-Runde (Karte, Spielstart,
  Rejoin) und Meilenstein-Planung in Etappen (Brainstorm/Design) —
  **Selbst:** den kompletten Karten-Entwurf vorgelegt (vier gleiche
  Gebiete mit allen Maßen, Baumring, Wirtschaftszone, Fluss als
  Trenner — wurde fast unverändert der Beschluss); die
  Terrain-Systemfrage präzise gestellt (vier Terrains oder eins mit
  vier NavMesh-Zonen); das Rejoin-Risiko selbst benannt und die
  Anbau-Architektur mitentschieden (Host hält das Original-Datenpaket,
  stabile PlayerId als Anker); die Gebiets-Kennzeichnung per Zahl
  statt Farbe selbst gewählt (eigenes Farbsehen mitgedacht); die
  Etappen-Form der Planungsrunde selbst vorgeschlagen (ein Meilenstein
  je Block, erst besprechen, dann bauen); die Meilensteine selbst
  terminiert — eigene Zeitschätzungen je Gewerk (Coden Ende November,
  Panels Mitte bis Ende Dezember, Ferien für die Optik), Claudes
  19.12.-Vorschlag begründet auf den 26.12. gedreht (zwei Wochen
  Puffer reichen, drei verschenken Bauzeit), Streichkandidaten benannt
  (Mine plus Arbeiter nur bei Unerwartetem) und den Umfang gegen
  Übertreibung verteidigt (kein Trailer — gehört nicht zum
  Semesterprojekt). Kein Fehlerbild — Planungsrunde ohne Code.
  **Hilfe:** die Uni-Definitionen Prototyp/Alpha/Beta/Gold aus den
  Semester-Unterlagen, die Wächter-Zusage-Prüfung am GDD-Wortlaut
  (Claudes Streich-Empfehlung wurde daraufhin zurückgenommen), die
  Fertig-Linien-Mechanik als Gerüst des Plans.
- 2026-10-30 · Pathmakers TD, P-B3: Editor-Vorarbeit — **Selbst:**
  GameWorld-Szene samt Terrain unaufgefordert vorbereitet; Zellen→Meter
  selbst umgerechnet (110×150 Zellen → 220×300 m), eigenständig
  Rand-Reserve aufgeschlagen und das Terrain auf Layer Ground gesetzt.
- 2026-10-30 · Pathmakers TD, P-B3: Karten-Bau und Designrunde
  Monster-Lauf — **Selbst:** die vier Zonen nach dem Gizmo eigenständig
  bemalt; Prefab samt Spawn-/Despawn-Kindern exakt nach Ansage gebaut
  (alle Werte beim Gegenlesen korrekt); vor dem Coden gestoppt und eine
  Designrunde eingefordert („bevor wir Scripts schreiben, wissen, was
  wir machen"); das Rollback-System („Last known good") selbst
  vorgeschlagen; die Schwäche des Wasser-Modells selbst benannt (es
  ignoriert Umweg-Arme); die Nie-zurück-Regel selbst gefunden, aus der
  das Wander-Modell wurde; Claudes Diagonal-Fehler im
  Gabelungs-Diagramm erkannt (Kacheln verbinden nur orthogonal);
  Solo/Multiplayer-Trennung der Routen-Anzeige samt Tutorial-Abfrage
  selbst entworfen. **Hilfe:** die Layer-Falle beim NavMesh fand
  Claude in den Inspector-Screenshots (zuvor eine Fehlerrunde mit zu
  flacher Y-Spanne — Claudes zu knapper Wert); die Formalisierung
  „echte Gabelung" und das Flur/Kreuzungs-Denken; die
  Ausbaustufen-Logik und die Bau-Reihenfolge nach Abhängigkeiten —
  Erfahrungslücke offen benannt und Erklärung eingefordert
  („warum fängt man beim untersten Teil an?"). **Fehlerbild:** anfangs
  Durchrechnung und Monster-KI vermengt (Raycast-Modell), im Gespräch
  selbst aufgelöst.
- 2026-10-31 · Pathmakers TD, P-B3: Zusammenhangs-Gizmo, Flutfüllung
  (Development, Isor tippt) — **Selbst:** die Weggabelung „Prüfung
  viermal kopieren?" selbst erkannt und beide sauberen Auswege selbst
  vorgeschlagen (private Methode oder Array + foreach); das
  Nachbar-Array eigenständig vor die Schleife gezogen und
  wiederbefüllt statt je Durchlauf neu angelegt; die foreach samt
  Dreifach-Prüfung (IsInside, IsOccupied, !Contains) nach Ansage in
  Worten fehlerfrei getippt; TODO 2 und 3 unaufgefordert
  vorweggenommen. **Fehlerbild:** Kanten-Klemmen zuerst blind (immer
  −1 statt nur bei „draußen" — nach dem 11,9-m-Zahlenbeispiel selbst
  auf IsInside umgebaut); FloorToInt auf eine Ganzzahl (unklar, dass
  TranslateToGridPos schon rundet); while-Bedingung invertiert
  (<= 0 — Schleife wäre nie gelaufen); „frei" und „belegt"
  verwechselt (begehbar heißt occupied); Konstruktor nur als „selbst
  schreiben" im Kopf — die eigenen new-Aufrufe nicht als
  Konstruktor-Aufrufe erkannt. **Hilfe:** nach „ich komme nicht mit"
  die Zerlegung in Mini-Schritte (einer je Runde) mit der
  Zettelstapel/Besuchsbuch-Metapher und einer Trace-Tabelle über drei
  Kacheln; die Doppelrolle von reached (Besuchsbuch und Ergebnis)
  erklärt; die Endlos-Falle vorab markiert: der Gerüst-Hint der
  Vorsession („IsOccupied answers inside + occupied") war falsch,
  IsOccupied meldet Draußen-Zellen als belegt — ohne IsInside wäre
  die Füllung ins Endlose gelaufen (Editor-Freeze).
- 2026-10-31 · Pathmakers TD, P-B3: GameWorld spielbar, Rig-Bug,
  Bau-Regel (Development, Isor tippt) — **Selbst:** den
  Falsch-Rig-Bug in einem kompletten eigenen Debug-Durchgang
  eingekreist (Hypothese PathTileView → Debug.Log → kam nie an →
  Hypothese verworfen → Queue → Grid-Name geloggt → Rig 4 überführt);
  die Zellzählung von zwei Seiten (17 bzw. 14 bei 30er-Raster) war
  ein konsistenter Doppelbeleg für Index 16, ohne dass er es merkte;
  die FindFirst-Deprecation selbst in der Unity-Doku gefunden und
  den Kern selbst gezogen („wir können das so nicht ausführen, wir
  müssen definieren, welches wir bekommen"); die Richtung der Lösung
  (Rig-Zuweisung beim Spawn statt Suche) selbst skizziert; den
  Szenen-Umzug großteils selbst verdrahtet (Panel an allen vier Rigs,
  Panel→Netz); die Bau-Regel selbst eingefordert („kann nicht sein,
  dass er baut, obwohl er nicht ankommt") und die Architektur-Unruhe
  richtig gespürt (Regler gehört nicht in die Queue — der Motor ist
  „the only place that talks to the NavMeshAgent").
  **Fehlerbild:** beim Szenen-Kopieren SpawnPoints vergessen und die
  alte Kamera behalten (gerissene Szenen-Verweise); HasFullPath
  zuerst als Konstanten-Vergleich geschrieben
  (NavMeshPathStatus.PathComplete == 0 — immer wahr, der Agent kam
  im Ausdruck nicht vor); Fehlannahme „Live-Abfrage geht doch nicht
  als Property" (Pfeil-Property wird bei jedem Lesen neu
  ausgewertet, Gegenbeispiel stand in HasArrived direkt darüber);
  das Full-Path-Tor erst in die Gesamt-Bedingung gehängt
  (Queue-Freeze: Verwerfen hätte nie aufgeräumt), nach der
  Zwei-Fälle-Tabelle selbst umgebaut; Schritt 2 vor Schritt 1
  getestet (Compile-Fehler als Szenenlisten-Problem gedeutet).
  **Hilfe:** die Stationen-Tabelle der Fehlerkette (Maus-Ghost
  richtig · Queue falsch · Netz richtig); Instance-ID-Ordnung als
  Erklärung, warum „First" nicht Hierarchie heißt; die
  pathStatus-Drei-Werte-Tabelle (PathPartial = Flussufer-Fall);
  stoppingDistance als schon existierender „kurz davor"-Regler; das
  Zwei-Ebenen-if-Gerüst; zweimal Tempo rausgenommen auf Isors Zuruf
  („wir machen gerade zu viel auf einmal").
- 2026-10-31 · Pathmakers TD, P-B3: Architektur-Checkup, MatchSetup
  fertig, Panel-Ausstieg (Development, Isor tippt) — **Selbst:** den
  Architektur-Maßstab selbst eingefordert (Sauberkeit vor Tempo, als
  Lernziel begründet) und den Lese-Checkup beauftragt; Option a (ein
  Controller beim Spieler) nach der Besitz-Abwägung gewählt; den
  A2-Spawner-Umbau nahezu fehlerfrei getippt (Game-Id-Schleife,
  continue bei 0, minus 1); TryOpenTilePanel fehlerfrei auf bool
  gebracht und den Baumodus-Ausstieg nach der Update-Landkarte richtig
  gesetzt; das Lauf-Pendeln selbst gemeldet und nach der
  Bremsweg-Erklärung eigenständig über die Agent-Werte gelöst
  (AutoBraking/Beschleunigung); den Szenen-Umbau (BuildMode-Objekt,
  Einzel-Ghost, Verdrahtung, Testarea-MatchSetup) weitgehend allein
  durchgezogen. **Fehlerbild:** die A1-Try-Methode invertiert gebaut
  (erst „null → raus", dann die Suche — unerreichbarer Code) und ohne
  return true, die zwei Tore (Update, EnqueueOrder) nicht verdrahtet —
  Umbenennen allein verdrahtet nichts; beim Szenen-Umbau den
  Controller im Prefab übersehen (dazu ein Instanz-Zusatz in der
  Testarea); zweimal „ist drin" gemeldet, während die Datei
  ungespeichert war; die Zwei-Welten-Struktur von Update (return
  trennt Verwalten und Bauen) erst mit der Landkarte gesehen —
  „irgendwie bin ich doof" war keins: die Verwechslung zweier
  Aufruf-Stellen derselben Methode. **Hilfe:** die Befundliste des
  Checkups (A1–A7 plus Formkram, abgearbeitet nach Isors
  Priorisierung); die Bremsweg-Formel Tempo²/(2×Beschleunigung) mit
  Zahlenbeispiel; die Update-Landkarte; die YAML-Zählungen, die den
  Prefab-Rest und den Testarea-Zusatz fanden; totes _view-Feld der
  Queue als Fund erklärt (seit dem Kassen-Umbau ungelesen).
- 2026-11-01/02 · Pathmakers TD, P-B4-Start: Weg-Kopf, Standardweg,
  Kachel-Sperre (Development, Isor tippt) — **Selbst:** im
  Verständnis-Check die Doppelaufgabe des Builders (Raster belegen
  UND Kacheln zeigen) selbst hergeleitet, bevor sie erklärt war;
  den MonoBehaviour-lokal-Ansatz im Entwurf richtig begründet
  („überall einmal gleich gemacht"); Stück 3 (Sperr-Liste, zwei
  Methoden, Builder-Aufrufe, Netz-Wächter) in einem Wurf fehlerfrei
  über drei Dateien gebaut — nur Stil-Trim nötig; die
  Panel-Design-Frage der End-Zellen selbst aufgemacht und richtig
  zum Playtest vertagt (Konsistenz-Argument: gleiches Aussehen
  braucht gleiches Verhalten). **Fehlerbild:** die Klemm-Korrektur
  beim Herausziehen in Methoden zur Weiche umgebaut (return im if,
  Normalfall lief in erfundenes Vector2Int.zero — in beiden
  Methoden gleich, vom Gizmo-Test nicht aufdeckbar, weil der
  Spawn-Marker immer außen liegt); die Schleifen-Bedingung ohne den
  Läufer geschrieben (exitCell.x < entryCell.y — konstant wahr,
  Endlosschleife mit Instanziierung je Durchlauf; dieselbe Familie
  wie der Konstanten-Vergleich vom 2026-10-31), dazu die falsche
  Achse (y statt x) und einmal mehr die Einschließlich-Grenze
  (< statt <=, Eintrittszelle wäre leer geblieben — der Hinweis
  stand vorab im Chat). **Hilfe:** die Zwei-Fälle-Tabelle der
  Rückgabe (außerhalb/innerhalb mit echten Zellnummern); die
  Kanten-Rechnung 60÷2=30 kippt raus, 0÷2=0 bleibt drin (warum die
  Klemme links nie anspringt); Warnung vor Play bei der
  Endlosschleife; das Gerüst mit drei TODOs samt
  Einschließlich-Hinweis.
- 2026-11-02/03 · Pathmakers TD, P-B4: Monster-Pipeline und
  Sende-Kette (Development, Isor tippt) — **Selbst:** die
  Panel-Basisklasse selbst vorgeschlagen und richtig begründet
  (geteiltes Zeigen/Schließen hoch, Knöpfe und Kontext in die Erben);
  den SendBuildingSelector in einem Wurf fast fehlerfrei gebaut,
  Enable/Disable der Action unaufgefordert nach Hausmuster; den
  Player-Doppel-Spawn selbst bemerkt und auf das frisch gefüllte
  Default-Player-Feld eingegrenzt; die Setter-Frage am Steckbrief-SO
  gestellt und das Typ-gegen-Exemplar-Argument übernommen; die
  Wegpunkt-Naht hinterfragt („Despawn ist doch immer klar?" — die
  Besitz-Antwort saß danach); eine ehrliche Architektur-Durchsicht
  eingefordert und das Fließband verlangt, als es chaotisch wurde;
  Refactoring bewusst auf den grünen Stand gelegt (Klickfeld).
  **Fehlerbild:** dreimal gekippte oder halbe Wachen an einem Abend —
  `clientId == 0` warf den Host raus (Host hat ClientId 0; die
  0-Prüfung gehörte auf die Game-ID), die Bereichs-Wache erst mit
  `> 0 || <=` (alles flog raus), dann `> 0` statt `< 0` belassen
  (−3 schlüpfte durch); bei Instantiate den Rückgabetyp als
  NetworkObject erwartet („nicht kompatibel") statt „gibt zurück, was
  man reinsteckt"; das Monster zunächst ungefüttert gespawnt (Liste
  und InitializeMonster fehlten zwischen Instantiate und Spawn);
  Verständnis-Einbruch vor dem ersten eigenen Netz-Spawn („ich bin
  draußen, mir fehlt eine Übersicht") — die drei richtigen Kernsätze
  standen schon im eigenen Diktat. **Hilfe:** das
  Durchsage-Diagramm in drei Ebenen (Absender/Host/alle Rechner) samt
  „fast nichts reist mit"; Zwei-Fälle-Tabellen mit echten Zahlen je
  Wache; die Layer/Tag/Komponenten-Tabelle (Türsteher gegen Ausweis);
  Vererbung-gegen-Interface am eigenen Panel-Fall; TODOs wieder in
  die Arbeitsdatei nach Isors berechtigter Rüge.
- 2026-11-03/04 · Pathmakers TD, P-B4: Aufräum-Runde, Spawn-Jagd,
  Rig-Naht (Development, Isor tippt) — **Selbst:** zur
  Ein-Panel-Regel zwei Lösungsformen selbst entworfen (Liste gegen
  Feld) und die Feld-Variante im Kern richtig begründet; die
  Nur-wenn-noch-this-Wache beim Schließen auf Anhieb sauber; in der
  NavMesh-Jagd alle Stationen selbst gefahren (Stacktrace, Transforms,
  Marker) und die Prefab-Wurzel bei −404/31 selbst gefunden; den
  Zwei-Zeitpunkte-Einwand („Inspector zeigt doch die richtige
  Position") zu Recht erhoben; den Doppelnamen ShowPanel zweimal
  angemahnt, bis der Grund sichtbar war — eigener Entscheid
  OpenForTile samt Türen-Regel, danach selbst die Konsequenz-Prüfung
  „warum bleibt Schließen public?" gestellt; an der Rig-Naht die
  Feld-gegen-Lokale-Frage selbst aufgeworfen, Wachen-Reihenfolge und
  GetRigView-Spiegel fehlerfrei; CloseOpenPanel samt Controller-If
  fast ohne Hilfe. **Fehlerbild:** beim Ein-Panel-Feld den Null-Fall
  trotz Vorab-Hinweis ausgelassen (NullRef beim ersten Öffnen), beim
  Fix die Registrierung mit in den Bedingungsblock gezogen (zweiter
  Anlauf nötig); static-Modell verschmolzen („static = einmal und
  überall") — Standard-private übersehen, public für überflüssig
  gehalten; Alias-Zeile `int rigId = gameId` als Krücke, weil
  Parameter- und Argumentname nicht getrennt waren; die ID-Beschaffung
  lange gesucht, obwohl OwnerClientId-Weg und Singleton-Zugriff beide
  schon im eigenen Code standen (Glaube: ohne NetworkBehaviour kein
  Zugang); in der Queue doppelt nachgeschlagen statt das eigene Feld
  zu nutzen. **Hilfe:** Zwei-Zeitpunkte-Tabelle (Geburt gegen
  Abgleich) und der Blick in den NGO-Quellcode (Instantiate ohne
  Position, Zeile 935/946) statt Spekulation; ID-Merktabelle
  (OwnerClientId · LocalClientId · ConnectedClientsIds); Tür-Diagramm
  (zwei Zugangsregeln → eine) samt Sichtbarkeits-Tabelle an eigenen
  Beispielen; Rig-ID-Reise-Diagramm (nachschlagen → weiterreichen →
  prüfen); Merksätze „die Datenstruktur erzwingt die Regel", „Feld
  speichert zwischen Aufrufen, Lokale pro Aufruf", „die letzte
  Absicht gewinnt".
- 2026-11-04 · Pathmakers TD + Harness: Ordnungssystem-Durchgang und
  Bühne Block 1 (Development, gemeinsam) — **Selbst:** das
  Gewerk-Modell für die Assets-Ebene selbst entworfen (deckt sich mit
  echter Studio-Praxis, ohne sie zu kennen) und das Szenen-System
  verbessert (Strich-Optik überall, Parent wo möglich, Etikett wo
  nicht); die Interface-Ablage-Frage dreimal geschärft bis zur
  eigenen Hybrid-Regel (zentral + System-Unterordner), inklusive des
  tragenden IDamageable-Arguments — eigenständige
  Architektur-Synthese; T_-Präfix und TL_-Layer-Namen hatte er
  intuitiv schon regelkonform vergeben; fünf Stationen Editor-Arbeit
  weitgehend fehlerfrei durchgezogen; beim Artifact die Abweichung
  von den Hausregeln selbst erkannt und benannt. **Fehlerbild:** beim
  Prefab-Umbenennen den Namen aufs falsche Prefab gelegt
  (P_NetworkManager war der LobbyPlayer — LRS-Verwechslung, vom
  Präfix-System gefangen); die Groß/Klein-Umbenennung NetWorking →
  Networking rutschte still durch (Windows unterscheidet nicht);
  MatchSetup-Skript aufs leere Szenen-Empty ziehen wollen
  (NetworkBehaviour braucht gespawnten Netz-Träger — vor dem Schaden
  gestoppt); im Interface `public` vor die Methode gesetzt („fühlte
  sich richtig an" — legal seit C# 8, nur redundant). **Hilfe:**
  Arbeitsliste als kopierbare Datei in Stationen; Zweischritt-Trick
  für Groß/Klein-Umbenennungen; GUID-Beweis per Skript-Suche
  (welches Prefab trägt welches Skript); Szenen-Wurzeln direkt aus
  den .unity-Dateien gelesen statt Erinnerung.
- 2026-11-04/05 · Pathmakers TD: Bühne Block 2, ActiveUiMode
  (Development, gemeinsam) — **Selbst:** über die zwei gestellten
  TODOs hinaus eigenständig Klassen-Hülle, Feld und beide
  Methoden-Signaturen vorgebaut; statische Klasse selbst richtig
  hergeleitet (kein GameObject, nicht in die Szene ziehbar); die
  Systemfrage „wofür überhaupt Release?" selbst gestellt — traf genau
  die Claim/Release-Arbeitsteilung; Claim-Wächter und Türsteher-If
  jeweils im zweiten Anlauf korrekt, beide aus der eigenen
  InfoPanelUI-Vorlage übersetzt. **Fehlerbild:** in Claim trat zuerst
  der Neue ab (`newMode.ExitMode()` statt Feld — Übersetzungsfehler
  aus der this-Welt der Vorlage); Release prüfte den Parameter gegen
  null statt Feld gegen Anrufer und rief ExitMode zurück — die
  dadurch entstehende Endlosschleife (Reentrancy, neues Konzept)
  nicht gesehen; IDE-Autovervollständigung schleppte
  Unity.VisualScripting-using ein; Begriffe: „If-Schleife" (ist eine
  Verzweigung), Interface-Vertrag als „kann eingehalten werden"
  (wer implementiert, muss liefern), „statisch läuft im Hintergrund
  mit" (liegt nur da, läuft nie von selbst). **Hilfe:**
  Ablauf-Widget mit Feldstand je Ereignis; Reihenfolge-Falle als
  verschachtelte Aufruf-Zeitleiste; Endlosschleifen-Trace bis zum
  Stack Overflow; Faustregel „Claim schließt, Release streicht nur
  aus der Liste"; zwei-Abgänge-Bild (verdrängt gegen geht selbst).
- 2026-11-07 · Pathmakers TD: Leben-Brett — Netz-Architektur geklärt,
  LivesBoard gebaut (Development, gemeinsam) — **Selbst:** die
  Zielarchitektur im Diktat eigenständig hergeleitet (Server hält den
  Spielzustand je Spieler, Clients halten Kopien, nur Änderungen
  wandern, Wünsche hoch / Zustand runter) — ohne zu wissen, dass
  NetworkList genau das fertig liefert; Host/Server-Begriffe selbst
  geschärft („Host ist zufällig auch Spieler"); Mathf.Max-Untergrenze
  mit eigener Begründung (negativ = Fehlanzeige) und -1 als
  Fehlerwert gewählt; GetLives-für-alle selbst erkannt
  („kann theoretisch jeder lesen"); Architektur-Review der UI-Systeme
  selbst angestoßen. **Fehlerbild:** der große Knoten — glaubte, das
  Kopien-Abgleich-System selbst bauen zu müssen, und suchte deshalb
  RPC-Meldewege für die Monster-Ankunft (Ankunft passiert nur auf dem
  Server: IsServer-Wächter im Monster-Update übersehen); GetLives
  zunächst mit IsServer-Sperre gebaut — Widerspruch zum eigenen
  Diktat; Bereichs-Wächter dreimal nachgebessert (> statt >=, keine
  Untergrenze, gegen Client-Zahl statt Listen-Länge geprüft);
  „NetworkList sendet die Liste" statt „hält Kopien gespiegelt";
  Sorge, mittendrin statt von oben zu bauen (Vertical Slice als
  Antwort). **Hilfe:** Drei-Rechner-Bild (Wahrheit gegen Puppen);
  Briefe-gegen-Bretter-Tafel; Schubladen-Bild für den Spielzustand
  (statt großer PlayerData-Kiste, mit benannter Naht); Bauplan gegen
  Inhalt (NetworkList-Typ gegen Listen-Exemplar) am eigenen
  MonsterDefinition-Beispiel; Merksatz „Schreiben ist Server-Sache,
  Lesen ist für alle". **Nachtrag Stationen 2–4:** Übergabe-Kette
  Spawner → Monster → Brett selbst fehlerfrei gebaut (Felder,
  Parameter, Aufruf), Buchung-vor-Despawn-Reihenfolge selbst richtig
  gesetzt, die Szenen-verdrahtet-gegen-übergeben-Regel sofort
  angewandt; Sichtprüfung solo und im Doppeltest bestanden.
  Wiederkehrendes Muster des Tages: dreimal ungespeicherte Dateien
  („Speichern-Teufel") — Gegenmittel Auto-Save prüfen, noch offen.
- 2026-11-05/07 · Pathmakers TD: Bühne Block 3 — Panels und Werkzeug
  auf IUiMode, Alt-Spezialfälle gelöscht (Development, gemeinsam) —
  **Selbst:** sich beim Panel-Umbau selbst Vererbung hergeleitet
  (jedes Kind-Panel ist ein InfoPanelUI, trägt sein eigenes
  _panelRoot — statisch gegen Instanzfeld selbst auseinandergehalten);
  beim Werkzeug die richtigen Stellen für Claim/Release selbst
  gefunden und die Else-Frage (eigener Release-Zweig gegen
  ClearTool-Wiederverwendung) selbst als Architekturfrage erkannt —
  das „wäre doppelt"-Gefühl war korrekt; ExitMode = ClearTool als
  Einzeiler selbst gewählt; Sichtprüfung sechs Punkte, alle grün.
  **Fehlerbild:** Alt-System zuerst neben der Bühne weiterbetrieben
  statt es zu löschen (zwei Buchführungen — Wurzel aller Folgefehler
  der Runde, inkl. Release(null) nach dem Nullen des Felds);
  ShowPanel schaltete das Panel beim Zeigen aus (Kopier-Ausrutscher
  SetActive(false)); dreimal das statische Feld statt this an die
  Bühne gereicht; beim Werkzeug das Panel statt sich selbst
  angemeldet (Claim(_tileInfoPanelUI) — Rollenfehler: wer Modus wird,
  meldet sich selbst); Sorge vor Mehrfach-ClearTool in Update
  (aufgelöst: nur Tastendruck-Frames, und idempotent dank Türsteher).
  **Hilfe:** Rollen-Tabelle der Zielwelt (eine Zumach-Routine,
  OnCloseClicked nur Türschild, CloseOpenPanel stirbt); Merksätze
  „wenn eine Instanz-Methode über sich selbst spricht, heißt das
  Wort this" und „auf die Bühne stellt man sich selbst, nie jemand
  anderen"; Doppel-ClearTool-Trace mit Türsteher-Spalte;
  Systemfakt X-Knopf-Verdrahtung vor dem Entwurf.
- 2026-11-07 · Pathmakers TD: CellContent-Umbau, CanReachExit,
  Routing-Design (Development, gemeinsam) — **Selbst:** zwei große
  Architektur-Instinkt-Treffer: den IsOccupied-Vertrag gegen Claudes
  falsche Behauptung verteidigt (belegt heißt nicht Kachel — der Code
  gab ihm recht) und die Jetzt-richtig-Forderung gestellt, als Claude
  eine HasTile-Fassade überm bool empfahl (Tempo-vor-Zuständigkeit —
  Claudes Fehler, eingeräumt); Enums-Ordnerregel selbst
  vorgeschlagen; CanReachExit-Rumpf weitgehend selbst getippt, mit
  eigener gültiger Variante (Ausgangs-Prüfung beim Dequeue statt beim
  Beitritt); die Verteilungs-Sorge an der Gabelung selbst als Frage
  gestellt (traf exakt die Parity-Falle der verworfenen Varianten);
  Arbeitsweise eingefordert: Design-Runde vor neuer Klasse (Störung
  „Gerüst vor Design" — sein Stopp war berechtigt). **Fehlerbild:**
  CellContent als „neue Klasse" statt als Enum-Typ gelesen (unter
  Erschöpfung — Bauplan-gegen-Typ-Verwechslung); „HashSet addet eh
  nicht doppelt" → beide `!` aus der Beitritts-Bedingung gestrichen
  (den fehlenden Duplikatschutz der Queue übersehen — Endlos-Pingpong);
  reached beim Start mit dem Ausgang statt der Startzelle befüllt
  (siebte das Ziel für immer aus); das Kacheltyp-Modell mit festen
  Öffnungen (12 Varianten) aus Plättchen-Spielen übertragen — beruhte
  auf fester Laufrichtung, die das Wander-Modell nicht hat;
  `return false` als Fehlerfall mit Debug-Log gelesen statt als
  normale Antwort. **Hilfe:** Trace-Widget falsche gegen richtige
  Startzelle (Schritt-Tabelle); Drei-Mini-Gitter „der Typ liegt in
  den Nachbarn"; Parity-Zahlenbeispiel mit zwei Gabelungen;
  Design-Runde WanderRouter mit Varianten samt Folgen (A gegen B,
  drei Zähler-Modelle); Merksätze „dieselbe Zelle in reached und
  open", „Nein ist eine normale Antwort".
- 2026-11-07 · Pathmakers TD: WanderRouter — NextCandidateIndex
  (Development, Zeile für Zeile) — **Selbst:** die Modulo-Rechnung am
  eigenen Beispiel korrekt durchgerechnet (0 % 2 = 0 samt Begründung
  „kein Rest") — der behauptete Mathe-Mangel war keiner; den
  Unbekannt-Zweig mit Add statt return selbst umgesetzt; das
  Magic-Number-Prinzip selbst eingefordert (Zahlen mit Bedeutung
  benennen — trifft die Directions-Tabelle der kommenden
  Strecken-Schleife); nach Frust-Tief selbst benannt, was er braucht
  (Erfolgserlebnisse, kleinere Schritte). **Fehlerbild:** den
  Rückgabe-Index wiederholt als Richtung gelesen („0 = geradeaus") —
  zweites Auftreten des Kacheltyp-Musters vom Vortag, diesmal am
  Listenplatz; die Nachbar-Abfrage in der Zähler-Methode gesucht
  statt in der Strecken-Schleife (Zuständigkeits-Schnitt zwischen
  zwei Methoden derselben Klasse noch nicht gefestigt). **Hilfe:**
  Arbeitsform auf Zeile-für-Zeile mit Sofort-Bestätigung umgestellt
  (Regler „Wer schreibt" feiner gedreht, kein Moduswechsel);
  Zwei-Panels-Diagramm „gleiche Zelle, mal Gabelung, mal Durchgang";
  Vier-Monster-Tabelle Zähler → Platz → Tür; Merksatz „pos = wo stehe
  ich, candidateCount = offene Türen, Rückgabe = Türnummer".
- 2026-11-08 · Pathmakers TD: BuildRoute, Lauf-Regel-Wechsel,
  Distanzfeld, Höhen-Feature (Development, Zeile für Zeile, später
  delegiert) — **Selbst:** den Methoden-Entwurf über die drei
  Leitfragen korrekt beantwortet (GetEntryCell/GetExitCell/
  Waypoint-Liste) und hinterher erkannt, dass das Entwerfen war;
  BuildRoute-Stationen weitgehend fehlerfrei getippt, dabei Station 1
  dem Diktat voraus; beim Spielen den **Design-Fehler der Lauf-Regel
  gefunden, die Soll-Regel formuliert und mit Skizzen belegt**
  (kürzeste Wege, Split nur bei Gleichstand — traf das
  Flow-Field-Standardmuster); die Cache-Frage („nur zu Rundenbeginn
  rechnen") selbst aufgeworfen; die Greedy-Falle selbst erfragt
  („nur bis zur nächsten Kreuzung?"); Refactoring-Bedarf an der
  langen Methode selbst erkannt; Höhen-Besitz selbst designt
  (Offset ins Monster-SO) und zur Zwei-Werte-Trennung mitgeschärft;
  BuildDistanceField-Selbsttest bestanden (4 aus 3-und-5, Begründung
  zunächst wacklig); Prefab-Wurzeln aus eigenem Antrieb geeicht.
  **Fehlerbild:** Schritt-Zeilen in den if-Block gerutscht
  (Endlosschleife — nach Trace selbst verschoben); Queue als
  „Stapel" gelesen (FIFO/LIFO-Verwechslung); Punkt-Syntax
  `array[i].Methode()` als foreach-Kurzform gedeutet; Dictionary
  erst ge-new-t, dann sofort durch Methodenergebnis ersetzt
  (Doppel-Init); im Cache-Wächter die halbe Bedingung vergessen
  (nur null-Check, ChangeCount-Vergleich fehlte — Trace zeigte das
  ewig alte Feld); Selbstbild-Tief „nur bauen nach Anleitung"
  trotz eigener Design-Leistung derselben Stunde. **Hilfe:**
  Klassen-Landkarte mit Fertig-Haken gegen das Verloren-Gefühl
  (plus Merkregel: Profis halten das nicht im Kopf, sie schauen auf
  die Karte); Distanzfeld-Diagramm mit Zahlen am Ring;
  Senior-Einordnung (YAGNI, ADRs) auf seine Nachfrage; echte
  Code-Namen statt Hausbegriffen (sein Einspruch, als Regel
  übernommen); Delegation der mechanischen Stücke an Claude auf
  seinen Zuruf (Refactor, Höhen-Feature) — Verständnis je vorab
  von ihm formuliert.
- 2026-11-08 · Pathmakers TD: Design-Runde „Takt + Senden" (Design,
  P-B5) — **Selbst:** die Schnappschuss-Regel für den Sende-Pool
  eigenständig formuliert (deckungsgleich mit Claudes Loch-Warnung,
  bevor die verstanden war); den Konflikt „freilaufende Uhr gegen
  Kachel-Sperre" beim lauten Denken selbst gefunden und bis zur
  Bauphasen-Lösung getrieben (traf das schon beschlossene Modell);
  den Verdrahtungs-Schmerz der Game-Id-Auskünfte als
  Architekturfrage erkannt und einen zentralen Zugriffspunkt
  vorgeschlagen (zur Singleton-Variante geschärft statt statischer
  Datenklasse); die Platz-Zustands-Differenzierung (nie da gegen
  ausgeschieden) mit Anzeige-Begründung selbst gefordert; das
  Ressourcen-Modell als klärungsbedürftig erkannt und eine eigene
  Design-Runde angesetzt statt durchzuwinken. **Fehlerbild:**
  Währungen vermengt (Startkapital „100 Gold" fürs Senden gedacht,
  das nach Beschluss-Lage Diamanten kostet — mündete in die
  Ressourcen-Runde); der Income-Alt-Beschluss samt damaliger
  Begründung war nicht präsent (Ablösung dann bewusst entschieden,
  kein Versehen). **Hilfe:** Beschluss-Lage aus den DECISIONS
  vorgelegt (verworfene Varianten samt Gründen); Rundentakt-Diagramm;
  Trade-off-Gegenüberstellung statische Datenklasse gegen
  Singleton-Zeiger; Ring-Besetzungsfälle als Schaubild.

- **2026-11-08 · Pathmakers TD: Brett-Erweiterung getippt (Development,
  P-B5, Station 1).** **Selbst:** Los-Schleife eigenständig in
  `AssignClients` ausgelagert (samt richtigem Bauchgefühl, die zu
  kleine foreach *nicht* auszulagern und den Quick-Action-Vorschlag
  mit Bool-Rückgabe abzulehnen); `GetSeatState` selbst hergeleitet —
  Wache, Rück-Cast und das `gameId − 1` nach kurzem Wackeln allein
  aufgelöst; den Ring-Lauf nach konkretisiertem Gerüst (Formel von
  Claude) fehlerfrei zusammengesetzt; `OnNetworkDespawn` nach einmal
  Abgucken korrekt. **Fehlerbild:** `return` statt if/else in der
  Füll-Schleife — nicht gewusst, dass `return` die ganze Methode
  verlässt, nicht nur die Schleife (Merksatz return/break/continue
  bekommen); `Instance = this` beim Abarbeiten übersprungen, als der
  TODO gelöscht war (Zeiger wäre für immer null geblieben — im Review
  gefangen); Singleton als Konzept unscharf (»macht static das nicht
  automatisch?« — Unterschied ein Zeiger gegen ein Objekt erklärt
  bekommen). **Hilfe:** Property-Syntax `{ get; private set; }` war
  unbekannt (Feld kompiliert auch, Zaun erklärt bekommen);
  Werkzeugwahl for gegen foreach (Index-Vergleich braucht den
  Zähler); auf eigenen Wunsch visuelle Hilfe: interaktiver
  Ring-Simulator fürs Nachrechnen der Schleife. **Feedback von ihm:**
  TODOs waren ihm zu dünn — seither nennt jeder TODO das Werkzeug,
  nicht nur das Ziel.

- **2026-11-08 · Pathmakers TD: GameClock getippt (Development, P-B5,
  Station 2).** **Selbst:** Im Entwurf die NetworkVariable-Rechte
  richtig gefordert („alle lesen, nur Server schreibt" — exakt der
  Default); das eigene Störgefühl „warum zählt die Uhr Monster?" als
  Besitzfrage artikuliert; Update, StartBuildPhase und die leere
  Welle nach Vorlage fehlerfrei; bei den Gettern die eigene Methode
  GetPhase() wiederverwendet statt Cast zu doppeln; Doppel-Check-
  Muster (Phase + Bedingung) aus Update selbständig nach
  ReportMonsterGone übertragen. **Fehlerbild:** Mathf.Max als Befehl
  statt Frage benutzt (Rückgabewert weggeworfen, erwartete Mutation);
  Enum-Zahlenwert mit dem Monster-Zähler verglichen
  (`== (int)RoundPhase.CombatPhase` — die 1 hinter dem Namen nicht
  präsent); im Entwurf deltaTime-Aufaddieren statt des beschlossenen
  Endzeitpunkt-Modells; Income-Tick um 1 s statt ums Intervall
  geschoben; Phasen-Check als Zuweisung getippt (`_phase = (int)…`
  — .Value-Hülle und Frage/Befehl vermengt). **Hilfe:** Update-Zeilen
  und Getter-Formeln konkret vorgegeben (nach „brauche Hilfe");
  Metronom-gegen-Geld-Trennung für die Income-Frage;
  Schnappschuss-Größe-sofort-melden gegen den Ausschüttungs-Takt
  erklärt (Zähler darf zwischen gestaffelten Spawns nicht 0 berühren).

- **2026-11-08 · Pathmakers TD: Spawner-Umbau (Development, P-B5,
  Station 3).** **Selbst:** Im Entwurf aus dem Stand die Coroutine
  mit yield-Wait als Staffel-Werkzeug genannt (unsicher, aber
  richtig); RPC eigenständig zum Einzahlen eingedampft; die heikle
  ReleaseWave-Schrittfolge (Schnappschuss → leeren → melden →
  Kolonne) korrekt zusammengebaut; GameClock- und Monster-Verdrahtung
  (Feld, fünfter Parameter, Meldung vor Despawn) komplett fehlerfrei
  allein. **Fehlerbild:** Array.Length mit List.Count verwechselt
  (Pool-Leer-Check fragte die Fächerzahl); Enum-Zahl erneut
  zweckentfremdet (`(int)SeatState.Empty` als Wachwert-0 — diesmal
  zufällig funktionierend, Typ-Lüge erklärt); zweistufiges Anlegen
  eines Arrays von Listen nicht gekonnt (erst Fächer, dann Listen —
  daran festgefahren); foreach-Elementtyp nicht erkannt und Argumente
  nicht durchgereicht; übersehener Gerüst-TODO zum zweiten Mal heute
  (OnNetworkSpawn, zuvor Instance = this). **Hilfe:** Beim
  Listen-Array festgefahren und „gemeinsam" erbeten — gemeint war nur
  diese eine Stelle; Claude tippte stattdessen alle fünf Korrekturen
  (deklarierte Ausnahme, aber Übergriff: Punkte 2–5 hätte Isor selbst
  gemacht, Missverständnis auf Claudes Seite). Das
  Zwei-Stufen-Problem (erst Fächer, dann Listen) hat Isor
  hinterher **selbst korrekt diagnostiziert** — der
  Festfahr-Punkt war Syntax, nicht Verständnis. **Nachtrag Test:**
  systematisch geprüft (gegenseitig senden, Schnappschuss-Abgrenzung,
  Solo, Inspector-Tuning — alles grün) und den Design-Befund „zähe
  Kampfphase am Karte-leer-Tor" selbst erkannt und richtig als
  Playtest-Frage eingeordnet statt sofort umzubauen (ROADMAP → P2,
  Prüf-Merkposten).

- **2026-11-08 · Pathmakers TD: GameClockUI getippt (Development,
  P-B5, Station 4).** **Selbst:** Im Entwurf den kompletten Bogen
  allein geschlagen — erst die komplizierte Idee (Startschuss plus
  lokales deltaTime-Zählen), dann selbständig in die GameClock
  geschaut, die public Getter erkannt und auf die einfache Lösung
  gekippt („simples Skript, Getter in die TextMeshes"); UI-Bau und
  Verdrahtung komplett allein; getestet auf Host und Client. Dazu
  selbst eine Konventionslücke gemeldet (keine Benennungsregel für
  Canvas-Objekte — als Posten in die UI-Runde). **Fehlerbild:**
  Phasen-Logik invertiert getippt (Countdown in der Kampfphase
  abgerufen, wo der Getter vertragsgemäß 0 liefert) — nach Erklärung
  des Getter-Vertrags selbst gedreht und getestet. **Hilfe:**
  MonoBehaviour gegen NetworkBehaviour begründet (Netz-Identität nur
  für Teilnehmer am Netzverkehr); CeilToInt-gegen-Runden als
  Countdown-Detail.

- **2026-11-08 · Reflexionsrunde nach P-B5 (Development-Abschnitt).**
  **Selbst:** Eigene Stärken/Schwächen klar benannt (Design und
  Harness-Arbeit stark, Coden schwächer); zwei konkrete
  Wissenslücken selbst identifiziert und Lernbedarf angemeldet:
  **Defines** („trotz tausend Erklärungen nichts damit anfangen")
  und **Delegates** (Container-Grundidee vorhanden, Anwendung
  unklar — Unterrichtsstoff am 09.11., Lernrunde vor dem Unterricht
  vereinbart, Aufhänger: die Income-Naht der GameClock). Dazu die
  Ressourcen-Runde konkretisiert (Gold kauft, Diamant verbessert —
  GDD-Entwurf). **Einordnung:** Discord-Vergleich mit
  Höhersemestrigen löste Neid-Gefühl aus („die können es ohne KI");
  aufgelöst über Reps-Differenz und den Befund, dass er Defines
  längst täglich benutzt (#if UNITY_EDITOR im eigenen Code).
  **Energie:** bewusste Crunch-Nacht (~16 h wach), als Ausnahme
  deklariert; Nachmittag zur Rhythmus-Reparatur freigeräumt.
  **Energie-Notiz:** Selbstzweifel diktiert („müsste es flüssiger
  können, habe die Zeit nicht") — eingeordnet: Werkzeug-Treffer
  Coroutine, drei Stationen an einem Abend, Solo-Strecken bleiben
  das Messinstrument.

- **2026-11-10 · Pathmakers TD: Design-Runde P-B5v Ressourcen
  (Brainstorm/Design).** **Selbst:** Zwei-Währungs-Modell („Gold
  kämpft, Diamanten bauen aus"), die Pool-je-Typ-Bremse und das
  Minen-Panel kamen als eigener Entwurf aus der Reflexionsrunde und
  hielten der Prüfung stand — in sich stimmig, alle vier offenen
  Punkte in einer Sitzung entschieden; den Nachschub-Deckel intuitiv
  richtig gesetzt, bevor die Rechnung seine Bremswirkung zeigte.
  **Hilfe:** Claude lieferte nur Rechnung und Konsequenzen
  (Tick-Simulation mit Knick-Kurve, Performance-Obergrenze,
  Tropf-Kalibrierung auf „Mine mit einem Arbeiter"). Eigenständige
  Design-Leistung.

- **2026-11-12/14 · Pathmakers TD: P-B6 Ressourcen gebaut, P-B6a/b
  dazu (Development).** **Selbst:** Das komplette `ResourceBoard`
  selbst getippt — Struct mit beiden Interface-Verträgen,
  NetworkList, erstes eigenes Event samt Abo-Kette, sechs
  Kassen-Methoden, erste selbst geschriebene RPC, Tropf-Uhr. Die
  Transferaufgabe (vier Methoden aus zwei Mustern ableiten) bis auf
  zwei Flüchtigkeiten allein gelöst (falsches Muster bei
  PayIncomeTick, über die Compiler-Meldung selbst gefunden;
  viermal fehlendes `public`; C#-Default „ohne Modifizierer =
  privat" sitzt jetzt). Beide Ressourcen-Hooks in GameClock und
  MonsterSpawner **eigenständig vorab** verdrahtet, ebenso SO-Werte
  und GameNetwork-Szene — nur der Array-Zugriff
  (`_monsterDefinitions.GoldCost` statt `[index]`) und die
  if-ohne-Klammern-Falle brauchten Korrektur. Interface-Konzept
  erarbeitet: die eigene Nachfrage „sind das Interfaces, die ich
  geschrieben habe, oder gibt es sie schon?" traf genau die
  Zwei-Rollen-Unterscheidung; die Prüffrage („warum kann die Liste
  meine Felder nicht selbst lesen?") richtig beantwortet. Werttyp-
  Dreischritt (Kopie holen, ändern, zurückschreiben) verstanden und
  in Update selbst angewendet. Im Test zweimal design-treffsicher:
  an den Rollback-Beschluss vom 2026-10-30 erinnert (wurde P-B6b)
  und die Vollrot-Färbung als UX-Problem erkannt.
  **Hilfe:** Stationen-Gerüste und die Delegates-Rundenstoffe
  (Interface → Event → UnityEvent) von Claude; Equals- und
  NetworkSerialize-Körper nach gezeigter Vorlage getippt; die
  Feuer-Zeile des Events brauchte zwei Anläufe (Platzhalter-throw
  zweimal stehen geblieben).
  **Claude-getippt (deklariert; Erschöpfung nach dem Board, Isor
  wollte weitermachen):** `ResourceHudUI`, P-B6a komplett
  (Halte-Bauen, Abriss-Werkzeug, Kachel-Kasse samt Vorprüfung),
  P-B6b komplett (Färbung, Rollback, WanderRouter-Fix) sowie die
  Editor-Verdrahtung per Bildschirmzugriff. **Vereinbart
  2026-11-14:** Die Skripte tragen keinen Vermerk; Isor geht den
  Claude-getippten Code in einer frischen Session Stück für Stück
  durch, danach gilt er als seiner. Die vollständige Trennung steht
  nur hier.

- **2026-11-15 · Pathmakers TD: Design-Runde P-B7 Wächter
  (Brainstorm/Design).** **Selbst:** Das hybride Wächter-Modell
  (Grundfigur als kämpfender Allrounder, Spezialisierung am
  stehenden Turm) als eigener Entwurf eingebracht — schlug beide
  vorgelegten Formen (Direktwahl, toter Sockel); die
  Adventure-Namensgrenze selbst gezogen (Bombardier/Scharfschütze
  zu neumodisch). Beim Rollback die einfachste Lösung selbst
  gefunden: „Türme nur bei gültigem Weg bauen" macht Erstattung
  wie Zell-Sperre überflüssig — stach Claudes Optionen A und B,
  inklusive der richtigen Gegenfrage „vergesse ich einen Case?".
  **Hilfe:** Claude lieferte das Funktions-Mapping auf die vier
  GDD-Rollen (Budget-Rechnung 13 statt 36 Zustände), die
  Preis-Richtwerte samt Eröffnungs-Rechnung und die
  Konfliktfall-Analyse Rollback gegen Turm.

- **2026-11-15 · Pathmakers TD: Code-Durchgang P-B6, Station
  ResourceHudUI (Development).** **Selbst:** Das Claude-getippte
  Skript eigenständig und fast vollständig richtig vorgetragen —
  Delegate-Vokabular korrekt angewandt („unsere Methode wird in den
  Delegate reingemacht"); `AddListener` unbekannt, aber selbst als
  Event-Abo hergeleitet (traf genau: onClick ist das
  UnityEvent-Gegenstück zum C#-Event); die Guard-Wirkung in
  HandleRowChanged exakt eingeordnet (unnötige Arbeit, keine
  falschen Zahlen — weil RefreshDisplay stets die eigene Zeile
  liest). **Nachgeschärft:** Abo plus Erstbefüllung (ein Event
  meldet nur die Zukunft, den Ist-Stand holt man einmal selbst);
  Datenrichtung Board→Anzeige (jedes HUD hört alle Zeilen und
  filtert die eigene — nicht „nur der Richtige führt aus");
  `ToString` ist Umwandlung, kein Cast; bei der
  Warum-nicht-lokal-buchen-Frage die Host-Buchhalter-Hälfte
  ergänzt (View-Hälfte kam von ihm).

- **2026-11-15 · Pathmakers TD: Code-Durchgang P-B6, Station P-B6a
  (Development).** **Selbst:** Den Knoten „eine Instanz je PC, Event
  feuert überall lokal" nach der Vier-PC-Tabelle selbst aufgelöst
  und sauber zurückerklärt; Queue-als-Dubletten-Filter samt
  Besitzer-Begründung benannt; die Kassen-Kette (Client-Vorprüfung →
  Host-Gauntlet → Announce) im Szenario weitgehend richtig
  durchlaufen. **Lücken (Ermüdung sichtbar, zweite Tageshälfte der
  Session):** Einzelklick-Frage zuerst als „hört nur auf Loslassen"
  gedeutet (IsPressed-bestellt/Release-räumt-auf nachgeschärft);
  Treffpunkt-gegen-Transform und die Regel „Erschaffen kostet
  Hinlauf, Verwalten ist Fernbedienung" nicht erinnert — beide
  aufgelöst bekommen. Szenario-Pointe (unbezahlbare Briefe entstehen
  gar nicht erst) kam von Claude.

- **2026-11-15 · Pathmakers TD: Code-Durchgang P-B6, Station P-B6b
  (Development).** **Selbst:** `SendTo.Everyone` nach kurzem
  Wackler („der Host rechnet") selbst zurückerobert — „jeder
  bekommt die Methode, bei ihm ausgeführt" traf den Kern; die zwei
  Schleifen-Ausgänge von BuildRoute (Ausgang erreicht oder break am
  Loch) sauber benannt, womit die Geraden-Regel-Prüfung
  `currentCell != exitPos` als vollständig erkannt war; beim
  Rollback die Grobrichtung („eins baut ab, eins baut auf") selbst
  gesehen. **Lücken (Session-Ende, Erschöpfung deutlich):**
  Distanzfeld-Frage (warum liefert die Eingangs-Seite des Lochs
  null Kandidaten) mit „keine Ahnung" abgegeben — Auflösung: die
  Flutung vom Ausgang erreicht die Eingangs-Seite nie, die Zellen
  stehen gar nicht im Dictionary; die Mengen-Logik der zwei
  RestorePath-Schleifen nicht zu Ende gehalten — per
  A-B-C-X-Tabelle aufgelöst. Kassen-Invariante (Abriss zuerst,
  Bücher gehen exakt auf, darum darf TryPayTiles ignoriert werden)
  und der Turm-Beweis in Code-Form (Schleife 2 trifft nie eine
  Turm-Zelle) kamen von Claude — Letzterer ist aber sein eigener
  Design-Beweis vom Mittag. Damit sind alle drei Stationen durch;
  der Code vom 14.11. gilt nach Vereinbarung 2026-11-14 als seiner.

- **2026-11-15 · Standort-Gespräch: Überblick und Hilfe-Level
  (Brainstorm).** Isor meldete Überblicks-Verlust und den Impuls,
  sofort zu refactoren — konnte die Ursache aber selbst nicht
  zuordnen (Routine? Level zu hoch? Architektur?). Befund aus den
  Durchgangs-Daten: Die Knoten der letzten Sessions waren durchweg
  „Wo läuft dieser Code?"-Fragen (Multiplayer-Denkmodell), keine
  Struktur-Fragen; dazu trägt sich nicht selbst getippter Code
  schwerer, und es gibt echte, benennbare Namensschulden
  (rigId/gameId). Nicht auf der Täterliste: das Gesamtlevel —
  Gegenbeweis ist die gewonnene Design-Runde vom selben Tag.
  Entscheidung von Isor: fertig bauen, bewusst mehr Hilfe annehmen,
  Verständnis in der Refactor-Runde Klasse für Klasse zurückerobern
  (DECISIONS Pathmakers → „2026-11-15 — Fertig bauen vor
  Refactoring"). Die Annahme von Hilfe als realistische
  Projektsteuerung selbst eingeordnet und akzeptiert, trotz
  erklärtem Unbehagen — für den Selbstmaßstab zählt die
  Refactor-Runde dann als Solo-Strecke.

- **2026-11-15 · Pathmakers TD: Blitzcheck vor P-B7 (Development).**
  **Selbst:** Beide müden Stellen aus Station 3 am Beispiel-Gitter
  gelöst — Distanzfeld (Exit 0, Elternzahl plus 1, nur direkte
  Nachbarn; nicht erreichte Kacheln tauchen im Dictionary gar nicht
  auf — die „keine Ahnung"-Lücke vom Vortag damit geschlossen),
  RestorePath-Announces beiden Mengen richtig zugeordnet, die
  Cache-Bedingung von GetDistanceField vollständig benannt (Feld
  vorhanden und Änderungszahl gleich → Cache, sonst Neubau).
  **Lücke:** Das Vorrats-Netto von RestorePath (Erstattung gegen
  Bezahlung, netto = abgerissen minus zurückgelegt) weggelassen —
  von Claude ergänzt, ebenso der −1-Start von _fieldChangeCount.

- **2026-11-15 · Pathmakers TD: P-B7 Stationen 1–2 — TowerDefinition
  und TowerNet (Development, Hilfe-Level erhöht).** **Selbst:** In
  beiden Request-Läufen die Tore 1–3 nach dem PathGridNet-Vorbild
  eigenständig getippt (Territorium, Grid-Null, Zell-Frage), beim
  Abriss den umgedrehten Wächter `!HasTower` selbst gesetzt;
  `HasTower` in PathGrid komplett selbst als Schwester von HasTile.
  **Hilfe:** Place-Tore 4+5 von Claude nach Hänger — Besitz-Irrtum:
  die Weg-Frage mit `grid.` bei der Tabelle gesucht statt beim
  Weg-Kopf (PathConnectivity im eigenen Feld). **Fehlerbild
  (neu):** Struct-Kopie — Erstattung über `GetRow(...).Gold +=`
  geschrieben: kompiliert, ändert aber nur die Wertkopie (value
  type), stiller No-Op, dazu Besitz-Verstoß am Board; von Claude
  aufgelöst, den `AddGold`-Fix selbst eingebaut. Steckbrief
  (Station 1) und Announce-Bodies laut Abmachung von Claude.

- **2026-11-15–17 · Pathmakers TD: P-B7 Stationen 3–5 — Werkzeug,
  Schütze, Panel (Development, Hilfe-Level erhöht).** **Selbst:**
  Turm-Vorprüfung im BuildModeController als Tipp-Aufgabe gelöst —
  beide Abweichungen vom Kachel-Vorbild eigenständig getroffen
  (Multiplikation der unterwegs reservierten Preise, Schwelle
  `>= GoldCost` statt `> 0`); `TakeDamage`/`Die` komplett selbst
  getippt, mit `Mathf.Clamp` als Eigenleistung übers Gerüst hinaus
  und richtigem `IsServer`-Wächter; die Fehlersuche-Kette selbst
  getrieben: NRE-Zeile gelesen, aus drei Kandidaten den fehlenden
  Steckbrief am Controller gefunden, „Komponente auf dem Kind statt
  Root" am Prefab-Bild selbst diagnostiziert, die Bounty-0-Ursache
  selbst gefunden. **Hilfe:** Station-4-Entwurf kippte zweimal ins
  Zu-Große (Basisklasse erneut, Damage-Arten-System, IDamageable) —
  jeweils über die Besitz-/Zaun-Argumentation sortiert, Strategy
  bleibt auf der Wächter-Runde; der „lokal oder vernetzt?"-Knoten
  mit dem Zwei-Maschinen-Bild gelöst (Show lokal, Buchhaltung Host);
  die Schützen-Lücken A–C auf Isors Zuruf („nicht so fit") von
  Claude getippt, mit Erklärgang statt Tipp-Arbeit. **Fehlerbild
  (neu):** Frisch angelegte SO-Felder stehen auf 0 — dreimal
  dieselbe Falle in einer Session (Range leer → Sucher findet nie,
  Bounty leer → Kill zahlt nichts); Merksatz: nach jedem
  Steckbrief-Anlegen einmal alle Felder füllen, bevor getestet wird.

- **2026-11-18 · Pathmakers TD: Große Design-Runde
  (Brainstorm/Design).** **Selbst:** das Zielbild über 13 Topics
  eigenständig strukturiert und durchentschieden — Topic-Liste
  selbst aufgestellt, je Topic komplette Entwürfe geliefert (HUD-
  Layout, Panel-Formen, Pendel-Wirtschaft, Statistik-Endscreen),
  den Scope-Entscheid 16 Monster gegen Claudes Empfehlung bewusst
  getroffen und den Drei-Wellen-Plan (Refactor → System-Ausbau →
  Gesamtpolish) selbst entworfen. **Hilfe:** Claude als
  Lückenfinder (vierte Turm-Richtung lag im eigenen P-B7-Beschluss,
  Solo-Frage, Senden/Takt als fehlende Topics, Terminfolgen der
  Abgabewoche) und als Architektur-Übersetzer (Naht-Skizze
  Sucher/Austeiler → Basisklasse plus Strategy, Verhalten auch für
  Boss-Skills). **Fehlerbild:** keines — Design-Session ohne Code.

- **2026-11-19 · Pathmakers TD: Refactor-Runde Block 1, PathGrid
  (Development).** **Selbst:** die Klasse im Alleingang durchgelesen
  und fast vollständig korrekt gedeutet (Datenbesitz, Locked-Zellen,
  das Translate-Trio); eigene Befunde auf Zielhöhe — Gizmo-Dichte,
  einzeilige Property, Namens-Befund „nicht mehr nur Path" samt
  eigenem Vorschlag; zwei Architektur-Fragen selbst aufgeworfen
  (Sperre als Enum-Wert, Kachel als Klasse). **Hilfe:** `ChangeCount`
  als Zellzähler gedeutet — tatsächlich Änderungszähler/Dirty-Flag
  für den Distanzfeld-Cache (erklärt); die Enum-Sperre über das
  Zwei-Fragen-Argument (Inhalt vs. Abriss-Schutz) aussortiert;
  Board-Namenskollision und die Kachel-Daten-Naht kamen von Claude.
  **Fehlerbild:** keines — reine Lese- und Entscheidungsrunde, Code
  schrieb Claude (Fleißarbeit laut Rundenregel).

- **2026-11-19 · Pathmakers TD: GameLog-Grundstein (Development,
  Querschnitt der Refactor-Runde).** **Selbst:** Bedarf und Zuschnitt
  eigenständig definiert (Fehler im Hintergrund auf dem Client loggen,
  Datei je Start neu, zum Schicken in den Playtests; „Grundstein
  jetzt, System später") — die Anforderung war vollständig, bevor
  Claude Fakten beisteuerte. **Hilfe:** Systemfakten von Claude
  (Unitys Player.log samt Grenzen, Guidelines-Konflikt Debug-Logs im
  Build, `Application.logMessageReceived` als zentraler Fänger);
  Umsetzung komplett Claude auf Isors Zuruf — Werkzeug-Politik, dazu
  heute bewusst keine Tipp-Übung („nicht die Kraft"); Abnahme per
  gemeinsamem Code-Durchgang vereinbart. **Fehlerbild:** keines.

- **2026-11-19 · Pathmakers TD: Refactor-Runde Block 1, PathTileView
  (Development).** **Selbst:** Felder und Ablauf komplett selbst
  erschlossen, die Early-Out-Logik von SetInvalidTint im lauten
  Denken erst angezweifelt, dann eigenständig korrekt aufgelöst;
  Dichte-Befund an PlaceTile auf Zielhöhe; die Namensfrage („noch
  eine View?") selbst gestellt. **Hilfe:** `_invalidStrength` als
  Alpha gedeutet — ist der Lerp-Mischfaktor (erklärt); die
  View-Frage über das MVP-Denkmodell und das
  Ein-Schreibweg-Argument beantwortet (Netz-Drift als Begründung).
  **Fehlerbild:** keines.

- **2026-11-21 · Pathmakers TD: Refactor-Runde Block 1,
  PathConnectivity-Lesedurchgang (Development).** **Selbst:** die
  ganze Klasse im Alleingang durchgearbeitet — Cache-Logik von
  GetDistanceField korrekt erklärt, das leere _noBlockedCells beim
  zweiten Hinsehen selbst entdeckt, den verwirrenden Doppel-Check am
  Ende von CanReachExit im lauten Denken eigenständig aufgelöst;
  dazu zwei berechtigte eigene Befunde: die Clamp in
  GetEntryCell/GetExitCell verschiebt ohne Nachprüfung, und die
  Rückgabe eines leeren Dictionaries statt null wurde hinterfragt
  (richtige Frage, bewusste Antwort stand aus). **Hilfe:** die
  BFS-Kernzeile `distances[cell] + 1` blockierte — gelöst über die
  Paar-Invariante (Eintragen und Einreihen immer zusammen, Nummer
  steht beim Abarbeiten längst fest) plus Zahlenbeispiel;
  readonly-Referenz-Feinheit und Overlay-Felder erklärt.
  **Fehlerbild:** das wiederverwendete Parameter-`from` als
  Schleifenzeiger hat genau die vorhergesagte Verwirrung erzeugt —
  Befund fürs Refactoring, kein Lesefehler.

- **2026-11-21 · Pathmakers TD: Refactor-Runde Block 1,
  PathConnectivity-Schnitt (Development).** **Selbst:** erste eigene
  Helfer-Schnittversuche — den Nachbar-Init-Block und die
  OnDrawGizmos-Schleife korrekt als Kandidaten erkannt, die Idee
  „ganze While-Schleife auslagern" selbst formuliert (wurde als
  FloodFrom genau so gebaut); bei der Flut-Kern-Frage das Klickfeld
  bewusst verweigert und erst die Folgen verlangt — nach der
  Abwägung (Ownership gegen frühen Abbruch) selbst entschieden.
  **Hilfe:** die Benennung der Schnitte kam noch von Claude
  (DrawReachableOverlay nach Hauskonvention); der Hinweis „bester
  Schnitt ist Löschen" (Directions statt Array) war Claudes
  Gegenvorschlag. **Fehlerbild:** keines — Übungsziel fürs nächste
  Skript: Schnitte selbst benennen.

- **2026-11-21 · Pathmakers TD: Refactor-Runde Block 1, RoutePlanner
  (Development).** **Selbst:** erste eigene Schnitt-Benennungen
  („CandidateList", „BuildWaypointsList Surface Position") — beide
  Kernwörter des zweiten Namens selbst gefunden; den unverständlichen
  Namen CARDINAL_DIRECTIONS reklamiert und damit den
  Verteidigungs-Maßstab der Abgabe selbst angewendet; bei der
  Zentralisierungs-Frage erneut erst die Folgen verlangt, dann
  entschieden; Rename selbst durchgeführt und das eigene Versehen
  („zwei RoutePlanner?") selbst gemeldet. **Hilfe:**
  Ergebnis-statt-Zutat-Korrektur am ersten Namen (CandidateList →
  CollectRouteCells, über die Collect-Familie); ForkMemory als
  Kandidaten-Speicher gedeutet — als Gabelungs-Zähler mit
  Modulo-Tabelle erklärt (die Modulo-Intuition selbst war richtig);
  Rename-Bestandsprüfung durch Claude. **Fehlerbild:** Benennen nach
  der Zutat statt nach dem Ergebnis — einmal korrigiert, Merksatz:
  Der Name trägt, was herauskommt.

- **2026-11-21 · Pathmakers TD: Refactor-Runde, Block-1-Abschluss
  (Development).** **Selbst:** den Abriss-Exploit eigenständig
  entdeckt und vollständig analysiert (Erstattung + weiterlaufende
  Routen = Ressourcen-Vorteil, Lösungsrichtung Abriss-Sperre in der
  Kampfphase selbst benannt) — erster selbst gefundener
  Design-Befund aus einem Sichttest; DefaultPathBuilder allein
  bewertet und begründet unverändert gelassen („so viel Kontrolle
  brauchen wir nicht"). **Hilfe:** beim Versuch, das
  MVP-Denkmodell aus dem Kopf zuzuordnen, fehlte der Begriff und
  die Presenter-Rolle wurde mit der View vermischt (TileView als
  „Presenter, meine Anzeige") — Zuordnung von Claude nachgeliefert.
  **Fehlerbild:** Muster-Namen (MVP) sitzen noch nicht frei
  abrufbar; die Struktur dahinter beschreibt er aber korrekt.

- **2026-11-21 · Pathmakers TD: Refactor-Runde, Fragerunde Block 1
  (Development).** **Selbst:** Distanzfeld-Frage im Kern richtig
  (vom Ausgang fluten, damit der Läufer immer bergab wählen kann)
  und das Gabelungs-Gedächtnis vollständig korrekt durchgespielt
  (rechts/links/rechts per Zähler + Modulo) — beides ohne Hilfe aus
  dem Gedächtnis. **Hilfe:** Grenzfrage (IsOccupied=true,
  HasTile=false außerhalb) mit dem Rig-Vertrag der Spawn-Marker
  vermischt — der eigentliche Mechanismus (sichere Antwort je
  Fragesteller: Bauer darf draußen nie bauen, Läufer läuft draußen
  nie) von Claude nachgeliefert. **Fehlerbild:** zwei benachbarte
  Randmechanismen (Grenz-Defaults vs. Marker-Clamp) verschwimmen
  noch zu einem; die Einzelteile kennt er beide.

- **2026-11-21 · Pathmakers TD: Refactor-Runde, Block 2 · Netz &
  Match (Development).** **Selbst:** Namensarbeit auf neuem Niveau —
  drei Claude-Vorschläge nacheinander mit haltbaren Argumenten
  abgelehnt (Verb-Lesart von BuildNet, künftige Chat-/Steam-Messages
  gegen bloßes „Messenger"); der finale Name BuildGridNetMessenger
  ist inhaltlich seiner, Claude schärfte nur die Wortreihenfolge.
  Log-Design dreifach selbst vorangetrieben: ausführliche Log-Tiefe
  begründet (Playtest-Lesbarkeit), Absender-Stempel eingefordert,
  Stufen-Einwand gestellt — aus dem Einwand wurde die Hausregel
  „ehrlicher Weg". MonoBehaviour-statt-NetworkBehaviour beim
  PlayerSpawner allein hergeleitet; eigene FindAnyObjectByType-
  Erklärung selbst angezweifelt; MatchSetup-Guards und GetRigId
  flüssig gelesen; alle Renames (Klasse, Methode, Parameter) selbst
  per IDE. **Hilfe:** Zwei-Tore-Modell brauchte drei Anläufe (dass
  der Pleite-Klick gar keinen Request erzeugt — Request entsteht
  erst nach dem Laufweg); `List<Vector2Int>[]` als Liste-aus-Arrays
  gelesen; GetSendTarget-Modulo erst übers Zahlenbeispiel; in der
  Fragerunde (1 voll, 2 halb) Torwächter-Besitzer verfehlt
  (Queue/Board statt BuildModeController) und Send-Ring-
  Prüfreihenfolge ausgelassen. **Fehlerbild:** Die Aufrufkette
  rückwärts („wer ruft das auf, was ist vorher schon passiert?")
  wird nicht automatisch geprüft — Klasse-in-sich-Lesen ist stark,
  der Blick auf die Vorstationen fehlt; daneben Typ-Komposition
  von hinten lesen. Gegenmittel für Block 3 verabredet: vor dem
  BuildModeController-Lesen die Klick-Kette laut durchgehen.

- **2026-11-22 · Pathmakers TD: Refactor-Runde, Block 3 ·
  Klick-Ketten-Abfrage (Development).** Das verabredete Gegenmittel
  gelaufen: Kette aus dem Kopf erzählt, vor dem Lesen. **Selbst:**
  Stationenfolge komplett richtig (Werkzeug → Ghost → Queue →
  Brief → Server prüft → Announce baut → TileView), BuildGrid als
  eigenes Rig verortet, Server-Prüfung vor dem Bau benannt.
  **Hilfe:** Eingabe beim PlayerMotor verortet — die
  InputActionReferences wohnen im BuildModeController, der Motor
  ist nur die Beine; und „beim Klick wird gleichzeitig der Request
  gesendet" — der Brief geht erst bei Ankunft. **Fehlerbild:**
  Letzteres ist die Wiederholung der Zwei-Tore-Lücke aus Block 2
  (Request entsteht erst nach dem Laufweg) — diesmal nur einen
  Schritt daneben statt drei; das vordere Tor (freeTiles-
  Vorrechnung) kam in der Erzählung nicht vor.

- **2026-11-22 · Pathmakers TD: Refactor-Runde, Block 3 ·
  Stationen-Durchgang BuildModeController (Development).** Nach dem
  Umbau meldete Isor selbst Verständnisverlust („ich verstehe durch
  die Klasse nicht mehr alles") — gemeinsamer Durchgang in drei
  Stationen (Slot-Druck, Wischzug, Loslassen) als Gegenmittel.
  **Selbst:** Laufzeit-Felder eigenständig per IDE nachsortiert;
  Ungleichheit gefunden (MatchSetup hat Instance, BuildGridNet-
  Messenger wird weiter per FindAnyObjectByType gesucht — Frage für
  den Queue-Durchgang vorgemerkt); Auflöser-Guard, Hotkey-Methode,
  Verteiler-Switch und ToggleTool flüssig verfolgt; in Station 2
  alle Tore in richtiger Reihenfolge erzählt; HandleSweepRelease
  Zeile für Zeile mechanisch korrekt gelesen. **Hilfe:**
  Ghost-Modell falsch im Kopf (glaubte, Demolish habe keinen Ghost
  — es ist eine wiederverwendete Puppe, Demolish zeigt sie rot);
  Sinn des Hide im default-Zweig (Aufräumen beim Werkzeug-Weglegen
  mitten im Hovern); freeTiles-Abzug der laufenden Aufträge beim
  Erzählen übersprungen; NO_CELL und HandleSweepRelease als neue
  Konstrukte erklärt bekommen; Shift-Bedingung beim Vorlesen
  invertiert (Shift hält das Werkzeug, nicht umgekehrt);
  BuildOrderKind stolperte über Englisch kind = Art (Kollision mit
  deutschem „Kind"). **Fehlerbild:** Verständnisverlust nach
  Fließband-Schub — ein von Claude am Stück umgebauter Baustein
  fühlt sich fremd an, obwohl jede Einzelentscheidung gemeinsam
  fiel; der Stationen-Durchgang direkt danach holt das auf und
  bleibt Hausmuster. Dazu die ehrliche Selbstauskunft „ich kann
  mir das nicht merken" — eingeordnet als Normalzustand:
  sprechende Namen sind zum Herleiten da, nicht zum Auswendigkönnen.

- **2026-11-22 · Pathmakers TD: Refactor-Runde, Block 3 ·
  Fragerunde (Development).** Drei Fragen aus dem Blockstoff.
  **Selbst:** Queue-Lesedurchgang davor stark (alle Tore in
  Reihenfolge, eigene Renames live per IDE, Scale-Helfer und
  Instance-Frage als eigene Befunde); in der Fragerunde den
  UI-Button-Mechanismus abgerufen (feuern beim Loslassen); TileGhost
  sauber als „kein Befund" gelesen; Singleton-Grenzfrage („verhindert
  der Zeiger eine zweite Instanz?") selbst gestellt. **Hilfe:**
  Schadensbild zum verschluckten Release-Frame (Werkzeug klebt)
  nicht hergeleitet; Vorrechnung 5 statt 4 — Auftrag in Arbeit „noch
  in der Queue" verortet, tatsächlich Dequeue beim Losgehen plus
  Ternary-Zählung (dritter Kontakt); Auflöser-Schlüssel („Grid
  zuletzt") einen Tag nach der Erklärung nicht abgerufen.
  **Fehlerbild:** Zustandsübergänge werden an den falschen Moment
  geheftet — „Brief bei Klick" (Klick-Kette), „Dequeue bei Ankunft"
  (Fragerunde) sind derselbe Fehler in zwei Kleidern: Wann-Fragen
  („in welchem Frame passiert X?") brauchen eigenes Training,
  Was-Fragen sitzen deutlich besser.

- **2026-11-22 · Pathmakers TD: Refactor-Runde, Block 4 ·
  Bewegungs-Ketten-Abfrage (Development).** Abfrage vor dem Lesen,
  erstmals mit ausdrücklichem Wann-Fokus (Gegenmittel zum
  Fragerunden-Fehlerbild vom selben Tag). **Selbst:** bester Abruf
  der Runde — Eingabe-Besitzer in der Antwort selbst korrigiert
  (setzte bei PlayerMotor an, schwenkte allein auf das
  Eingabe-Skript um; in Block 3 war genau das noch der Fehler);
  beide Wann-Fragen richtig (CancelAllOrders sofort beim Klick,
  Bewegung im selben Frame, Begründung „weil es im Update ist").
  **Hilfe:** ClickMarker-Mechanik halb — vermutet, die Zielposition
  werde ihm „übermittelt"; tatsächlich wird er per Instantiate am
  Treffpunkt geboren und weiß selbst nichts. **Fehlerbild:** Das
  Wann-Training greift beim ersten Versuch; Kopf laut eigener
  Aussage „ausgebrannt", Tagesziel trotzdem Rundenabschluss —
  Tempo- und Umfangsentscheidung je Block vereinbart.

- **2026-11-22 · Pathmakers TD: Refactor-Runde, Block 4 ·
  Durchgänge + Fragerunde (Development).** **Selbst:** Vier Skripte
  gelesen, davon zwei als „kein Befund" sauber erkannt (PlayerMotor
  mit richtig hergeleitetem HasArrived/HasFullPath-Paar); Kamera-
  Update-Zerlegung selbst vorgeschlagen, Feld-Unordnung erspürt
  (Laufzeit-Bool im Inspector-Block); Input-Actions im Asset
  nachgeschlagen statt geraten; Territorial-Stub mit eigenem
  NavMesh-Argument hinterfragt; Fragerunde: Zeiger-oder-Suche voll,
  Feindgebiets-Kette fast voll (inkl. Wann des Queue-Clears).
  **Hilfe:** Material-Leak nicht selbst gefunden, Warum-der-Kopie
  fehlte (geteiltes Asset), „Variable erstellt den Container"
  korrigiert (Zeiger vs. Objekt — Wiederkehrer der Typ-Themen);
  „Enable = zuhören" erneut korrigiert (Polling, Block-3-Thema);
  Richtung des Markers verdreht (schrumpft). **Fehlerbild:**
  Wann-Fragen diesmal weitgehend getroffen — der Trainingsfokus
  wandert zu Referenz-Mechanik (wer erzeugt ein Objekt, wer zeigt
  nur drauf).

- **2026-11-27 · Pathmakers TD: Abgabetag (Development).**
  **Selbst:** das Host-Authority-Modell aus dem eigenen Bau korrekt
  beschrieben (Clients senden Anfragen, der Host validiert) und
  aktiv nach dem Fachbegriff dafür gefragt; den Abgabetest selbst
  getrieben und Blocker sauber von bekannten Kanten getrennt
  (Freeze, fehlende Beenden-Option, Warnungen). **Hilfe:** UDP/TCP
  als Transportprotokolle von der Authority-Ebene getrennt bekommen
  (Verwechslung aus dem Unterricht); Antwortsatz für die
  Pitch-Nachfrage vorbereitet. **Fehlerbild:** keines — eine
  Einordnungsfrage, kein Arbeitsfehler.

- **2026-11-28 · Stream-Session: Kanal-Komplettaufbau (Development).**
  **Selbst:** OBS-Quellen und Szenen eigenständig umgebaut (Alert-Quelle
  skaliert/positioniert, Rahmen-Trick mit Überstand verstanden); die
  entscheidende Architektur-Idee kam von Isor — alle Alerts über die
  Twitch-Box statt StreamElements, SE nur noch Bot + späteres Tipping;
  ebenso die Eine-Währung-Entscheidung (Kanalpunkte = „Rosi Coins").
  Probestream selbst durchgeführt und abgenommen. **Hilfe:** Hotkey-
  Kollision (F11 = OBS-Vollbild) und verlorenes Audio-Gerät (Kraken
  neu nummeriert) von Claude diagnostiziert; Monitor-Grauschleier als
  IPS-Panel-Grenze eingeordnet statt weiter an Reglern zu drehen.
  **Fehlerbild:** keines — Technik-Aufbau, keine Code-Arbeit.

- **2026-12-01 · Pathmakers TD: Türme-Unterricht (Brainstorm/Design).**
  **Selbst:** Server-Authority zu Ende gedacht und die eigene Lücke
  präzise benannt („wie kommt der Server an die Collider?");
  Queue-Targeting über TriggerEnter/Exit als Alternativmodell
  entworfen; die AOE-Einsicht allein gefunden (Fläche ist erst am
  Einschlag buchbar); Batching-Instinkt richtig (sammeln statt
  dauersenden = Netz-Takt); Prüffrage zur Gast-Kopie korrekt
  beantwortet (nur Anzeige, Skript könnte aus). **Hilfe:** das
  Weltmodell fehlte — jede Maschine trägt eine volle Weltkopie, der
  Host hat die Collider selbst; den Knoten „unsichtbares Projektil als
  Datenerfassung" aufgelöst (Treffer ist Buchung, kein
  Physik-Ereignis); Einordnung der Endgame-Kosten (Engpässe sind
  Bandbreite und Deko, nicht die Host-Buchhaltung). **Fehlerbild:**
  kein Code-Fehler — Verständnis-Session; Muster: Simulation und
  Darstellung verschmelzen im Kopf, die Trennung „Buchhaltung gegen
  Theater" saß danach.

- **2026-12-03 · Pathmakers TD: Pitch-Vortrag M1.** **Selbst:**
  Vortrag gehalten; aus dem eigenen Durchgang zwei inhaltliche
  Nachzüge selbst erkannt (Welle gegen eigenen oder gegnerischen
  Weg, Third-Person deutlicher) und das Struktur-Feedback korrekt in
  eine konkrete Folienordnung übersetzt (Überblick zuerst, dann
  zusammenhängende Systeme). **Fehlerbild:** laut schriftlichem
  Dozentinnen-Feedback: zu früh zu tief, bevor das Allgemeine
  geklärt war; Zusammengehöriges nicht klar gebündelt/getrennt;
  unsichere Formulierungen („vielleicht haben"); Referenzen ohne
  Bildmaterial als bekannt vorausgesetzt.

- **2026-12-04 · Pathmakers TD: P4-Design-Runde (Brainstorm/Design).**
  **Selbst:** die Host-Disconnect-Falle eigenständig erkannt und
  gegen Claudes Empfehlung gehalten (ein End-Panel in der GameWorld
  wäre beim Host-Quit kaputt, weil die Netz-Welt auf den Clients
  despawnt) — daraus die Endszenen-Entscheidung abgeleitet; den
  Maßstab „Richtung Alpha bauen" selbst gesetzt (Endszene gleich
  mitbauen statt mehrfach anfassen); die Escape-Treppe nach
  Gegenüberstellung bewusst bestätigt. **Hilfe:** das
  Schnappschuss-Muster (lokal kopieren vor dem Trennen, statischer
  Container überlebt den Szenenwechsel) und die Einordnung, dass die
  Bühne die Modal-Mechanik schon trägt. **Fehlerbild:** keines —
  Design-Runde ohne Code.

- **2026-12-05 · Pathmakers TD: P4-Bau Teil 2 — Endszene und
  Quit-Kette (Development).** **Selbst:** die Bühne in der Revue
  korrekt erklärt (Release nur durch den Besetzer selbst,
  CloseCurrent als Befehl von außen — eigene Worte, sauber
  getrennt); den Capture-Kern selbst getippt und die Extraktion in
  eine Hilfsmethode selbst eingefordert; CaptureSnapshot (Bretter
  zur Laufzeit holen, Wächter, Capture-Aufruf) beim ersten Anlauf
  logisch fehlerfrei; eigener Namens-Fund — livesboards/
  resourceBoards als falsche Mehrzahl erkannt und begründet; den
  Wiederspiel-Bug der Quit-Kette selbst aufgespürt (Kette
  durchgespielt, beide Symptome präzise gemeldet — Eingabe tot,
  Fehler am Send-Slot).
  **Hilfe:** zwei Capture-Fehler erklärt bekommen (RemoveAt statt
  Clear; RigId/OwnRigId in der Schleife vertauscht — das
  Zahlenbeispiel „beide heißen Player 2" löste es); BuildBoardText
  überforderte als Ganzes, das Fremdbeispiel Einkaufszettel für den
  String-Aufbau half, danach den Code in benannte Einzelschritte
  umschreiben lassen („zu verwirrend geschrieben" → verständlich);
  die Diagnose des Wiederspiel-Bugs kam von Claude — statische
  Merker überleben den Szenenwechsel, Quit trat nie von der Bühne
  ab (die Kehrseite desselben Static-Musters, das den Schnappschuss
  trägt).
  **Fehlerbild:** invertierter Wächter (`Count > 0` statt `== 0`) —
  der Sonderfall hätte den Normalfall verschluckt; dazu Isors
  Arbeits-Feedback: vor jedem Baustein erst Was und Warum erklären,
  dann bauen — als fester Takt übernommen.

- **2026-12-07 · Pathmakers TD: Block-6-Vorlauf — Selbsteinschätzung
  und Static-Wiederholung (Development).** **Selbst:** den eigenen
  Lernstand präzise benannt (Wunsch nach höherer Messlatte, Solo-Modus
  für Block 6 selbst vorgeschlagen) und die Static-Lücke von sich aus
  gemeldet statt überspielt. **Hilfe:** Wiederholung static —
  Fehlvorstellung „static = nur einmal initialisierbar, im Normalfall
  public" korrigiert auf „gehört der Klasse statt dem Objekt;
  Sichtbarkeit ist ein zweiter, unabhängiger Schalter"; eingeordnet an
  den eigenen Beispielen (GameLog, Instance-Zeiger,
  NEIGHBOR_DIRECTIONS). **Fehlerbild:** Begriffsvermischung
  static/Sichtbarkeit — zwei unabhängige Schalter als einer gedacht.
  Nachtrag: Transfer selbst versucht (GameLog und ein künftiges
  Speichersystem als static?) — GameLog richtig erkannt, beim
  Speichersystem die Trennung Dienst gegen Zustand nachgereicht
  bekommen (Dienst darf static sein, Zustand überlebt auf der Platte,
  nicht im static-Feld).

- **2026-12-12 · Pathmakers TD: Block-6-Start — Architektur-Entwurf
  Türme (Development, Solo-Modus).** **Selbst:** das Zielmodell vor
  dem ersten Code eigenständig hergeleitet und in eigenen Worten
  erklärt: TowerBase als Controller mit zwei Steckplätzen
  (TowerDefinition liefert Werte, TowerAttackStrategy das Verhalten),
  die Attacke selbst in „wer wird getroffen" und „wie wird
  ausgeteilt" zerlegt; TowerAttackStrategy von sich aus als
  ScriptableObject angelegt, damit Verhalten Assets werden; vor dem
  Lostippen erst die Richtung abgesichert statt drauflosgebaut.
  **Hilfe** (Stütz-Anteil, alles Stufe Systemfakt/Hinweis, kein
  Code): Vererbungs-Achse sortiert (Türme erben nicht, die Verhalten
  schon — Composition over Inheritance); Unity-Fakten nachgereicht:
  SO-Klassen können Methoden tragen, Interface-Felder serialisiert
  der Inspector nicht (darum abstrakte SO-Basisklasse statt
  Interface), ein SO-Asset wird von allen Türmen geteilt → Verhalten
  zustandslos, Zustand in die TowerBase. **Fehlerbild:**
  Fehlvorstellung „ScriptableObjects können keine Methoden haben";
  anfangs Vererbung je Turm-Typ und Steckbrief als Ort des
  Verhaltens-Codes vermischt (Steckbrief nennt das Verhalten, der
  Code lebt im Verhalten selbst).
  Nachtrag (gleiche Session): beim Weiterdenken Klassen- und
  Asset-Ebene der ScriptableObjects vermischt — Ausweichmodell „eine
  Strategie-Klasse, Muster per Inspector-Häkchen" gebaut und die
  Sackgasse halb selbst bemerkt („dann hätte ich wieder nur ein
  Pattern"); nachgereicht: SO-Klassen lassen sich normal beerben und
  überschreiben, Assets entstehen je Erben-Klasse — das
  Häkchen-Modell wäre Fattening (eine Riesenklasse voller
  Fallunterscheidungen).
  TowerBase-Bau, erster Schub (gemeinsame Phase, Isor tippt):
  **Selbst:** Host-Tor, Cooldown-Countdown und
  Initialize-Signatur passend zum Messenger-Aufrufer ohne Vorlage
  getippt; LayerMask-Feld aus der Vorlage übernommen; _damage
  konsequent entfernt (Weg 1); SerializeField-weg-Instinkt bei der
  Strategie-Referenz war richtig (Steckbrief nennt das Verhalten).
  **Fehlerbild:** Wächter erneut invertiert (`< 0` returnt statt
  `> 0` — Wiederholung des P4-Musters, Lese-Trick „wann will ich
  NICHT weitermachen" mitgegeben); FireInterval in die laufende Uhr
  statt in die Intervall-Kopie geschrieben (hätte Dauerfeuer nach dem
  ersten Schuss gegeben) — beide per Zahlen-Trace gezeigt, Isor fixt
  selbst.
  Muster-Phase zu Ende gebaut (Regler „Muster gemeinsam,
  Wiederholungen solo", DECISIONS 2026-12-12): **Selbst:** Weiche,
  Behalten-Prüfung und die komplette First-Regel-Schleife nach
  Satz-Schritten getippt (Schleife im ersten Anlauf fehlerfrei,
  eigener Methodenname SelectNextTarget); beim Sichttest den
  Messenger-GetComponent-Umbau selbst diagnostiziert und die
  Prefab-Ursache des NullRef mitten im Monolog selbst benannt
  (dann wieder verworfen — Claude bestätigte die eigene Diagnose);
  Stop-NullRef selbst als Teardown-Problem eingeordnet; die
  NetworkVariable-Warnung eigenständig fast korrekt erklärt
  (Schreiben vor Spawn); Upgrade-Modell korrekt formuliert
  (Steckbrief-Tausch statt Klassenwechsel). **Hilfe:** Obertyp und
  erster Erbe als erklärte Code-Blöcke (erste abstrakte Klasse —
  Gerüst-Stufe auf Ansage), Getter/this-Verdrahtung als Haps mit
  Erklärung, Editor-Checkliste fürs Umstöpseln, Teardown-Guard als
  Zeile. **Fehlerbild:** Interface-gegen-abstrakt als „darf gegen
  muss" einsortiert (beide erzwingen nach Beitritt — Unterschied
  ist Mitgift/Mehrfachbeitritt/Serialisierbarkeit); Klasse und
  Asset erneut kurz verschmolzen (MageAttackStrategy „als Asset");
  alter Wächter blieb beim Guard-Einbau doppelt stehen.
  Schuss-Ketten-Abfrage (VillageArcher laut lesen): zu ~4/5 selbst —
  Initialize-Aufrufer im AnnouncePlaceTower selbst gefunden,
  Server-Rolle selbst korrigiert, Cooldown/Takt, Ziel-halten und
  Schleifen-Mechanik der Zielwahl richtig erzählt. Gestolpert an
  NextWaypointIndex (First-Regel-Mechanik Wegpunkt-Nummer +
  Abstands-Tiebreak unbekannt — per Zahlenbeispiel nachgereicht) und
  an „Script läuft nur auf dem Server" (läuft überall, die Logik ist
  per frühem Return host-exklusiv); Null-als-tot-Erkennung im
  Validitäts-Check nachgereicht. Danach Regler-Entscheid „Muster
  gemeinsam, Wiederholungen solo" (DECISIONS 2026-12-12) und
  TODO-Gerüst in TowerBase; Build-Breaker in beiden neuen Dateien
  (IDE-eingeschlepptes `using NUnit.Framework;`) von Claude entfernt.

- **2026-12-12 · Pathmakers TD: Block 6 Solo-Messstrecke —
  Area-Station (Development, Solo).** **Selbst:** AreaTargetAttackStrategy
  solo von der leeren Datei begonnen (OverlapBox-Ansatz, Treffer-Schleife
  mit Null-Weiche nach dem Muster); Debug-Sicht selbst als Bedürfnis
  erkannt und den Gizmo-Hook eigenständig verdrahtet (virtuelles
  DrawGizmo im Obertyp, Overrides in beiden Erben, Aufruf aus
  TowerBase); eigene Zwischenidee (Return im leeren Hook) selbst
  verworfen. **Hilfe** (auf Zuruf, Stufe Richtung/Zuschnitt): wer
  zeichnen darf (Gizmo-Callbacks nur auf MonoBehaviour, die
  Gizmos-API von überall innerhalb des Callbacks) und
  Hook-Zuschnitt nach Besitzfrage. **Fehlerbild:** Unity-Callback
  mit Parameter angelegt (`OnDrawGizmos(TowerBase tower)` — Unity
  ruft nur die parameterlose Form, Callback lief nie) und in der
  Durchreiche this/Parameter vermischt; Null-Wächter hinter dem
  Null-Glied angesetzt (`FocusedTarget.transform.position == null`
  — der Wächter dereferenziert selbst, was er prüfen soll, und
  Vector3 als Werttyp kann nie null sein; Kette-reißt-am-ersten-
  Glied per Stacktrace-Zeile gezeigt).
  Station fertig gemeldet: Attack-Logik (OverlapBox um das gehaltene
  Ziel, Treffer-Schleife, Schaden aus dem Steckbrief) komplett solo
  und im ersten Sichttest funktional; Testmethode selbst gewählt
  (Strategie-Asset im VillageArcher-Steckbrief getauscht statt
  neuer Turm); Halbkanten-mal-zwei im Gizmo selbst richtig
  umgesetzt. Review-Befund Claude: _monsterLayer doppelt
  (Strategie-Asset gegen TowerBase — Besitzfrage), Namenshinweis
  _aoeRange trägt Halbkanten.
  Chain-Station (vorher MultiShot — Begriff selbst hinterfragt,
  Chain/Bounce als richtigen Namen erfragt, Design selbst
  entschieden: 3 Sprünge, kein Zurückspringen, MultiShot als
  späteres Upgrade geparkt): Raycast-Kette solo entworfen und
  gebaut (eigener Ansatz statt Vorgabe), Fehlersuche selbst
  getrieben (Intervall 20 s + Schaden hoch als Isolations-Test,
  Richtung als Verdacht selbst benannt). **Fehlerbild:** Position
  minus Richtungsvektor als „Richtung" verwendet (Position-gegen-
  Richtung-Verwechslung, Haupt-Bug); Off-by-one im Schleifenkopf
  (`<=` statt `<` — ein Sprung zu viel); Treffer-Liste als Feld im
  geteilten SO-Asset (Zustand im Asset — kollidiert mit der
  Zustandslos-Regel und bricht beim geplanten Coroutine-Umbau);
  Coroutine-Idee richtig, aber Ort falsch gedacht (SO kann kein
  yield — Verzögerung wäre Sache des Turms).
  Chain-Abschluss (Claude-Bau nach Energie-Ende, deklariert; Isor
  las den fremden Code laut): **Selbst:** OverlapSphere-Suche,
  Contains-Sperre und Distanz-Vergleich korrekt erzählt;
  Performance-Frage selbst gestellt (Neuberechnung je Sprung).
  **Fehlerbild/Lücken:** Szene-Wert gegen Code-Default nicht
  präsent (suchte die 1000 im C#-Feld statt im serialisierten
  Szenen-Wert — Verwandter der Klasse/Asset-Verwechslung); geerbte
  Methode nicht gefunden (StartCoroutine in TowerBase gesucht
  statt in MonoBehaviour); Rezept-gegen-Herd bei Coroutinen
  (IEnumerator darf im SO stehen, nur der Runner muss ein
  MonoBehaviour sein) nachgereicht. Unity-Neustart-Falle erlebt:
  offene Szene und Assemblies laden Plattenänderungen nicht von
  selbst.
  Reflektierrunde (4 Fragen): Rezept/Herd und Szene-gegen-Code
  sitzen (3+4 klar beantwortet); Position-gegen-Richtung noch
  wacklig (Antwort blieb im Ungefähren, aber gute Anschlussfrage
  nach „backward" — es gibt kein transform.backward, −forward ist
  das Idiom); Wächter-Frage mit dem Edit-Mode-Problem verwechselt
  (die Kette-reißt-am-ersten-Glied-Regel nicht wiedergegeben) —
  beide Punkte als Wiedervorlage für die Block-6-Fragerunde.
  Selbsteinschätzung ehrlich („am Ende abgekürzt" — deckt sich mit
  dem deklarierten Claude-Fertigbau der Chain).

- **2026-12-13 · Pathmakers TD: Block 6, Slow-Vorbau — Design-Runde
  Status-Effekte und Station 1 (Development, Solo-Messstrecke,
  Regler nachjustiert: Hülle + TODOs von Claude, Code von Isor).**
  **Selbst:** Status-Effekt-Architektur eigenständig vorgeschlagen
  (Effekt als eigenes Objekt statt Logik im Monster — gegen Claudes
  einfacheren Erstvorschlag gehalten und gewonnen); die
  Vermischungs-Frage an der Strategie selbst erkannt (Effekt-Werte
  gehören nicht ins Angriffsverhalten → eigener Effekt-Steckbrief);
  Stack-Regel als Effekt-Eigenschaft selbst verortet; Basisklasse
  als reines C# selbst vermutet (richtig); Konstruktor nach
  Zwei-Minuten-Auffrischer (fremdes Beispiel) selbst gebaut; Tick
  und Abgelaufen-Property selbst; Skalierungsfrage des
  Hook-Musters selbst gestellt („braucht dann jede Wirkung einen
  Basis-Eintrag?" — die richtige Architektur-Frage, kein
  Verständnis-Mangel).
  **Fehlerbild:** Setz-und-Rücksetz-Reflex zum dritten Mal (leeres
  Finished()/Init() trotz entschiedenem abgeleiteten Wert — das
  Modell „verstellen und zurückstellen" sitzt tief); invertierte
  Bool-Grenze (IsEffectOver mit > statt <=); protected/public an
  der Rufer-Frage (Tick protected, obwohl das Monster ruft);
  Einfachvererbung nicht präsent (Erbe als MonoBehaviour
  vermutet, obwohl Basis reines C#); Stapelbar-Flag trotz
  frischer Sortier-Tabelle in die Instanz-Basis gelegt.
  **Stütze:** Erklärstufen bis Zahlen-Dialog nötig beim virtuellen
  Basis-Hook (GetSpeedFactor — zwei Anläufe, erst das
  Monster-fragt-Liste-Beispiel mit Gift/Slow trug); Frust-Moment
  („bin ich dumm?") an derselben Stelle — aufgelöst über „eine
  Frage je Wirkungs-Art, nicht je Effekt".
  Nachmittag (nach dem Überlast-Gespräch im geführten
  Einzel-Handgriff-Format): **Selbst:** `: base`-Kette nach fremdem
  Beispiel korrekt gebaut und die Durchreich-Logik fehlerfrei
  zurückerzählt (Kontrollfrage 0,5-gegen-1 voll, samt „wer `new`
  ruft, bestimmt die Werte"); die `BuildEffect`-Fabrik-Zeile ohne
  Vorlage exakt richtig; Wort `speedMultiplier` samt
  Buff-Erweiterung (>1) selbst hergeleitet; den
  `_duration`-Doppelgänger als Problem selbst bemerkt (Frage richtig
  gestellt, Lösung — geerbtes Feld einfach benutzen — nachgereicht);
  Asset-Ordner `SO_Settings/Effects/` selbst angelegt.
  **Fehlerbild:** zweite Erb-Säule nicht präsent („niemand erbt von
  StatusEffectDefinition", trotz UML-Tafel vom Vormittag); geerbtes
  Feld neu deklariert statt benutzt (Verdeckung); Überlast-Kipppunkt
  nach drei neuen Konzepten an einem Vormittag — Zusammenhang
  verloren gemeldet, Format daraufhin umgestellt.
  **Stütze:** Steckdosen-Analogie am eigenen TowerDefinition-Slot
  brachte den Basis-Zweck (erst der dritte Anlauf trug);
  Claude-Anteil an der Last benannt: Doppel-Nummerierung
  Ablauf-Schritte gegen Bau-Stationen, zu lange Erklärtexte.
  Meta-Gespräch Selbstzweifel (Junior-Reife, Stundenbilanz
  99 h 37 Projekt): Ergebnis die vier Lern-Griffe samt
  Überlast-Format (DECISIONS Pathmakers → „2026-12-13 —
  Lern-Griffe im Vollpensum"); AI-freie Übungs-Schiene klar
  abgelehnt. Zeit heute 3 h 07 (Grindstone).

- **2026-12-13 · Pathmakers TD: Block 6, Slow-Stationen 5–7 — zweite
  Session (Development, Solo-Messstrecke).** Erster Einsatz des
  Drei-Minuten-Abrufs am Session-Start. **Selbst:** Asset-Säule
  frei abgerufen (StatusEffectDefinition als Basis,
  SlowEffectDefinition als Erbe) samt Zweck (Inspector-Austausch,
  Baustein-System analog Strategy); die Restarbeit richtig
  umrissen (Monster muss Effekte besitzen, Turm muss auslösen,
  Kette verdrahten). **Fehlerbild:** Laufzeit-Säule nicht benannt
  (MonsterStatusEffect/SlowEffect als gestern Gebautes fehlte im
  Abruf) — Wiederholungsmuster: zweite Session in Folge fällt
  genau eine der beiden Erb-Säulen aus dem Bild (gestern „niemand
  erbt von StatusEffectDefinition", heute die Laufzeit-Ebene).
  Nachschub zum Abruf (Endbild, frei erzählt): die On-Hit-Naht
  vom Vortag eigenständig neu hergeleitet — erst „Skills" als
  eigene Schicht vermutet, dann im Reden selbst verworfen
  („kein extra Skill nötig: Attack-Strategie + Effekte ergeben
  den Skill automatisch") und die Effekt-Liste an der
  TowerDefinition vorgeschlagen, ohne zu wissen, dass genau das
  als Naht beschlossen ist (DECISIONS → „On-Hit-Naht"); dazu
  Monster-Seite korrekt (eigene Werte, Effekte beeinflussen sie).
  Station 5 (Monster-Anbau, angefangen — Fortsetzung morgen in
  derselben Session): **Selbst:** Entwurf vor Gerüst geliefert
  (Liste, Annahme-Methode, Durchrufen; Abgrenzung „BuildEffect
  gehört zur Turm-Station" selbst gezogen); Annahme-Signatur an
  der Weggabelung selbst entschieden (Weg B: Turm reicht den
  Steckbrief, Monster liest Stackable und baut die Instanz);
  Tick-Schleife rückwärts selbst getippt; die Doppel-Schleife
  (Tick und Tempo über dieselbe Liste) selbst bemerkt und das
  Zusammenlegen angestoßen. **Fehlerbild:** Off-by-one im
  Schleifenkopf erneut (i = Count statt Count − 1 — Wiederholung
  des Chain-Musters; als Kontrollfrage gestellt, Antwort steht
  noch aus). **Stütze:** Sammel-Variable (accumulator) mit
  Zahlenbeispiel fürs Produkt (Start 1 gegen Start 0); die
  Reihenfolge im Schleifenkörper (erst Tick, dann Weiche
  abgelaufen/sonst) nachgereicht. Schnitt auf Isors Ansage
  (Energie-Ende); Stand als TODOs in Monster.cs festgehalten.

- **2026-12-14 · Pathmakers TD: G2-Durchgang gestartet — Design-Runde
  GDD-Bilder (Brainstorm/Design, Lernmodus).** **Selbst:** Die
  Kern-Schleife-Definition gegen Claudes ersten Bildentwurf gehalten
  (Spieler-Verben Bauen/Senden/Kämpfen statt Phasen-Uhr — deckt sich
  mit `GDD_RULES.md`, der Entwurf wurde gekippt); am eigenen Bild den
  Farb-Befund selbst benannt (Phasen-Schildchen zu nah am
  Kämpfen-Orange — die Rot-Grün-Schwäche als Prüfinstrument genutzt);
  die Belohnungs-Seite der Schleife (Wirtschaft als Ertrag der drei
  Verben) selbst ergänzt. **Stütze:** keine — die Design-Urteile
  kamen von Isor, Claude baute nur um. Abend-Reflexion am
  Session-Ende: Überlast und Zukunftsängste offen benannt (Job,
  Geld, Tempo-Sorge am Spiel); als Druckquelle am Spiel den eigenen
  hohen Anspruch selbst erkannt, nicht einen Rückstand — der
  Zeitplan liegt im Soll.

- **2026-12-16 · Pathmakers TD: GDD-Neugliederung entschieden
  (Brainstorm/Design, Lernmodus).** **Selbst:** Die Struktur-Schwäche
  des eigenen GDD selbst diagnostiziert (Kapitel zu vermischt, der
  Leser braucht eine Steigungskurve — deckt sich mit dem
  Dozentinnen-Feedback vom 04.12.) und am Board ein eigenes
  Gliederungsmodell vorgeschlagen: Kapitel-Muster Einleitungstext
  plus Unterkapitel, designte Einheiten je Unterkapitel, wachsendes
  Monster-Kapitel. Dazu den Regel-Schnitt „GDD_RULES allgemein,
  Projekte spezialisieren" selbst gefordert und die
  Verbrauchs-Messreihe fürs März-Update selbst angestoßen.
  **Fehlerbild:** keines — reine Design-Session ohne Code.
  **Stütze:** Claudes Anteil waren die Wirtschaft-Position
  (Treppen-Argument gegen den ersten Wurf hinter den Monstern), der
  Referenzen-Platz samt Anker-Satz im Pitch und der Zuschnitt der
  Regeln in Kopf-, System- und Schluss-Block.

- **2026-12-17 · Pathmakers TD: Quellenverzeichnis und englisches GDD
  (Development).** **Selbst:** Den Formfehler im Quellenverzeichnis
  selbst bemerkt, ohne die Regel noch im Kopf zu haben, und auf die
  eigene TDD-Abgabe als Muster verwiesen; ebenso die zu knappen
  Bildtexte der englischen Fassung selbst gesehen. Upload-Zeitpunkt
  selbst bestimmt. **Fehlerbild:** keines. **Stütze:** Claude
  recherchierte die Quelldaten, schrieb Einträge und Kurzbelege und
  baute die Übersetzung samt Bildern.

- **2026-12-23 · Streamwerk: Regelprüfung, Behebungen, Meldungen statt
  Abfragen (Development).** **Selbst:** Den Umbau auf ereignisgesteuert
  selbst vorgeschlagen („nur aktualisieren, wenn es einen Change gibt,
  mit einem Invoke") und damit das Muster Push statt Pull aus Unity auf
  ein fremdes System übertragen. Den Grundsatz „nur eigene Zahlen, nie
  Zuschauer-Daten" selbst formuliert und zweimal gegen Claudes
  Empfehlung entschieden (eigene Zahlen behalten, Zeiten auf die
  Minute). Selbst nachgefragt, ob die Probe-Zahlen echt sind.
  **Fehlerbild:** keines am Code, er tippt hier nicht. Unsicher war die
  Aufteilung zwischen OBS und Streamwerk (Ebenen, wer stellt was ein);
  geklärt an seiner echten Szenensammlung. **Stütze:** Claude schrieb
  allen Code, las Vertrag und Doku und führte die Prüfläufe.
- 2026-12-23 · Streamwerk, Alert-Blatt und OBS-Umbau — **Selbst:** Jede
  Meldungsart einzeln durchgetestet und Soll gegen Ist genau berichtet;
  so fiel der Zwischenspeicher-Fehler in OBS auf, den Claudes Probe
  nicht zeigte. Die Aufteilung der Alert-Stufen selbst vorgegeben, den
  Tausch von Chat und Quests selbst vorgeschlagen und begründet (Chat
  wird am meisten gelesen). Selbst gebremst: erst abarbeiten, bevor
  mehr auf die Liste kommt. **Hilfe:** Wann ein Alert unten und wann
  oben erscheint, war ihm unklar; geklärt mit einer Tabelle.
  **Stütze:** Claude schrieb allen Code und das Umbau-Skript.
- 2026-12-23 · Streamwerk, Alert-Regel und Ton — **Selbst:** Selbst
  bemerkt, dass die Follower-Meldung in Start, Pause und Ende am
  falschen Platz sitzt, und den Zielplatz benannt. Nach der Behebung
  des Prüf-Funds von sich aus nach dem Testweg gefragt. **Hilfe:**
  keine angefragt. **Stütze:** Auf sein „mach so, wie du denkst"
  entschied Claude alle fünf Design-Punkte, schrieb allen Code und
  prüfte per Bildschirmfoto; an diesem Baustein hat Isor nicht
  mitentworfen, sein Test steht aus.
- 2026-12-23 · Streamwerk, Test und Design-Runde — **Selbst:** Im
  eigenen Test bemerkt, dass „LIVE" auch offline im Bild steht. Den
  Platz der kleinen Meldung selbst eingegrenzt (nur Follow und kleine
  Bits unten, Mittel und Groß oben) und den Tausch von Chat und Quests
  entschieden. Von sich aus gefragt, ob die Twitch-Anbindung Geld
  kostet. **Hilfe:** Der Haken „Video" war ohne Erklärung nicht
  deutbar. **Stütze:** „LIVE"-Verhalten und die Randfälle der
  Regelprüfung entschied Claude, Isor bestätigte.
- 2026-12-23 · Streamwerk, fünf Blöcke und Umbau — **Selbst:** Von
  sich aus das Problem der Start-Reihenfolge (erst Streamwerk, dann
  OBS) benannt. Bei drei Wegen für die Runden-Schleife den Umbau zu
  zwei Schleifen gewählt. **Hilfe:** keine angefragt. **Stütze:**
  Claude schrieb allen Code und entschied die Bau-Details; die Fehler
  im ersten Wurf fanden zwei Prüf-Agenten, nicht Isor und nicht Claude.
- 2026-12-23 · Streamwerk, OBS-Fernsteuerung — **Selbst:** Gegen
  Claudes Empfehlung (Warte-Seite) die Fernsteuerung gewählt und mit
  dem Zielbild begründet: Streamwerk als Controller, später Stream
  Deck. Von sich aus nach doppelter Arbeit und dem RAM-Preis gefragt,
  ein neutrales Gutachten verlangt und die Übersicht samt Countdown-
  Reiter selbst entworfen. **Hilfe:** Beim Befehls-Eingang unsicher,
  die eigene Zusammenfassung stimmte. **Stütze:** Claude schrieb allen
  Code; den Fund zur verdeckten Quelle fand der Prüf-Agent.
- 2026-12-23 · Streamwerk, Weihnachtsversion entwerfen — **Selbst:**
  Den Weg selbst vorgeschlagen (ChatGPT bearbeitet das Layout, das
  Ergebnis liegt über dem jetzigen); er trug besser als Claudes
  Vorhersage. Den ersten HUD-Entwurf selbst als zu schlicht beurteilt
  und ChatGPT mit einem eigenen Satz nachgesteuert, ohne auf einen
  neuen Auftrag zu warten. Eigene Bilder statt Emote entschieden.
  **Hilfe:** Hielt Bewegung für fraglich, bis die Probe sie zeigte;
  nach dem Go einmal gefragt, was als Nächstes zu tun ist. **Stütze:**
  Aufträge 21 bis 23, Messung und Probe-Ebene kamen von Claude.
- 2026-12-24 · Streamwerk, Weihnachtsversion bauen. **Selbst:** drei
  Fehler der Schmuck-Ebene am Abnahmebild gefunden, die Claude
  übersehen hatte (Flecken, Schnee „über der Maske" am Quest-Feld,
  gelbe Reste unter dem Schnee), jeweils mit eigenen Worten für die
  Stelle; den Schalter als Wahl in der Zentrale beschrieben, bevor der
  Bauplan stand; nachgefragt, warum es ruckeln sollte, statt die
  Warnung hinzunehmen. **Hilfe:** keine am Code, der Code kam ganz von
  Claude. **Stütze:** ab dem Schalter auf eigene Ansage ohne Erklärteil
  („zu müde zum Lernen"), der Lernmodus lief also nur bis Block 2.
- 2026-12-27 · Pathmakers TD, Wiedereinstieg Block 6 nach zwei Wochen
  Pause. **Selbst:** von sich aus Unterricht vor dem Bauen verlangt;
  aus dem Kopf richtig erklärt, warum ein geteiltes Strategie-Asset
  keinen Zustand halten darf und warum die Restdauer in die Instanz
  gehört statt ins Definition-Asset. **Hilfe:** der Unterschied
  abstract gegen virtual saß nicht mehr (nur „virtual lässt sich
  ändern"), Erklärung über Pflicht gegen Standardwert nötig.
- 2026-12-27 · Pathmakers TD, Slow fertig (Monster-Anbau, On-Hit-Liste,
  DealHit). **Selbst:** die Tempo-Rechnung in `Monster.Update` in einem
  Zug getippt, obwohl nur der erste Handgriff verlangt war; den
  Entwurf für `ApplyStatusEffect` (Parameter, Wache, Stack-Flag)
  selbst benannt; von sich aus erkannt, dass der Effekt nicht in die
  Angriffs-Strategie gehört (Strategie verteilt, Turm bestimmt das
  Was), und die Liste statt des Einzelfelds vorgeschlagen; den
  Schleifen-Fehler in `DealHit` nach einer Zahlentabelle selbst
  gefunden. **Hilfe:** Auftrag „drei Handgriffe" war zu dicht, erst
  die Fassung mit Warum und Einzel-Handgriff trug; beim
  `GetType()`-Vergleich und beim fehlenden `Add` Schreibweise bzw.
  Hinweis nötig. **Fehlerbild:** `TakeDamage` im Schleifen-Körper
  statt dahinter (Schaden je Effekt statt je Treffer).
- 2026-12-27 · Pathmakers TD, Gutachten-Fehler B1/B2/B5 und die
  Rollback-Lücke. **Selbst:** Enum `MonsterState` statt bool
  vorgeschlagen und nach FSM und Animations-Zustand gefragt, bevor
  getippt wurde; die Reihenfolge „Zustand zuerst, Despawn zuletzt"
  selbst begründet; `RemoveTowerWithRefund` und
  `RememberFirstGoodPath` ohne Fehler getippt; den Fehler „Standardweg
  wird vor der ersten Welle nicht repariert" beim Testen selbst
  gefunden und die Diagnose bestätigt; die Bau-Regel „Türme nur bei
  gültigem Weg" aus dem Kopf gewusst. **Hilfe:** Der B2-Testfall war
  erst mit einem Raster in fünf Ständen nachstellbar; eine
  Setz-Zeile in `ReachGoal` zunächst vergessen. **Fehlerbild:**
  Tippfehler im Methodennamen (`Witch`), von Claude korrigiert.
- 2026-12-27 · Pathmakers TD, Turm-Abriss und Turm-Vorschau (späte
  Stunden). **Selbst:** Einzelklick statt Fegen für Türme entschieden
  und begründet; `TryDemolishTower` bis auf ein Zeichen selbst
  getippt; das Zielbild für Vorschau, Markieren und Auflöse-Effekt von
  sich aus formuliert; bemerkt, dass die zwei Geister-Materialien
  falsch benannt sind (Rot hieß Valid). **Hilfe:**
  MaterialPropertyBlock brauchte eine zweite Erklärung über das
  geteilte Material; `SetDemolishMark` erst nach dem Hinweis auf das
  fehlende if/else richtig. **Fehlerbild:** Negation an der falschen
  Zeile gesetzt (Aufrufer statt Abfrage). **Stütze:** auf eigene Ansage
  („nicht mehr fit zum Coden") schrieb Claude `GetTower`, `MarkTower`,
  `BuildGhost` und die Vorschau-Verdrahtung; die Unity-Handgriffe am
  Prefab machte Isor großteils selbst.
- 2026-12-27 · Sparring Grundlagen und KI-Spielwiese (abends) —
  **Selbst:** die kaputten HUD-Knöpfe der KI-Kopie im Maustest
  gefunden, `On Click` am Zahnrad selbst nachgesehen und die Ursache
  benannt, bevor Claude sie hatte (die Panels fehlen in `NeueHUD`).
  **Hilfe:** Wert- und Referenztypen erst mit einem Schritt-Bild
  greifbar („ich brauche es visuell"); das Sparring endete bei den
  Referenztypen, die Kontrollfrage blieb offen, `Vector3` als struct
  wäre der nächste Punkt.
- 2026-12-28 · Pathmakers TD, Sieg und Niederlage (Design-Runde und
  Bau bis zum `MatchReferee`, mit Sprachsitzung) — **Selbst:** den
  Ablauf des Ausscheidens selbst vorgeschlagen (Popup, Feld-Abbau, Solo
  direkt zur Endszene); beim Rundenzähler von sich aus vom Nachsehen in
  `Update` auf `StartWave` korrigiert; „mit Invoke arbeiten" statt
  durchgehend auslesen selbst genannt; `TryEliminateSeat`, das Ereignis
  `LivesChanged` (vier Stellen nach Vorlage) und `CountSeats` getippt;
  die Kette von `DeductLives` bis zum ausgeschiedenen Platz am Ende in
  eigenen Worten erklärt; das nackte „+ 1" als Literal beanstandet; die
  Architektur-Frage (zu viele Einzelstellen ohne Bündelung) von sich
  aus gestellt. **Hilfe:** die Invoke-Zeile brauchte eine
  Stück-für-Stück-Erklärung (was trägt das Ereignis); das Datenmodell
  des `MatchReferee` wurde erst mit einer Beispiel-Partie zum
  Durchklicken greifbar; im Handler zuerst das falsche Brett gefragt
  (Leben bei `MatchSetup` gesucht). **Fehlerbild:** Bedingung mit
  falschem Zeichen (`< 0` statt ungleich 0; laut Gesprächsmitschnitt
  auch einmal `==` statt `!=` bei `Active`); in `CountSeats` fehlte
  zuerst die Abfrage, der Parameter blieb ungenutzt.
- 2026-12-28 · Pathmakers TD, Ergebnis-Brett im `MatchReferee`
  (nachmittags, mit Sprachsitzung) — **Selbst:** das Schreiben des
  Ergebnisses im Handler ohne Hilfe gebaut (Zeile anlegen, Platz und
  Runde von der `GameClock`, an Index `rigId - 1` aufs Brett); `Equals`
  der Struct richtig gebaut und in eigenen Worten erklärt;
  `GetSeatResult` nach Vorlage getippt und erklärt (leere Zeile oder
  die des Spielers); von sich aus gefragt, ob ein Sammelobjekt je
  Spieler oder eine Datenbank der bessere Ort wäre, und an den
  vorhandenen Statistik-Schreiber erinnert; die Schwellen-Prüfung
  `CheckMatchEnd` nach Einzel-TODOs in einem Zug richtig getippt
  (Solo-Test grün); danach selbst beanstandet, dass
  `HandleLivesChanged` und `CheckMatchEnd` zu viel auf einmal tun, und
  Hilfsmethoden vorgeschlagen. **Hilfe:** die offene Entwurfs-Frage
  zur Schwelle war zu abstrakt („voll durcheinander"), es ging erst
  mit sechs Einzel-Handgriffen weiter; der erste
  Entwurf ging an der Aufgabe vorbei (Werte „übers Ressourcenboard"
  ändern, dann `DeductLives`), erst die Stationen-Tabelle zeigte, dass
  ein Speicherort fehlt; `NetworkSerialize` brauchte mehrere Anläufe
  und blieb nach eigener Aussage „sehr komplex"; die Feld-Zeile der
  `NetworkList` erst mit Vorbild-Zeile und Tausch-Tabelle („Methode
  oder?"); das Füllen in `OnNetworkSpawn` mit fertigem Block.
  **Fehlerbild:** `seatResult.Place = row.Place`, den Variablennamen
  aus der Erklärung statt des eigenen eingesetzt und rechts ein Feld
  statt des Werts. **Stütze:** ab etwa 17 Uhr auf eigene Ansage
  umgestellt (Claude schreibt, Isor entscheidet, Block für Block mit
  Go): Schnappschuss, Endszenen-Zeile, Ereignis `MatchFinished` und
  `MatchExit` schrieb Claude; Isor entschied die Host-Wartezeit (bis
  kein Gast mehr verbunden ist, höchstens 3 s, einstellbar), fragte
  nach, warum der Schnappschuss im Menü-Panel saß, und fand die
  fehlende Referee-Referenz im Inspector anhand der Fehlertabelle
  selbst.
- 2026-12-29 · Pathmakers TD, `StatsBoard` und Meldestellen — **Selbst:**
  `StatsRow` samt `Equals` und `NetworkSerialize` nach dem Vorbild von
  gestern getippt, diesmal ohne fertigen Block; `OnNetworkSpawn` aus
  eigener Herleitung (nur Server, je Client eine Zeile), dabei `ulong`
  statt `var` gewählt, „damit ich sehe, dass es eine Id ist";
  `AddMonsterKilled` allein fertig gebaut („nicht verraten"); die
  Wiederholung in den sechs Methoden selbst erkannt und ungefragt eine
  Hilfsmethode mit `out` gebaut; `i + 1` im Income-Tick und
  `_definition.Bounty` selbst gefunden; nachgefragt, ob wirklich am
  Anfang der Kette begonnen wird; bemerkt, dass acht Parameter zu viele
  sind und dass `gameId` gegen den Beschluss `rigId` steht. **Hilfe:**
  die Kopfzeile von `NetworkSerialize<T>` blieb nach mehreren
  Erklärungen unverstanden („ich weiß nicht, wie man sowas verstehen
  soll"), getippt wurde nach Muster; `rigId` gegen Listenplatz brauchte
  die Regel „einmal oben umrechnen"; das Try-Muster mit `bool` erst
  nach Gegenüberstellung. **Fehlerbild:** Methoden zunächst außerhalb
  der Struct-Klammern; beim Auslagern ging die Schutzprüfung verloren,
  danach stand im Fehlerfall ein Schreibzugriff statt `return`
  (sechsmal); `row.Gold` statt `row.Income` gezählt; die
  Kopfgeld-Zeile zunächst vergessen; drei Feldnamen in der Einzahl.
- 2026-12-29 · Pathmakers TD, Schnappschuss, Endszene, Feld-Abbau —
  **Selbst:** im `MatchSnapshot` TODO 1 bis 7 getippt (sechs Zähler im
  `PlayerResult`, `FinalRound`, `Capture` um zwei Parameter erweitert),
  in `MatchExit` die Abfrage von `StatsBoard` und `GameClock` samt
  Null-Prüfung allein ergänzt; die Sortier-Schleife mündlich richtig
  hergeleitet (`for` über die Plätze, darin `foreach` über die
  Ergebnisse, Bedingung, `Add`); beim Rig nachgefragt, bis das Bild
  stimmte, und die vier Prefab-Instanzen selbst wiedererkannt; gegen
  Ende von sich aus gesagt, dass der Kopf nichts mehr aufnimmt, und
  den gemeinsamen Durchgang für den Folgetag verlangt. **Hilfe:** die
  zurückgegebene Struct in eine Variable legen (TODO 3) · Liste gegen
  Eintrag (`Results.Place` statt `result.Place`) · dass der Referee
  dem letzten Sitz Platz 1 schon gibt und Platz 0 nur beim Abbruch
  mitten in der Partie vorkommt. **Fehlerbild:** Interpolation und
  Verkettung in einer Zeichenkette gemischt (`$"... + { ... }"`).
  **Stütze:** die Zeichenketten der Endszene auf eigene Ansage an
  Claude gegeben („Stringarbeit"), ab dem Popup schrieb Claude alles,
  Block für Block mit Go: `DefeatPanelUI`, `Rig`, die Umbenennung, die
  sechs Abbau-Stationen, den Abgang. Nachvollzogen ist davon nach
  eigener Aussage noch nicht alles.
- 2026-12-30 · Pathmakers TD, Durchgang durch den Code vom 29.12. —
  **Selbst:** `Rig` beim ersten Lesen richtig in Felder, Getter und
  Methoden zerlegt; den Hin-und-Rück-Weg `RemoveAllMonsters` →
  `RemoveWithoutReward` → `UnregisterMonster` eigenständig durch beide
  Dateien verfolgt; von sich aus gefragt, ob nach dem Abbau noch ein
  Monster spawnen kann, und ob die automatische Weg-Korrektur ein
  leeres Rig wieder füllt (beides echte Prüfpunkte); `rigId - 1` und
  den Null-Wächter in `GetRig` richtig begründet; Vorbuchen der
  Kolonne in der `GameClock` richtig begründet („Count wäre wieder
  auf null"); `_gameId` in `SendBuilding` selbst zu `_rigId`
  umbenannt, Szenenwerte von Hand neu gesetzt, im Solo geprüft.
  **Hilfe:** dass `_monsters.Remove` die Methode der Liste ist und
  nicht der Monster-Klasse · Folge ohne Kopie ist eine Exception,
  kein Datenverlust · Platz = aktive Sitze plus 1 (zunächst als
  Index-Ausgleich gelesen) · der Merker `_isShowPending` und warum
  `Update` entscheidet, erst nach einer Zeitachse im Chat klar ·
  `FormerlySerializedAs` nicht verstanden, bewusst den Handweg
  gewählt. **Fehlerbild:** `LobbyPlayerSpawner` statt `PlayerSpawner`
  geöffnet.
- 2026-12-30 · Pathmakers TD, Sende-Panel Etappe 2 — **Selbst:**
  Entwurf der Karte traf alle sichtbaren Teile · `Setup` in
  `SendMonsterCardUI` beim ersten Versuch richtig, Preis aus dem
  Datenblatt samt `ToString` · `GetDefinitionCount` selbst
  hergeleitet („nur return … Length") · den Namensstreit um die
  Typ-Nummer selbst entschieden und die dritte Stelle in der Karte
  selbst bemerkt · Vertauscher 565 statt 556 beim Vorlesen der Werte
  gefunden · gesehen, dass der X-Knopf über zwei Hintergründen
  liegt. **Hilfe:** Identität der Karte (Nummer und Datenblatt)
  fehlte im Entwurf · Schleifenbedingung zuerst mit „größer gleich",
  dann „kleiner gleich" angesetzt · `Instantiate` mit Rückgabe in
  eine lokale Variable nur mit Diktat, verstanden erst beim Sehen der
  16 Karten · Pivot als Anteil von 0 bis 1 erst über den blauen Kreis
  in der Szene klar. **Fehlerbild:** Feld für die Vorlage zuerst wie
  die Klasse benannt.
- 2026-12-30 · Pathmakers TD, Sende-Panel Etappe 3 und Panel-Blocker —
  **Selbst:** erkannt, dass das Zuweisen je Knopf im Editor bei
  Laufzeit-Karten nicht mehr geht · Kernidee selbst gefunden: eine
  Methode für alle Klicks, die Typ-Nummer kommt als Parameter ·
  begründet, warum nur das Panel den Spawner kennen soll („nicht so
  verkettet") · die Panel-Methode selbst `RequestSendMonster` genannt
  (treffender als der Vorschlag) · den Aufruf in `SendOnClick` nach
  einem Hinweis selbst korrigiert (Name und Argument) · bemerkt, dass
  der Karte ein Text für den Vorrat und ein Bild für die Münze fehlen
  · `CoinIcon` passend zu `MonsterIcon` benannt · beim X-Knopf zwei
  eigene Hypothesen (Raycast an der Leiste, Dauer-Anzeige), die zweite
  selbst getestet und widerlegt · Architektur-Einwand: Schließen per
  Klick daneben gilt für jedes Panel, dazu die Verknüpfung mit der
  Bühne selbst vorgeschlagen · Blocker-TODOs 3 und 4 allein aus dem
  Kommentar, die Zeile richtig nach dem `Claim`. **Hilfe:** die zwei
  Wege von der Karte zum Spawner erst nach einer konkreten
  Gegenüberstellung klar · Signaturen und Aufrufe überwiegend mit
  Ansage getippt (Feld, `Setup`-Parameter, `RequestSendMonster`,
  `OnBlockerClicked`) · `this` gegen Ereignis nicht greifbar, die
  Empfehlung übernommen · Anker-Voreinstellung (Bottom gegen Stretch)
  nachgefragt · Messweg über „Selected" am EventSystem kam von
  Claude. **Fehlerbild:** Aufruf mit dem alten Methodennamen und ohne
  Argument · Tippfehler `monsterTypId`.
- 2026-12-30 · Pathmakers TD, Sende-Panel Etappe 4 — **Selbst:** Typen
  der Datenblatt-Felder richtig (zweimal string, Sprite) · Felder und
  Getter in `MonsterDefinition` ohne Korrektur, die Getter unangesagt
  · gefragt, wozu das Boss-Kennzeichen gut ist (es hatte keinen
  Abnehmer) · Icons statt Wörter und die Effekt-Zeile selbst
  eingebracht, dazu die Frage nach mehreren Skills · „kommt die Info
  nicht übers EventSystem?" · `ShowMonsterInfo` mit sechs richtigen
  Zuweisungen · den Aufruf in `Start` · beide Pointer-Methoden ohne
  Korrektur, dem Editor-Gerüst voraus. **Hilfe:** wer die Infobox
  füllt, erst nach dem Hinweis auf den Klick-Weg · Wert im Datenblatt
  gegen Anzeige im Panel (TextMeshPro als Feldtyp, Sprite fürs
  Kennzeichen) · `ShowDefaultInfo` schrieb Claude auf Zuruf · der
  Aufbau der Infobox kam auf Zuruf aus einem Werkzeug. **Fehlerbild:**
  Zuweisungsrichtung vertauscht (die Default-Felder geleert statt die
  Anzeige gefüllt) · `ToString` auf Texten · Objektnamen anders
  geschrieben als angesagt (`valueRole`).
- 2026-12-30 · Pathmakers TD, Monsterbild und Sende-Panel Etappe 5 —
  **Selbst:** nachgefragt, warum das Feld ein `Image` ist und kein
  `Sprite` · die Bild-Zeile in `Setup` allein aus dem TODO · im
  Entwurf den Schalter am Button als Mittel genannt · Karten-Liste
  samt `using` und die `Add`-Zeile ohne Korrektur · `foreach` über
  die Karten allein · `HandleRowChanged` mit frühem `return` allein ·
  von sich aus nach dem Abmelden gefragt und `OnDestroy` angelegt,
  bevor es dran war, die Abmelde-Zeile richtig angesagt · auf die
  Denkfrage zum Startzustand selbst `RefreshCards` genannt.
  **Hilfe:** `interactable` war unbekannt, die Zeile kam mit Ansage ·
  dass `RowChanged` schon existiert und nichts Neues gebaut werden
  muss („mir fehlt doch eine Action") · Auslöser im Entwurf beim
  Button statt beim Brett gesucht. **Fehlerbild:** Vergleich im
  Entwurf andersherum und Income statt Gold genannt · Anmeldung mit
  Klammern hinter dem Methodennamen · Unterstrich und Semikolon
  vergessen · einmal ohne Speichern gemeldet.
- 2026-12-30 · Pathmakers TD, Sende-Panel Etappe 6 (Vorrat) —
  **Selbst:** Grundidee im Entwurf: Typen-Zahl abfragen und je Typ
  einen Vorrat anlegen · die Form der Platz-Rechnung richtig getippt ·
  zwei Namen selbst beanstandet (`GetIndex`, `TryTake`) und bessere
  verlangt · gefragt, ob für den Vorrat ein eigener RPC nötig ist ·
  Komponente angehängt und ihre Felder ohne Ansage gefüllt · die
  Vorrats-Schranke im `MonsterSpawner` nach der Gold-Schranke gebaut ·
  Felder in Spawner, Karte und Panel ohne Korrektur · Text-Zeile der
  Karte allein · die zweite An- und Abmeldung als Paar allein ·
  Design-Einwand: bei leerem Vorrat nicht ausgrauen · gefragt, ob die
  Panels später ein gemeinsames Prefab bekommen. **Hilfe:** die vier
  Logik-Blöcke von `SendStockBoard` schrieb Claude auf Zuruf, danach
  Block für Block durchgegangen · Fachnummer gegen Inhalt des Fachs
  (`_stock[index]`) brauchte mehrere Anläufe · der Umbau von `foreach`
  zu `for` kam mit Ansage · dass `_ownRigId` schon vorliegt und `i`
  die Typ-Nummer ist. **Fehlerbild:** mit `_stock.Count` statt der
  Typen-Zahl malgenommen · Preis statt Typ-Nummer an `TryTakeFromStock`
  gegeben · Rückgabewert von `GetStock` nicht aufgefangen · Komponente
  zuerst am falschen Objekt angehängt.
- 2026-12-30 · Pathmakers TD, Design-Runde Mine, Panels, HUD, Kamera —
  **Selbst:** Ereignis bei Ankunft statt Timer verlangt, gegen den
  ersten Entwurf · Maximum 6 und die Warteschlange als Antwort auf
  überlappende Arbeiter · „beladen aus der Mine" als Lösung für den
  Startpunkt · Auswählen plus Train-Knopf selbst gefunden, nachdem
  drei Vorschläge durchfielen · Mine-Slot in der Leiste statt
  Plus-Knopf im HUD · volle Füllung gegen Claudes Empfehlung gewählt
  und begründet · Kamera-Fahrt als eigener Entwurf, drei falsche
  Zeichnungen korrigiert, bis die Kurve stimmte · gemeinsame
  Basis-Prefabs für alle Panels von sich aus genannt. **Hilfe:** die
  Uhr am Host und der Zustand als Enum kamen von Claude · der
  Vergleich der 137,5 h gegen den Plan (Gesamtzahl statt Stand bis
  zur Alpha).
- 2026-12-31 · Pathmakers TD, Panel-Basis — **Selbst:** alle Skripte auf
  dem HUD-Root und ein fertiges HUD-Prefab als eigenen Entwurf
  begründet · die holprige Benennung beanstandet und eine
  Namensrunde verlangt · auf zwei Turm-Panels hingewiesen · `Show` in
  einem Zug samt Rumpf getippt und den gleichen Aufbau wie beim
  Konstruktor erkannt · `SendPanel` auf `DetailsView` umgestellt und
  `ValueRow` geschaltet, beides ohne Korrektur · Abschalten statt
  Umfärben selbst vorgeschlagen · `NeueHUD` als überflüssig erkannt ·
  `Details` nach dem Fehlgriff selbst im Prefab gestreckt. **Hilfe:**
  der Zweck von `DetailsView` wurde erst mit Zeichnung und beim Bauen
  klar („Ich muss das bauen, damit ich das verstehe") · die
  Reihenfolge beim Gewinnen des Basis-Prefabs kam von Claude.
  **Fehlerbild:** `Details` in der Szene statt im Prefab gestreckt ·
  alte Felder löschen wollen, bevor die Methoden umgestellt waren.
- 2026-12-31 · Pathmakers TD, Umbau vor der Mine — **Selbst:** das
  Strukturproblem von sich aus benannt und die Prüfung verlangt · die
  Zeit je Arbeiter als nötigen Wert gefunden · `OwnRigId` als Property
  vorgeschlagen · `TryGetActiveRigId` mit `out` nach TODOs richtig
  getippt (nur eine Klammer fehlte) · sechs Klassen umgestellt, das
  `!` vor `IsOwnRig` jedes Mal richtig. **Hilfe:** Umlauf-Rechnung mit
  Modulo erst mit Grafik und Vorrechnen („wird mir gerade zu
  kompliziert") · wessen Nummer in `IsOwnRig` gehört · Unterschied
  `private set` und nur `get` · Expression Body.
  **Fehlerbild:** im `SendPanel` blieb eine Stelle am alten Feld, das
  dann still 0 war · einzelne Dateien nicht gespeichert.
- 2026-12-31 · Pathmakers TD, Host-Anfragen und Mine — **Selbst:** die
  letzten vier Anfragen nach dem Muster umgestellt, zuletzt beide `!`
  auf Anhieb · `senderClientId` und `senderRigId` vorgeschlagen und den
  `out`-Wert richtig gedeutet · beim ersten Kauf und beim dritten
  Umbau selbst gespürt, dass etwas nicht stimmt · neues Board,
  Autorität des Hosts und „angezeigt wird lokal" selbst hergeleitet ·
  `AddMiner` ohne Korrektur · Schleife der `MineClock` und zwei der drei
  Abschnitte im `MinerView` richtig · `Miner` statt Worker und klarere
  Namen im `Rig` verlangt · nach Kind-Objekten am `GameNetwork` und
  nach dem Upgrade-Fall der Schleife gefragt · `CreateFigure` in
  eigenen Worten durchgegangen. **Hilfe:** Rückweg
  (`secondsInTrip - _walkSeconds`), die Grenzen in `GetCarryLoad` und
  die Schleife im `MinerSpawner` wurden am Ende vorgesagt; mehrmals
  „ich blicke nichts mehr" oder Faden verloren, einmal nach zwei
  Fehlern in einer Erklärung.
  **Fehlerbild:** `!` vor `Try…` zweimal vergessen · `OwnRigId` in einer
  Host-Anfrage · Schleifen- und Listengrenzen (`<` gegen `<=`, `>`
  gegen `>=`, Start bei 0 statt bei `Count`) · in eine leere Liste mit
  Index geschrieben statt mit `Add`.
- 2026-12-31 · Pathmakers TD, Miner kaufen — **Selbst:** „wie viele noch
  gebaut werden und wann der nächste fertig ist" aus der Tabelle
  hergeleitet · die ganze Kauf-Anfrage ohne Korrektur getippt, alle
  drei `!` richtig · den Preis im Messenger als falsch platziert
  erkannt und die Definition als Muster genannt · nach dem Unterschied
  von Kaufen und Einreihen gefragt. **Hilfe:** was `mineRow` ist, und
  die Zeilen in `QueueMiner`, `FinishMiner` und `MineClock` einzeln
  mit dem Sprach-Assistenten erarbeitet („das ist so schwer").
  **Fehlerbild:** alte Zeit statt der Uhr als Startpunkt genommen
  (`=` und `+=` bei Zeitpunkten).
- 2026-12-31 · Pathmakers TD, Traglast-Upgrade — **Selbst:** die
  Preis-Formel ohne Hilfe geschrieben · die Upgrade-Anfrage mit fünf
  TODOs ohne Korrektur · erkannt, dass `TryGetRow` den Platz schon
  herausgibt. Eigene Einschätzung: verstehe langsam besser, wo was
  steht. **Hilfe:** Zurückschreiben der Zeile, erst `Add`, dann
  `rigId` statt `index`. **Fehlerbild:** `rigId` und Listenplatz.
- 2026-12-31 · Pathmakers TD, Kachel-Kauf und Sende-Vorrat —
  **Selbst:** im eigenen Spieltest gemerkt, dass sich der Vorrat
  ungleich nachfüllt, und die Ursache richtig benannt (Uhr läuft bei
  vollem Vorrat weiter) · nach dem Literal 1 bei `AddTiles` gefragt
  und selbst begründet, warum es bleibt · die Nachfüll-Logik ohne
  Korrektur. **Hilfe:** beim Nachfüllen Zeile für Zeile mit dem
  Sprach-Assistenten. **Fehlerbild:** `TryPayTiles` statt
  `TryPayDiamonds` · `!` vor `Try…` einmal vergessen · Dauer
  (`_refillSeconds`) und Zeitpunkt (`_nextRefillTimes`) verwechselt.
- 2026-12-31 · Standort-Runde auf eigenen Wunsch („Fakten, kein
  Zusprechen") — Eigene Einschätzung Isor: versteht mehr, wo was
  hingehört, und fühlt sich beim Coden sicherer, seit Step für Step
  gearbeitet wird. Schwer bleibt nach eigener Aussage die reine
  Zahlen-Logik (`rigId`, Formeln), dafür braucht er Bilder. Eine
  Methode ohne TODOs hat er abgelehnt, die Arbeitsweise bleibt.
- 2026-12-31 · Pathmakers TD, Minen-Panel — **Selbst:** Kachel-Karte
  und Traglast-Karte richtig, die Rechnung für den Ladebalken nach
  Tabelle auf Anhieb · die Wert-Zuordnung mündlich richtig · Einwände
  zum Aufbau: gleiche Karten wie beim Senden, Zahlen gehören in die
  Infobox, beim Drüberfahren nur der betroffene Wert · das Flackern in
  den Lücken gefunden und die Ursache benannt. **Hilfe:** wo welcher
  Wert herkommt (fünf Klassen), erst mit einer Übersicht klar; Zeilen
  der Karten mit dem Sprach-Assistenten. **Fehlerbild:**
  `TryPayDiamonds` als Frage nehmen wollen (es bezahlt) · beim Miner
  zuerst `!` und `else` vergessen, danach die Kachel-Zeile kopiert ·
  `_tileValue` statt `_tileCard`.
- 2026-12-31 · Pathmakers TD, Leiste schaltet um — **Selbst:** das
  doppelte Klicken gefunden und auf den Blocker vom 30.12.
  zurückgeführt · Vererbung an `IsOpen` erkannt („weil ich ein Erbe
  bin, habe ich Zugriff") · Event-Anmeldung mit `+=` in eigenen Worten
  richtig erklärt. **Hilfe:** Umschalter Zeile für Zeile mit dem
  Sprach-Assistenten; zwei TODOs auf einmal waren zu viel. **Fehlerbild:**
  `?.` andersherum gedeutet (führt auch bei null aus) · die letzte Zeile
  `OpenForMine();` fehlte in der Datei.
- 2027-01-01 · Pathmakers TD, Klick auf Gebäude — **Selbst:** Block für
  die Mine nach dem Vorbild geschrieben · gefragt, warum zwei gleiche
  Gebäude verschieden gelöst sind (Nummer gegen `Rig`), und die
  Vereinheitlichung durchgesetzt · Name `MineBuilding` passend zu
  `SendBuilding` · Methodenüberladung bekannt. **Hilfe:** woher das
  `Rig` kommt. **Fehlerbild:** Kopier-Rest `_sendPanel` im Minen-Block,
  selbst bemerkt und behoben.
- 2027-01-01 · Pathmakers TD, HUD oben rechts — **Selbst:**
  `IncomeClock` nach kurzem Blick in die `GameClock` selbst
  geschrieben, samt Fortschritts-Rechnung · gesehen, dass das Income
  nicht an den Runden hängt, und die eigene Klasse durchgesetzt ·
  `ResourcePanel` ohne Korrektur am Ablauf (zwei Boards, ein Handler,
  An- und Abmelden) · erkannt, dass das Panel kein Netz-Objekt ist und
  deshalb die Uhr nach `IsSpawned` gefragt wird · selbst nach der Last
  im `Update` und nach dem Canvas-Neuaufbau gefragt. **Hilfe:** Cast
  vor dem `Clamp` · `GetReadyMinerCount` Methode für Methode, nachdem
  mehrere Erklärungen gleichzeitig verwirrt hatten. **Fehlerbild:**
  nächsten Zeitpunkt nicht weitergestellt · ausgerechneten Wert nicht
  zurückgegeben (`return 0f`) · Methode ruft sich selbst auf ·
  Bedingung verkehrt herum (`!= 0` statt `== 0`) · Liste einzelner
  Miner und Zeile je Spieler verwechselt, Ursache waren die Namen.
- 2027-01-01 · Pathmakers TD, HUD unten, oben links, oben Mitte —
  **Selbst:** Slot4 und Slot5 in den Input-Actions angelegt, ohne
  Auftrag · Tasten sauber in die Leiste umgezogen · Aufteilung in
  eigenen Worten beschrieben (Controller baut, Leiste schaltet) ·
  Leucht-Zeilen nach Muster auf Anhieb · gefragt, warum `IsOpen` static
  geht und was bei mehreren Panels passiert, und selbst erkannt, dass
  nichts ein zweites Panel verhindert · `GetColumnHealth` nach
  Schritt-für-Schritt-Ansage richtig · feste Texte als Inspector-Felder
  verlangt. **Hilfe:** Rückgabewert von `CloseCurrent()` als Frage
  nutzen · wie man über die Typ-Nummer an die Definition kommt ·
  `GetColumnHealth` für den Rest einer Kolonne. **Fehlerbild:**
  `!` beim Wechsel von `!=` auf `IsOwnRig` verloren (auf Claudes Tipp
  hin) · `RefreshLives()` nach dem Anmelden vergessen · geänderte Row
  nicht zurückgeschrieben · `rigId` statt Listenplatz, wie am
  2026-12-31 · Sender statt Ziel · ganzes Leben statt Differenz
  abgezogen.
- 2027-01-01 · Pathmakers TD, Kachel-Sperre — **Selbst:** beim Testen
  die fehlende Regel bemerkt, an deren Entscheidung er sich erinnerte ·
  beide Host-Abfragen, Vorschau, Abriss und grauen Slot nach Ansage
  richtig · zum Zurücksetzen der Slot-Farbe gefragt und die Antwort
  („passiert im nächsten Frame") selbst gefunden. **Hilfe:** Gerüst und
  Reihenfolge der Stellen. **Fehlerbild:** Antwort von `IsCleared`
  abgefragt, aber nicht zurückgegeben (`return false` blieb stehen), wie
  am selben Tag bei `return 0f`.
- 2027-01-02 · Pathmakers TD, Turm-Katalog, Spawner und Messenger —
  **Selbst:** den `TowerSpawner` als eigene Klasse vorgeschlagen und
  dass Türme aufs Rig des Spielers gehören · „Picture" statt „Icon" als
  treffenderen Namen gewählt · `GetDefinition` mit Katalog-Grenzen
  geschrieben · vier von fünf Messenger-Stellen auf Anhieb richtig,
  darunter die Rückerstattung über Rig, Turm und Steckbrief · beim
  letzten TODO selbst gespürt, dass etwas nicht stimmt · fehlende
  Klammer selbst bemerkt · Namen über den Türmen als Platzhalter
  vorgeschlagen und den Weg über den Steckbrief gleich mitgedacht.
  **Hilfe:** Parent beim `Instantiate` (neu, erst am eigenen Code
  verstanden) · wie man über den Katalog an den Villager kommt · dass
  ein Announce-Rpc schon auf jedem PC läuft und nur noch den Spawner
  ruft. **Fehlerbild:** Grenze `<= 0` schloss Nummer 0 aus, obere Grenze
  fehlte · Dictionary ohne `new` · `Destroy` auf die Komponente statt
  aufs `gameObject` · Null-Prüfung und Grid-Zelle vergessen · aus einer
  Nachricht an alle heraus wieder Nachrichten verschickt.
- 2027-01-02 · Pathmakers TD, Türme ausbilden, Stufen, Verkaufen —
  **Selbst:** Tabelle statt Formel entschieden und begründet · das
  TryGet-Muster vorgeschlagen und gemerkt, dass `GetRig` dasselbe
  Problem hat · den Fall „Stufe gibt es nicht" in `SetLevel` erkannt ·
  schlechte Namen (`Level` für die Werte) bemängelt · viele Ifs in der
  Ansage an alle als Geruch erkannt · drei vergessene Ausrufezeichen
  selbst gefunden · in der Rückerstattung den Villager-Vergleich auf
  Anhieb richtig. **Hilfe:** wo geprüft wird und wo nur ausgeführt ·
  die Zählschleife in `GetTotalCost` in zwei Schritten. **Fehlerbild:**
  Bedingung der for-Schleife als „bis" statt „solange" gelesen und beim
  Index der letzten Zeile gestartet · obere Grenze · `!` vor TryGet
  vergessen · Antwort von `TryPayGold` nicht abgefragt · Feld vor der
  Prüfung überschrieben.
- 2027-01-02 · Pathmakers TD, Turm-Panel und Turm-Befunde —
  **Selbst:** Karte und Panel-Methoden nach Vorbild weitgehend auf
  Anhieb richtig, samt Wächter für „nichts ausgewählt" · bei TODO 9 und
  12 selbst gemerkt, dass etwas nicht stimmt · Skill-Slots als
  Kombination aus Angriff und Effekt entworfen · Text in ein
  Inspektor-Feld gelegt und das gegen Claude verteidigt · erkannt, dass
  das vorderste Ziel den Slow von selbst verteilt · Testrunden mit
  klaren Befunden. **Hilfe:** Bool direkt zuweisen statt `if` · die
  nächste Stufe über `CurrentLevel + 1` · Prozent aus dem Multiplikator.
  **Fehlerbild:** `1 - x` und `x - 1` verwechselt, drei Anläufe · `!` vor
  TryGet noch zweimal vergessen, auf Nachfrage sofort erkannt ·
  `ToString` auf das Objekt statt auf die Zahl · Ergebnis gebaut, aber
  nicht zurückgegeben · angeklickte Karte mit dem stehenden Turm
  verwechselt. Die letzten Stellen gab Isor müde an Claude ab.
- 2027-01-02 · Pathmakers TD, Monster-Werte, Prefabs, Katalog und
  Messenger — **Selbst:** Regel fürs Einkommen hergeleitet (fürs gleiche
  Gold bringt jede Stufe etwas mehr) · je Monster ein Prefab und je
  Datenblatt-Art ein Ordner vorgeschlagen · gemerkt, dass der Umbau wie
  bei den Türmen noch fehlt · Prefab aus dem Datenblatt geholt, alle
  vier TODOs richtig · 14 von 15 TODOs des Umbaus am Stück, Umzug der
  Anfrage in den `MonsterNetMessenger` auf Anhieb richtig · fehlende
  Ausrufezeichen und das fehlende Katalog-Feld im `Monster` selbst
  benannt. **Hilfe:** Prefab Variants (neu) · wozu `AddToSendPool` da
  ist · TODO 15 und die Korrekturen schrieb Claude auf Zuruf.
  **Fehlerbild:** Grenzen in `TryGetDefinition` umgedreht und mit „oder"
  verbunden · Platz in der Liste statt der Typ-Nummer übergeben · `!`
  vor TryGet dreimal vergessen · `return` in der Schleife statt
  `continue`.
