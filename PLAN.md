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

*(überschrieben 2026-11-21 beim `/harness:ende` der Refactor-Session.
Block 1 · Weg-Datenkern ist abgeschlossen; Protokoll, Rundenregeln
und Fragerunde in `Projekte/Pathmakers_TD/REFACTOR_LOG.md`. Die
Build-Marke ist geklärt: V 0.0.005 übernimmt der Abgabe-Build.)*

**Refactor-Runde, Block 2 · Netz & Match (2 von 8):**
1. Isors Lesedurchgang von **PathGridNet**, danach MatchSetup und
   PlayerSpawner. Wartende Posten: Rename-Kandidat BuildGridNet,
   rigId/gameId/„rig" vereinheitlichen (ROADMAP → P-R), Netz-Kontext
   (Host/Client + Game-Id) als GameLog-Info-Zeile am MatchSetup.
2. **Zeitlage beim Start entscheiden:** Blöcke 2–8 geschätzt
   18–24 h bei ~20–22 h Budget bis Mo/Di 24./25.11. (Schätztabelle
   im Chat vom 21.11.) — falls gekürzt wird: Kapsel-Anzahl statt
   Schnittstelle, Blöcke 4 und 8 nur Durchsicht.
3. Danach Abgabe-Fabrik (Playtests, Erkenntnis-PDF, G2-Nachzug,
   Pitch-Slides, Build V 0.0.005) — Abgabe Fr 27.11.

---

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

