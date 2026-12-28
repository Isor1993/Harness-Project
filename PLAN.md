# PLAN.md — Arbeitsplan

Ownership: Was in den nächsten ein bis drei Wochen dran ist,
schichtübergreifend — und der Auftrag an die nächste Session. Was
irgendwann kommt, steht in der ROADMAP der jeweiligen Schicht; was
passiert ist, im LOG.
Format: `### <Zeitraum oder Baustein>` mit Aufzählungspunkten, je Punkt
ein Satz. Erledigtes wird abgehakt, nicht gelöscht. Der Abschnitt „Für
die nächste Session" steht oben und hat sein eigenes Format.

**Höchstens ~100 Zeilen.** Ist ein Zeitraum durch, wandert er als
Ereignis ins LOG, erledigte Punkte werden in der ROADMAP abgehakt, und
diese Datei wird **geleert** — nicht archiviert. Die Geschichte steht
im LOG.

---

## Für die nächste Session

Steht **oben**, weil es das Erste ist, was zählt. Wird bei jedem
`/harness:ende` **überschrieben**, nie ergänzt — „gerade nichts offen"
ist ein gültiger Inhalt. Höchstens fünf Zeilen; Ausführliches steht in
der Datei, auf die hier verwiesen wird.

*(überschrieben 2026-12-28 — Pathmakers TD: Schritt 3 begonnen, der
MatchReferee erkennt die Null und rechnet den Platz aus.)*

**Typ Development · Modell Opus · Aufwand hoch** (Isor darf auf Fable
starten). Pathmakers TD, Schritt 3 weiter: im `MatchReferee` Platz und
Runde je Feld speichern, dann Schwelle und Partie-Zustand. Vor dem
Feld-Abbau entscheidet Isor: Rig-Objekt (B3), Verbindungsverlust.
Stand: `Projekte/Pathmakers_TD/ROADMAP.md` → Stand 2026-12-28. Offen vom
Ende: Tafel „Status · Pathmakers TD" nachziehen; Knowledge-Seite
schreiben (Isors Ja vom 28.12.: Ereignis-Kette von der Liste bis zum
Zuhörer, dazu „ableiten statt doppelt speichern" an `CountSeats`).

---

### Alpha Pathmakers TD — 19.12. bis 08.01.

Richtung, kein fester Tagesplan (Isor, 2026-12-19): Was an den Tagen
wirklich passiert, zeigt sich; Ziel ist, schneller zu sein als der Plan.
Reihenfolge von Isor, Tage als Orientierung. Termine:
`Uni/Semester_3/STUNDENPLAN.md`, Zuschnitt:
`Projekte/Pathmakers_TD/ROADMAP.md` → M3.

- [ ] Türme und Monster fertig: Turm-System samt Spielgefühl (~23.12.).
- [ ] Sieg und Niederlage (~27./28.12.).
- [ ] Mine mit pendelnden Arbeitern (~29./30.12.).
- [ ] UI, dann Assets und Audio nach und nach (ab ~02.01.).
- [ ] Vier-Spieler-Test und Build an die Tester (~03.01.).
- [ ] Fehler, GDD-Update, Präsentation; fertig ~Mi 06.01.
- Ohne Projektarbeit gedacht: 24.–26.12. (Stream), 31.12. und 01.01.

### Die Testphase läuft — seit 2026-08-27

Sie hat auf Isors Zuruf begonnen, wie es seit dem 2026-08-23 vorgesehen
war (`Kern/DECISIONS.md`). Ab jetzt gilt: **Der Harness wird benutzt,
nicht gebaut.** Claude schlägt von sich aus keine Umbauten mehr vor.

Was im Betrieb nicht trägt, wird als Störung notiert
(`Kern/STOERUNGEN.md`) und über die Doku-Pflicht zu einem ROADMAP-Punkt —
nicht sofort behoben. Ein Befund ist ein Zustand, kein Auftrag.

- [x] **Phase 0 · Netz-Prüfstand** — **erledigt am 2026-08-28**, in fünf
      Tagen statt zwei Wochen. Der Vergleichstest ist bestanden (AMD gegen
      Intel, identische Prüfsummen), die Zeitrechnung des Semesters bleibt
      also wie geplant. Zusätzlich belegt: Relay trägt über zwei Netze,
      getestet bis auf die Philippinen.
- [ ] **Der Datenbaum wartet** (`IsorBackup/ROADMAP.md`, vier Punkte).
      **Kein Termin** — bewusst hinter Phase 0 gestellt, weil nur der
      Prototyp einen Semestertermin hat (Isor, 2026-08-27). Er bleibt
      die geplante Belastungsprobe des Harness im Betrieb.
- [x] **Abgabe-Struktur anlegen**, sobald die Semester-Aufgaben da sind
      (`Uni/ROADMAP.md`) — der Punkt, an dem im zweiten Semester Zeit
      verloren ging. Die Aufgaben sind seit dem 2026-09-07 bestätigt.
      **Erledigt am 2026-09-08** — Beleg: `Uni/ROADMAP.md` →
      „Abgabe-Struktur beim Semesterstart kopieren".

