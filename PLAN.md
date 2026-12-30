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

*(überschrieben 2026-12-30, nachts — Pathmakers TD: Design-Runde zu
Mine, Panels, HUD und Kamera ist durch, gebaut wurde nichts.)*

**Typ Development · Lernmodus, Isor tippt · Modell Opus · Aufwand
hoch** (Isor darf auf Fable starten). Pathmakers TD, Bautag: zuerst
die Basis-Prefabs aus dem Sende-Panel, dann die Mine. Reihenfolge,
Nachlese-Liste und Schätzung: `Projekte/Pathmakers_TD/ROADMAP.md` →
P-A1; Entwürfe: DECISIONS vom 2026-12-30. In Unity je Nachricht ein
Klick (`Kern/STOERUNGEN.md`).

---

### Alpha Pathmakers TD — 19.12. bis 08.01.

Richtung, kein fester Tagesplan (Isor, 2026-12-19): Was an den Tagen
wirklich passiert, zeigt sich; Ziel ist, schneller zu sein als der Plan.
Reihenfolge von Isor, Tage als Orientierung. Termine:
`Uni/Semester_3/STUNDENPLAN.md`, Zuschnitt:
`Projekte/Pathmakers_TD/ROADMAP.md` → M3.

- [ ] Türme und Monster fertig: Turm-System samt Spielgefühl (~23.12.).
- [ ] Sieg und Niederlage (~27./28.12.).
- [ ] Mine mit pendelnden Arbeitern (~29./30.12.) — Design fertig am
      30.12., Bau ab dem 31.12.
- [ ] UI, dann Assets und Audio nach und nach (ab ~02.01.) — Design
      für Panels, HUD und Kamera fertig am 30.12.; Audio in der Alpha
      nur als Code-Anschluss.
- [ ] Vier-Spieler-Test und Build an die Tester (~03.01.) — nach der
      Schätzung vom 30.12. eher 05. oder 06.01.
- [ ] Fehler, GDD-Update, Präsentation; fertig ~Mi 06.01.
- [ ] Steam-Anmeldung in eigener Session, voraussichtlich 01.01.
- Ohne Projektarbeit gedacht: 24.–26.12. (Stream). Der 31.12. und der
  01.01. sind seit dem 30.12. Bautage (Isor).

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

