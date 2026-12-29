# ASSET_KATALOG.md — Was in der Asset-Library steckt

Ownership: Nur das Verzeichnis der wiederverwendbaren Fremd-, KI- und
Eigen-Assets — was es gibt, wie es aussieht, was man damit darf und wo es
schon steckt. Die Dateien liegen im Datenbaum (`Kern/PFADE.md` →
`DATENBAUM`, dort `03_AssetLibrary\`). Regeln zum Ablegen und die Kürzel
stehen in `RULES.md` dieser Schicht, Lizenz-Einzelheiten in der
`_Quelle.txt` des Pakets, das Register eines einzelnen Spiels in dessen
`ASSETS.md`.
Format: eine Zeile je Paket, nach Art gruppiert. „Steckt in" nennt nur
belegte Verwendungen; ein Strich heißt: keine bekannt.

Gesucht wird hier zuerst, geladen erst danach.

## 3D-Figuren — `3D_Figuren\`

| Paket | Inhalt | Stil | Lizenz | Steckt in |
|---|---|---|---|---|
| `Quaternius_UltimateMonsters` | 50 animierte Monster: Zweibeiner, Blobs, Flieger | Low Poly, freundlich, flache Farben | CC0 | Pathmakers-TD-KI (16 Monster) |

## 3D-Umgebung — `3D_Umgebung\`

| Paket | Inhalt | Stil | Lizenz | Steckt in |
|---|---|---|---|---|
| `NaturePack` (Quaternius) | 63 Bäume, Büsche, Blumen | stylized, weiche Formen | CC0 | Isor's Tower |
| `Kenney_TowerDefenseKit` | 160 Teile: Türme, Waffen, Wege, Landschaft | sehr schlicht, kantig | CC0 | Pathmakers-TD-KI (Platzhalter, seit 2026-12-29 abgelöst) |

## Texturen — `Texturen\`

| Paket | Inhalt | Stil | Lizenz | Steckt in |
|---|---|---|---|---|
| `Boden_Gras_02_SONDER` | Gras, 2K, kachelbar | stylized, gemalt | frei nutzbar, Weitergabe der Datei eingeschränkt | Pathmakers TD |
| `Boden_Waldboden` | Waldboden mit Zweigen und Nadeln, 2K | realistisch | CC0 | Isor's Tower |
| `Holz_Planken_01` | Holzplanken, 1K | realistisch | CC0 | Model Viewer |
| `Stein_Sandstein_01` | Sandsteinblöcke, 1K | realistisch | CC0 | Model Viewer, Pathmakers TD |
| `Moon` | Mondoberfläche | realistisch | CC0 | Isor's Tower |
| `Himmel_Cloudy_SBS` | bewölkter Himmel als Cubemap | gemalt | CC0 | Model Viewer |

Früher geladene, bewusst nicht gelagerte Texturen mit Link:
`Texturen\_Nachladen.md`.

## Effekte — `Effekte\`

| Paket | Inhalt | Stil | Lizenz | Steckt in |
|---|---|---|---|---|
| `TorchParticle_KI` | zwei Flammen-Partikel | weich | KI-erzeugt, in Abgaben kennzeichnen | Isor's Tower |

## Audio — `Audio\`

Elf Pakete, rund 210 sortierte Klänge: Schritte, Kampf, Kreaturen, Türen,
Feuer, Gegenstände, Musik, Oberfläche. Alles CC0 bis auf
`BlenderFoundation_YoFrankieAmbience_CC-BY`. Einzelheiten und Empfehlungen
je Zweck führt `Audio\_Katalog.md` am Ort.

## Eigene — `Eigene\`

| Was | Inhalt | Steckt in |
|---|---|---|
| `Art\Grass` | Gras-Büschel in mehreren Größen und LOD-Stufen | Isor's Tower |
| `Shader\` | Gras, Mond, Sand als `.shadergraph` | Isor's Tower; Sand offen (`ROADMAP.md` dieser Schicht) |

## Unity Asset Store — nur im Konto, nicht in der Library

Lizenz bei allen: Asset-Store-Lizenz (`_STORE`), also im Spiel erlaubt, die
Dateien selbst nicht weitergeben. Neu laden über den Package Manager.

| Paket | Inhalt | Stil | Größe | Steckt in |
|---|---|---|---|---|
| KayKit – Adventurers Character Pack (Kay Lousberg) | Abenteurer-Figuren mit Waffen und Animationen | Low Poly, cozy, große Köpfe | 34 MB | Pathmakers-TD-KI (Türme, Arbeiter, Spielfigur) |
| Low-Poly Medieval Fantasy Heroes – Basic Pack (Polysplit Games) | mittelalterliche Helden | Low Poly | 40 MB | — (für Pathmakers-TD-KI geprüft, KayKit gewählt) |
| ToonScapes Spring Isles (SICS Games) | Frühlings-Inseln: Bäume, Felsen, Wasser, Bauten | stylized, Anime-Richtung | 1,3 GB | Pathmakers-TD-KI (Wald, Fluss, Hütte) |
| Cute Pet (Suriyun) | kleine Tiere mit Animationen | niedlich | 68 MB | Isor's Tower |
| Terrain Sample Asset Pack (Unity) | Boden-Texturen und Pinsel für Terrains | realistisch | 1,6 GB | — |
