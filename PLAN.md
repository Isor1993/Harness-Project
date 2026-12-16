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

*(überschrieben 2026-12-15 — GDD-Design-Session: neun Abbildungen
gebaut und eingebaut, Türme auf Krieger/Magier/Druide/Archer
umgestellt; Doku in ROADMAP Pathmakers → G2, drei DECISIONS-Einträge
und `GDD.md` → „Entwurf" vom 2026-12-15:)*

**G2-Final heute fertig — Abgabe Mi 16.12. abends** (ROADMAP
Pathmakers → G2, Stand 2026-12-15): Türme-Kapitel gegenlesen (Isor),
dann die Turm-Panels-Abbildung einbauen (abgenommen, liegt im
Datenbaum) · vier Bild-Entwürfe beurteilen (Spielfeld, Steuerung,
HUD, Normal-gegen-Boss — in
`…\Arbeitsdateien\Bildquellen\Entwurf_2026-12-15\`) und die
restlichen Kapitel-Runden fahren (Wellen und Gegner · Welt-Struktur ·
Steuerung samt Queue-Frage · UI) · .docx-Neubau (räumt das „ddie" ab)
samt Isors Word-Finish und PDF-Export · danach die Präsentation im
selben Stil. **Danach Slow fertigbauen, Stationen 5–7** (ROADMAP
Pathmakers → P-R; Drei-Minuten-Abruf am Start). Liegen geblieben:
Glossar-Gegenlesen (danach `--glossar-ok`) · Code-Lageplan-Artifact
(MatchSnapshot, EndSceneController, IngameMenuPanelUI; dazu der
StatusEffect-Unterbau) · Pfad-Fund `ARTIFACT_INDEX.md:971` sichten ·
Hook-Ausfall (jetzt **fünfter** Fall) und Einlese-Kosten — beide als
Kern-ROADMAP-Punkte verankert.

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

