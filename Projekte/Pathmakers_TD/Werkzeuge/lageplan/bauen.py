"""Baut index.html neu.

    python bauen.py "<Pfad zu Assets/Scripts>"

Bricht ab, wenn ein Skript kein System hat oder eine gezeichnete Linie nicht mehr im Code steht.
Warnt, wenn zwei gezeichnete Klassen sich im Code neu aufrufen und das Bild es nicht zeigt.
"""
import hashlib
import html
import json
import multiprocessing as mp
import os
import re
import sys
import time

import karte
import zeichnen
from scan import Scan

HIER = os.path.dirname(os.path.abspath(__file__))
STATUS = 'https://claude.ai/artifact/5JZCpkKe2MVnCC9R2ScuvJ'
MODI = {
    'w': dict(w=1350, c=17, r=15, f=15, l=15, maxw=300, lx=50, kopf=50, spalten=5, umbr=25),
    'm': dict(w=720, c=16, r=14.5, f=14.5, l=14.5, maxw=270, lx=24, kopf=50, spalten=3, umbr=19),
    'p': dict(w=360, c=16, r=15, f=15, l=15, maxw=340, lx=14, kopf=10, spalten=2, umbr=15),
}
LANGE_ZEILEN = {'mine': 23, 'senden': 23, 'figur': 23}   # mittlere Fassung: Beschriftung hier spaeter umbrechen
KURZ = dict(leben='Leben', sitze='Felder', figur='Figur', menue='Menü', fenster='Fenster')
ART = dict(a='aendert', l='liest', e='meldet', v='erbt')
e = lambda s: html.escape(str(s), quote=True)


class Fehler(Exception):
    pass


# ------------------------------------------------------------------ Text messen
_SCHMAL = {c: .24 for c in "ijlI.,:;|'!"}
_SCHMAL.update({c: .33 for c in 'frt()-·J '})
_SCHMAL.update({c: .9 for c in 'mwMW→…%'})
_SCHMAL.update({c: .68 for c in 'ABCDGHKNOPQRUVXYÄÖÜ'})


def breit(s, px, mono=False, fett=False):
    """Breite in px, lieber etwas zu gross (Handys haben andere Schriften)."""
    if mono:
        return len(s) * px * .605
    return sum(_SCHMAL.get(c, .565) for c in s) * px * (1.05 if fett else 1)


def hoecker(s, grenze):
    """ReportMonstersReleased() -> ['ReportMonsters', 'Released()'], wenn es laenger als grenze ist."""
    if len(s) <= grenze:
        return [s]
    teile = re.findall(r'[A-Z_]?[a-z0-9]+(?:\(\))?|[A-Z]+(?![a-z])(?:\(\))?|_|\W+', s)
    best = None
    for i in range(1, len(teile)):
        a, b = ''.join(teile[:i]), ''.join(teile[i:])
        m = max(len(a), len(b))
        if b[:1].isalnum() and (best is None or m < best[0]):
            best = (m, [a, b])
    if not best:
        return [s]
    a, b = best[1]
    return hoecker(a, grenze) + hoecker(b, grenze) if best[0] > grenze else [a, b]


# ------------------------------------------------------------------ karte.py lesen
def lies_karte(sc):
    satz, rolle, sysn, sysvon = {}, {}, {}, {}
    for z in karte.SATZ.strip().split('\n'):
        k, r, s = [q.strip() for q in z.split('|')]
        satz[k], rolle[k] = s, r
    for z in karte.SYSTEME.strip().split('\n'):
        i, n, ks = [q.strip() for q in z.split('|')]
        sysn[i] = n
        for k in ks.split():
            if k in sysvon:
                raise Fehler(f'{k} steht in zwei Systemen: {sysvon[k]} und {i}.')
            sysvon[k] = i
    bilder, b, s = [], None, None
    for nr, z in enumerate(karte.BILDER.split('\n'), 1):
        z = z.strip()
        if not z:
            continue
        try:
            if z.startswith('=='):
                i, sy, t = [q.strip() for q in z[2:].split('|')]
                b = dict(id=i, sys=sy, titel=t, satz='', pc=[], host=[], felder={}, linien={}, schritte=[], rollen={})
                bilder.append(b)
            elif z[0] == '.':
                b['satz'] = z[1:].strip()
            elif z.startswith('PC:'):
                b['pc'] = z[3:].split()
            elif z.startswith('HOST:'):
                b['host'] = z[5:].split()
            elif z.startswith('F '):
                k, r = z[2:].split(':', 1)
                b['felder'][k.strip()] = [tuple(q.strip() for q in p.split('=', 1)) for p in r.split(';')]
            elif z.startswith('R '):
                k, r = z[2:].split(':', 1)
                b['rollen'][k.strip()] = r.strip()
            elif z.startswith('L '):
                key, r = z[2:].split(':', 1)
                a, art, c, m = r.split(None, 3)
                if art not in ART:
                    raise ValueError('Art muss a, l, e oder v sein')
                b['linien'][key.strip()] = dict(a=a, b=c, art=art, m=[q.strip() for q in m.split(',')])
            elif z.startswith('S '):
                n, t, l = [q.strip() for q in z[2:].split('|')]
                ll, nur = {}, {}
                for q in l.split():
                    q, _, teil = q.partition('@')
                    key, _, num = q.partition('=')
                    if key not in b['linien']:
                        raise ValueError(f'Linie "{key}" gibt es in diesem Bild nicht')
                    ll[key] = int(num or 0)
                    if teil:
                        nur[key] = [int(x) for x in teil.split(',')]
                        if max(nur[key]) >= len(b['linien'][key]['m']):
                            raise ValueError(f'"{key}@{teil}": so viele Methoden hat die Linie nicht')
                s = dict(n=n, t=t, l=ll, v={}, nur=nur)
                b['schritte'].append(s)
            elif z.startswith('V '):
                for q in z[2:].split(';'):
                    links, wert = q.split('=', 1)
                    k, f = links.strip().split('.')
                    if f not in dict(b['felder'].get(k, [])):
                        raise ValueError(f'{k}.{f} steht in keiner F-Zeile')
                    s['v'].setdefault(k, {})[f] = wert.strip()
            else:
                raise ValueError('Zeilenart unbekannt')
        except Fehler:
            raise
        except Exception as x:
            raise Fehler(f'karte.py, BILDER, Bild "{b and b["id"]}", Zeile {nr}: {x}\n    {z}')
    return dict(satz=satz, rolle=rolle, sysn=sysn, sysvon=sysvon, bilder=bilder)


# ------------------------------------------------------------------ gegen den Code pruefen
def pruefe(sc, K):
    fehler, warnung = [], []
    for k in sorted(sc.klassen - set(K['sysvon'])):
        fehler.append(f'Skript ohne System: {k} ({sc.datei[k]}). Bitte in karte.py bei SYSTEME und SATZ eintragen.')
    for k in sorted(set(K['sysvon']) - sc.klassen):
        fehler.append(f'Skript gibt es nicht mehr: {k}. Bitte aus karte.py nehmen.')
    for k in sorted(sc.klassen - set(K['satz'])):
        fehler.append(f'Skript ohne Satz: {k}. Bitte in karte.py bei SATZ eintragen.')
    bekannt = set()
    for z in karte.IMMER_WEG.strip().split('\n'):
        if z.strip():
            bekannt.add(tuple(re.split(r'\s*>\s*', z.strip())))
    for b in K['bilder']:
        wo = f'Bild "{b["id"]}"'
        alle = b['pc'] + b['host']
        for k in alle:
            if k not in sc.klassen:
                fehler.append(f'{wo}: Kasten {k} gibt es im Code nicht.')
        for k, ff in b['felder'].items():
            if k not in alle:
                fehler.append(f'{wo}: Felder fuer {k}, aber kein Kasten.')
            for f, _ in ff:
                if not sc.hat_feld(k, f):
                    fehler.append(f'{wo}: {k} hat kein Feld {f} mehr.')
        benutzt = set()
        for key, l in b['linien'].items():
            if l['a'] not in alle or l['b'] not in alle:
                fehler.append(f'{wo}: Linie {key} verbindet einen Kasten, der nicht im Bild steht.')
                continue
            a, c = (l['b'], l['a']) if l['art'] == 'e' else (l['a'], l['b'])
            da = sc.kanten.get((a, c), {})
            l['wo'] = []
            for m in l['m']:
                if m not in da or (l['art'] == 'e') != (da[m][1] == 'event'):
                    fehler.append(f'{wo}: Linie nicht mehr im Code: {l["a"]} -> {l["b"]}  {m}')
                else:
                    l['wo'].append(f'{sc.datei[a]}:{da[m][0]}')
            benutzt |= {(a, c)}
        for (a, c), mm in sorted(sc.kanten.items()):
            if a in alle and c in alle and (a, c) not in benutzt and any(v[1] != 'name' for v in mm.values()):
                b.setdefault('fehlt', []).append((a, c, mm))
        for s in b['schritte']:
            pass
        offen = set(b['linien']) - {k for s in b['schritte'] for k in s['l']}
        if offen:
            fehler.append(f'{wo}: Linien in keinem Schritt (am Handy unsichtbar): {", ".join(sorted(offen))}')
        bk = bekannt_datei().get(b['id'], [])
        for a, c, mm in b.get('fehlt', []):
            if f'{a}>{c}' not in bk and (a, c) not in bekannt:
                warnung.append(f'{b["id"]}: {a} ruft {c} auf ({", ".join(list(mm)[:3])}), das Bild zeigt es nicht.')
        for q in bk:
            if tuple(q.split('>')) not in {(a, c) for a, c, _ in b.get('fehlt', [])}:
                warnung.append(f'{b["id"]}: bekannt.json nennt {q}, das gibt es nicht mehr. Zeile loeschen oder --merken.')
    return fehler, warnung


def bekannt_datei():
    p = os.path.join(HIER, 'bekannt.json')
    return json.load(open(p, encoding='utf-8')) if os.path.exists(p) else {}


# ------------------------------------------------------------------ Kaesten messen
def kasten(K, b, k, modus, felder, werte, zone):
    """Groesse und Inhalt eines Kastens. werte: Liste aller Beispielwerte {feld: wert}, die hineinpassen muessen."""
    M = MODI[modus]
    nachbar = b['sys'] not in ('-', K['sysvon'][k])
    name = hoecker(k, 16) if modus == 'p' else [k]
    rolle = b['rollen'].get(k) or ('System ' + KURZ.get(K['sysvon'][k], K['sysn'][K['sysvon'][k]]) if nachbar else K['rolle'][k])
    wn = max(breit(n, M['c'], True) for n in name) + 26
    if modus == 'p':
        kurz = zone
        lang = zone + ' · ' + rolle
        rolle = lang if breit(lang, M['r']) + 24 <= max(wn, 164) else kurz
    w = max(wn, breit(rolle, M['r']) + 26, 120)
    zeilen, stapel = [], False
    for f, bed in felder:
        vv = [q[f] for q in werte if f in q]
        rb = max([breit(v, M['f'], True) for v in vv] + [0 if modus == 'p' and vv else breit(bed, M['f'])])
        zeilen.append((f, bed, breit(f, M['f'], True), rb))
    if zeilen:
        voll = max(z[2] + z[3] for z in zeilen) + 46
        if voll > (M['maxw'] if modus != 'p' else 164 if w <= 164 else M['maxw']):
            stapel = True
            w = max(w, max(max(z[2], z[3]) for z in zeilen) + 36)
        else:
            w = max(w, voll)
    lh = round(M['f'] * 1.55)
    h = 12 + len(name) * round(M['c'] * 1.3) + round(M['r'] * 1.45) + 4
    fy = h
    if zeilen:
        h += len(zeilen) * lh * (2 if stapel else 1) + (len(zeilen) - 1) * (5 if stapel else 0) + 10 + 8
    w, h = (int(-(-v // 10) * 10) for v in (w, h + 2))
    return dict(k=k, w=w, h=h, name=name, rolle=rolle, felder=[(z[0], z[1]) for z in zeilen], stapel=stapel, fy=fy, lh=lh, nb=nachbar)


def text_groesse(l, modus, bild=''):
    M = MODI[modus]
    grenze = LANGE_ZEILEN.get(bild, M['umbr']) if modus == 'm' else M['umbr']
    zz = [(t, i) for i, m in enumerate(l['m']) for t in hoecker(m, grenze)]
    return zz, max(breit(t, M['l'], l['art'] != 'v') for t, _ in zz) + 4, len(zz) * M['l'] * 1.3


# ------------------------------------------------------------------ ein Auftrag fuer die Anordnung
def auftrag(a):
    """Laeuft in einem eigenen Prozess."""
    M = MODI[a['modus']]
    hoch = max([l[4] for l in a['linien']] or [20])
    ly = int(-(-max(hoch + 48, 72 if a['modus'] == 'p' else 90) // 10) * 10)

    def sperre(grenzen):
        if a['modus'] == 'p':
            return ()
        return [(0, o, 275 if i == 0 else 240, o + M['kopf'] - 12) for i, (o, _) in enumerate(grenzen)]
    alt = a.get('alt')
    if alt and sorted(q for r in alt['warm'][0] for q in r) == sorted(a['mass']):
        st = zeichnen._setze(M['w'], alt['warm'][0], alt['warm'][2], a['mass'], M['lx'], ly, alt['warm'][1], M['kopf'])
        if st:
            pos, h, gr = st
            g, erg = zeichnen.loese(M['w'], h, pos, a['linien'], sperre(gr), 16)
            if erg and all(v and (v[1] or not t) for v, t in ((erg.get(l[0]), l[3]) for l in a['linien'])):
                return a['key'], dict(sig=a['sig'], g=g, pos=pos, h=h, gr=gr, erg=erg, warm=alt['warm'])
    best = None
    klein = a['modus'] == 'p'
    def fehlt(r):
        return sum(1 for l in a['linien'] if not r[4].get(l[0]) or (l[3] and not r[4][l[0]][1]))
    for runde in range(8):
        r = zeichnen.ordne(M['w'], a['zonen'], a['mass'], a['linien'], M['lx'], ly + 10 * (runde % 4), M['kopf'], M['spalten'],
                           such=3000 if klein else 12000, kand=12 if klein else 24, starts=6 if klein else 8,
                           saat=len(a['key']) * 7 + runde, extra=2 if klein else 1, sperre=sperre)
        if r and (not best or r[0] < best[0]):
            best = r
        if best and not fehlt(best):
            break
    if not best:
        return a['key'], None
    g, pos, h, gr, erg, warm = best
    return a['key'], dict(sig=a['sig'], g=g, pos=pos, h=h, gr=gr, erg=erg, warm=warm)


# ------------------------------------------------------------------ SVG
def pfeil(x, y, dx, dy, art):
    px, py = -dy, dx
    g, br = (15, 7) if art != 'v' else (16, 9)
    a = f'{x - dx * g + px * br:g},{y - dy * g + py * br:g}'
    b = f'{x - dx * g - px * br:g},{y - dy * g - py * br:g}'
    return f'<path class="h" d="M{a}L{x:g},{y:g}L{b}{"" if art == "l" else "Z"}"/>'


def linie_svg(key, l, zug, t, fs, nummer=None, zz=()):
    (x1, y1), (x2, y2) = zug[-2], zug[-1]
    n = abs(x2 - x1) + abs(y2 - y1)
    dx, dy = (x2 - x1) / n, (y2 - y1) / n
    kurz = {'v': 16, 'l': 3}.get(l['art'], 11)
    p = list(zug[:-1]) + [(x2 - dx * kurz, y2 - dy * kurz)]
    d = f'M{p[0][0]:g},{p[0][1]:g}'
    for i in range(1, len(p)):
        if i < len(p) - 1:
            (ax, ay), (bx, by), (cx, cy) = p[i - 1], p[i], p[i + 1]
            r = 7
            v = lambda q, s: (q > s) - (q < s)
            d += f'L{bx - r * v(bx, ax):g},{by - r * v(by, ay):g}Q{bx:g},{by:g} {bx + r * v(cx, bx):g},{by + r * v(cy, by):g}'
        else:
            d += f'L{p[i][0]:g},{p[i][1]:g}'
    s = f'<path class="u" d="{d}"/><path class="l" d="{d}"/>{pfeil(x2, y2, dx, dy, l["art"])}'
    if l['art'] == 'e':
        (ax, ay), (bx, by) = zug[0], zug[1]
        m = abs(bx - ax) + abs(by - ay)
        s += f'<circle class="r" cx="{ax + (bx - ax) / m * 7:g}" cy="{ay + (by - ay) / m * 7:g}" r="5.5"/>'
    if t:
        an = {'l': ('start', t['x']), 'r': ('end', t['x'] + t['w']), 'm': ('middle', t['x'] + t['w'] / 2)}[t['an']]
        for i, z in enumerate(zz):
            z, nr = z if isinstance(z, tuple) else (z, 0)
            s += f'<text class="{"s" if l["art"] == "v" else "m"}" data-m="{nr}" x="{an[1]:g}" y="{t["y"] + fs * (.98 + 1.3 * i):g}" font-size="{fs}" text-anchor="{an[0]}">{e(z)}</text>'
        zeig = nummer is None or nummer
        if zeig:
            s += f'<g class="num{" an" if nummer else ""}"><circle cx="{t["px"]:g}" cy="{t["py"]:g}" r="12"/><text x="{t["px"]:g}" y="{t["py"] + 5.3:g}" font-size="15" text-anchor="middle">{nummer or ""}</text></g>'
    tip = f'{l["a"]} → {l["b"]}: {", ".join(l["m"])} ({", ".join(l.get("wo", []))})'
    return f'<g class="lk {ART[l["art"]]}" data-k="{key}"><title>{e(tip)}</title>{s}</g>'


def kasten_svg(q, x, y, modus, werte=None):
    M = MODI[modus]
    s = f'<rect class="box" x="{x}" y="{y}" width="{q["w"]}" height="{q["h"]}" rx="12"/>'
    ty = y + 10
    for n in q['name']:
        ty += round(M['c'] * 1.3)
        s += f'<text class="m b" x="{x + 13}" y="{ty - 3}" font-size="{M["c"]}">{e(n)}</text>'
    s += f'<text class="d" x="{x + 13}" y="{ty + M["r"] * 1.2:g}" font-size="{M["r"]}">{e(q["rolle"])}</text>'
    if q['felder']:
        n, lh = len(q['felder']), q['lh']
        ih = n * lh * (2 if q['stapel'] else 1) + (n - 1) * (5 if q['stapel'] else 0) + 10
        iy = y + q['fy']
        s += f'<rect class="own" x="{x + 8}" y="{iy}" width="{q["w"] - 16}" height="{ih}" rx="8"/>'
        ry = iy + 5 + lh * .72
        for f, bed in q['felder']:
            v = (werte or {}).get(f)
            s += f'<text class="m" x="{x + 18}" y="{ry:g}" font-size="{M["f"]}">{e(f)}</text>'
            if q['stapel']:
                ry += lh
            px = f'x="{x + 18}"' if q['stapel'] else f'x="{x + q["w"] - 18}" text-anchor="end"'
            s += f'<text class="{"m val" if v else "d"}" data-f="{e(f)}" data-o="{e(bed)}" {px} y="{ry:g}" font-size="{M["f"]}">{e(v or bed)}</text>'
            ry += lh + (5 if q['stapel'] else 0)
    return (f'<g class="nd {"nb" if q["nb"] else "core"}" data-c="{q["k"]}" tabindex="0" role="button" '
            f'aria-label="{q["k"]}: wer ruft das auf?">{s}</g>')


def bild_svg(b, modus, lage, kk, zz, schritt=None):
    M = MODI[modus]
    s = ''
    if modus != 'p':
        namen = [('JEDER PC', 'zeigt an und fragt an', 'zpc')] * bool(b['pc']) + [('HOST', 'rechnet und schreibt', 'zh')] * bool(b['host'])
        for (o, u), (n, t, c) in zip(lage['gr'], namen):
            s += (f'<rect class="{c}" x="4" y="{o + 3}" width="{M["w"] - 8}" height="{u - o - 4}" rx="18"/>'
                  f'<text class="b" x="20" y="{o + 29}" font-size="16">{n}</text><text class="d" x="{20 + breit(n, 16, False, True) + 14:g}" y="{o + 29}" font-size="16">{t}</text>')
    linien = {k: l for k, l in b['linien'].items() if not schritt or k in schritt['l']}
    for key, l in linien.items():
        r = lage['erg'].get(key)
        if r:
            s += linie_svg(key, l, r[0], r[1], M['l'], schritt['l'][key] if schritt else None, zz[key])
    for k, q in kk.items():
        x, y = lage['pos'][k][:2]
        s += kasten_svg(q, x, y, modus, schritt['v'].get(k) if schritt else None)
    titel = b['titel'] + (': ' + schritt['n'] if schritt else '')
    return f'<svg class="map {modus}" data-b="{b["id"]}" viewBox="0 0 {M["w"]} {lage["h"]}" role="group" aria-label="{e(titel)}">{s}</svg>'


# ------------------------------------------------------------------ Das Ganze (Lage von Hand)
GANZES = '''
geld    | ResourceBoard=Gold, Diamanten, Kacheln, Einkommen ; IncomeClock=nächste Zahlung
bauen   | BuildGrid=Inhalt der Zelle
tuerme  | TowerBase=sein Ziel
senden  | SendStockBoard=Vorrat
mine    | MineBoard=Miner, Traglast
welle   | GameClock=Phase, Runde ; WaveBoard=Leben der Welle ; Monster=sein Leben
leben   | LivesBoard=Leben ; MatchReferee=Platz, Runde ; StatsBoard=Statistik
sitze   | PlayerSeatBoard=wer sitzt wo ; Rig=Raster, Weg, Monster
figur   |
menue   |
fenster |
'''
GANZ_LINIEN = [
    ('g1', 'bauen', 'geld', 'BuildGridNetMessenger>ResourceBoard', ['TryPayTiles()']),
    ('g2', 'tuerme', 'geld', 'TowerNetMessenger>ResourceBoard', ['TryPayGold()']),
    ('g3', 'welle', 'geld', 'Monster>ResourceBoard', ['AddGold()']),
    ('g4', 'mine', 'geld', 'MineClock>ResourceBoard', ['AddDiamonds()']),
    ('g5', 'welle', 'bauen', 'GameClock>BuildGridNetMessenger', ['EnforceValidPaths()']),
    ('g6', 'tuerme', 'welle', 'TowerBase>Monster', ['TakeDamage()']),
    ('g7', 'senden', 'welle', 'MonsterNetMessenger>MonsterSpawner', ['AddToSendPool()']),
    ('g8', 'welle', 'leben', 'Monster>LivesBoard', ['DeductLives()']),
    ('g9', 'leben', 'welle', 'MatchReferee>MonsterSpawner', ['ClearSendPool()']),
    ('g10', 'bauen', 'tuerme', 'BuildOrderQueue>TowerNetMessenger', ['RequestPlaceTowerRpc()']),
]
GANZ_LAGE = {
    'w': (1350, 830, dict(geld=(20, 16, 1310, 92), bauen=(20, 200, 290, 92), tuerme=(530, 200, 250, 92), senden=(810, 200, 230, 92),
                          mine=(1100, 200, 230, 92), welle=(20, 390, 1060, 92), leben=(20, 580, 1060, 92), sitze=(20, 724, 1310, 92),
                          figur=(1120, 390, 210, 60), menue=(1120, 464, 210, 60), fenster=(1120, 538, 210, 60)),
          dict(g1=(60, 200, 60, 108), g2=(570, 200, 570, 108), g3=(1066, 390, 1066, 108), g4=(1140, 200, 1140, 108), g10=(310, 250, 530, 250),
               g5=(60, 390, 60, 292), g6=(570, 292, 570, 390), g7=(840, 292, 840, 390), g8=(60, 482, 60, 580), g9=(570, 580, 570, 482))),
    'm': (720, 824, dict(geld=(10, 10, 700, 88), bauen=(10, 186, 160, 92), tuerme=(182, 186, 140, 92), senden=(334, 186, 160, 92), mine=(540, 186, 170, 92),
                         welle=(10, 378, 700, 88), leben=(10, 546, 700, 88), sitze=(10, 656, 700, 88),
                         figur=(10, 764, 220, 50), menue=(250, 764, 220, 50), fenster=(490, 764, 220, 50)),
          dict(g1=(30, 186, 30, 98), g2=(200, 186, 200, 98), g3=(516, 378, 516, 98), g4=(560, 186, 560, 98),
               g5=(30, 378, 30, 278), g6=(200, 278, 200, 378), g7=(352, 278, 352, 378), g8=(30, 466, 30, 546), g9=(352, 546, 352, 466))),
    'p': (360, 1184, dict(mine=(1, 2, 358, 66), geld=(1, 130, 358, 92), bauen=(1, 296, 107, 110), tuerme=(113, 296, 107, 110), senden=(225, 296, 107, 110),
                          welle=(1, 490, 358, 126), leben=(1, 682, 358, 126), sitze=(1, 824, 358, 100),
                          figur=(1, 966, 358, 50), menue=(1, 1030, 358, 50), fenster=(1, 1094, 358, 50)),
          dict(g4=(18, 68, 18, 130), g1=(14, 296, 14, 222), g2=(124, 296, 124, 222), g3=(348, 490, 348, 222),
               g5=(14, 490, 14, 406), g6=(124, 406, 124, 490), g7=(233, 406, 233, 490), g8=(14, 616, 14, 682), g9=(200, 682, 200, 616))),
}


def ganzes_svg(K, sc, modus):
    w, h, lage, zuege = GANZ_LAGE[modus]
    T, C, F = {'w': (25, 15, 15), 'm': (21, 14.5, 14.5), 'p': (20, 15, 15)}[modus]
    felder = {}
    for z in GANZES.strip().split('\n'):
        i, r = z.split('|')
        felder[i.strip()] = [tuple(q.strip() for q in p.split('=', 1)) for p in r.split(';') if p.strip()]
    s = ''
    for key, a, b, paar, mm in GANZ_LINIEN:
        ka, kb = paar.split('>')
        da = sc.kanten.get((ka, kb), {})
        for m in mm:
            if m not in da:
                raise Fehler(f'Das Ganze: Linie nicht mehr im Code: {ka} -> {kb}  {m}')
        if K['sysvon'][ka] != a or K['sysvon'][kb] != b:
            raise Fehler(f'Das Ganze: {paar} verbindet nicht mehr {a} und {b}.')
        if key not in zuege:
            continue
        x1, y1, x2, y2 = zuege[key]
        zz = [t for m in mm for t in hoecker(m, {'w': 30, 'm': 17, 'p': 11}[modus])]
        fs = F
        tw, th = max(len(t) for t in zz) * fs * .605, len(zz) * fs * 1.3
        if y1 == y2:
            t = dict(x=(x1 + x2) / 2 - tw / 2, y=y1 - 10 - th, w=tw, an='m', px=0, py=0)
        elif key == 'g3':
            oben = lage['geld'][1] + lage['geld'][3]
            t = dict(x=x1 - 11 - tw, y=(oben + lage['senden'][1]) / 2 - th / 2, w=tw, an='r', px=0, py=0)
        else:
            t = dict(x=x1 + 11, y=(y1 + y2) / 2 - th / 2, w=tw, an='l', px=0, py=0)
        l = dict(a=ka, b=kb, art='a', m=mm, wo=[f'{sc.datei[ka]}:{da[m][0]}' for m in mm])
        s += linie_svg(key, l, [(x1, y1), (x2, y2)], t, fs, 0, zz)
    erst = {}
    for b in K['bilder']:
        erst.setdefault(b['sys'], b['id'])
    for i, (x, y, bw, bh) in lage.items():
        ff, rand_ = felder[i], ('pale' if i in ('figur', 'menue', 'fenster') else 'sys')
        n = sum(1 for v in K['sysvon'].values() if v == i)
        g = f'<rect class="box" x="{x}" y="{y}" width="{bw}" height="{bh}" rx="12"/>'
        schmal = bw < 130
        g += f'<text class="t" x="{x + (9 if schmal else 14)}" y="{y + T * 1.22:g}" font-size="{T}">{e(K["sysn"][i])}</text>'
        rechts = f'{n} Skripte' if not (schmal or (modus == 'm' and bw < 200 and ff)) else ''
        if i == 'sitze' and modus == 'w':
            g += f'<text class="d" x="{x + 230}" y="{y + T * 1.22:g}" font-size="16">Fast alle Systeme fragen hier nach. Darum ohne Linien.</text>'
        if rand_ == 'pale' and modus != 'p':
            T2 = 18 if modus == 'w' else 17
            g = f'<rect class="box" x="{x}" y="{y}" width="{bw}" height="{bh}" rx="12"/><text class="t" x="{x + 14}" y="{y + 23}" font-size="{T2}">{e(K["sysn"][i])}</text>'
            g += f'<text class="d" x="{x + 14}" y="{y + 43}" font-size="{F}">{n} Skripte</text>'
        elif rechts:
            g += f'<text class="d" x="{x + bw - 34}" y="{y + T * 1.2:g}" font-size="{F}" text-anchor="end">{rechts}</text>'
        if not schmal:
            g += f'<path class="auf" d="M{x + bw - 22},{y + T * .78:g}l6,6l-6,6"/>'
        if ff:
            gestapelt = bw < 200 or (modus == 'm' and len(ff) > 1 and i != 'x')
            iy = y + T * 1.55
            ih = bh - T * 1.55 - 8
            g += f'<rect class="own" x="{x + 7}" y="{iy:g}" width="{bw - 14}" height="{ih:g}" rx="8"/>'
            if modus == 'p' and not schmal:
                for j, (c, t) in enumerate(ff):
                    yy = iy + 21 + j * 25
                    eng = breit(t, F) + breit(c, F, True) + 40 > bw
                    t = t.replace(', Kacheln, Einkommen', ' …') if eng else t
                    g += f'<text class="m" x="{x + 17}" y="{yy:g}" font-size="{C}">{c}</text><text class="d" x="{x + bw - 17}" y="{yy:g}" font-size="{F}" text-anchor="end">{e(t)}</text>'
            elif gestapelt:
                spalte = (bw - 14) / len(ff)
                for j, (c, t) in enumerate(ff):
                    cx = x + 7 + (6 if schmal else 10) + j * spalte
                    nz = hoecker(c, 11) if schmal else [c]
                    for q, zt in enumerate(nz):
                        g += f'<text class="m" x="{cx:g}" y="{iy + 19 + q * 18:g}" font-size="{C}">{zt}</text>'
                    zl, zeile = [], ''
                    for wort in t.split():
                        if breit((zeile + ' ' + wort).strip(), F) > spalte - 16 and zeile:
                            zl.append(zeile)
                            zeile = wort
                        else:
                            zeile = (zeile + ' ' + wort).strip()
                    zl.append(zeile)
                    if modus == 'm':
                        zl = [' '.join(zl)]
                    for q, zt in enumerate(zl):
                        g += f'<text class="d" x="{cx:g}" y="{iy + 20 + len(nz) * 18 + q * 19:g}" font-size="{F}">{e(zt)}</text>'
            else:
                spalte = (bw - 14) / len(ff)
                for j, (c, t) in enumerate(ff):
                    cx = x + 19 + j * spalte
                    g += f'<text class="m" x="{cx:g}" y="{iy + ih / 2 + 5:g}" font-size="{C}">{c}</text>'
                    g += f'<text class="d" x="{cx + len(c) * C * .605 + 10:g}" y="{iy + ih / 2 + 5:g}" font-size="{F}">{e(t)}</text>'
        s += f'<a class="nd {rand_}" href="#{erst[i]}" data-s="{i}" aria-label="{e(K["sysn"][i])} öffnen">{g}</a>'
    return f'<svg class="map {modus}" viewBox="0 0 {w} {h}" role="group" aria-label="Alle Systeme und was sie aneinander ändern">{s}</svg>'


# ------------------------------------------------------------------ zusammenbauen
def main():
    sys.stdout.reconfigure(encoding='utf-8', errors='replace')
    args = [a for a in sys.argv[1:] if not a.startswith('--')]
    if len(args) != 1 or not os.path.isdir(args[0]):
        print(__doc__)
        print('Der Pfad fehlt oder ist kein Ordner.')
        return 2
    t0 = time.time()
    sc = Scan(args[0])
    try:
        K = lies_karte(sc)
        fehler, warnung = pruefe(sc, K)
        if fehler:
            raise Fehler('\n  '.join(fehler))
        if '--merken' in sys.argv:
            json.dump({b['id']: sorted(f'{a}>{c}' for a, c, _ in b.get('fehlt', [])) for b in K['bilder']},
                      open(os.path.join(HIER, 'bekannt.json'), 'w', encoding='utf-8'), indent=1)
            print('bekannt.json geschrieben. Diese Paare gelten jetzt als bewusst weggelassen.')
            warnung = []
        seite = baue(sc, K, '--neu' in sys.argv)
    except Fehler as x:
        print('ABBRUCH, index.html bleibt wie sie war:\n  ' + str(x))
        return 1
    open(os.path.join(HIER, 'index.html'), 'w', encoding='utf-8', newline='\n').write(seite)
    st = sc.stand()
    print(f'Fertig: index.html, {len(seite) // 1024} KB, {len(sc.klassen)} Skripte, Stand {st["version"]} ({st["commit"]}), {time.time() - t0:.0f} s')
    if warnung:
        print(f'\n{len(warnung)} WARNUNGEN (Seite ist gebaut, aber schau hin):')
        for w in warnung:
            print('  ' + w)
        print('Entweder eine L-Zeile in karte.py ergaenzen, oder mit --merken als bewusst weggelassen speichern.')
    return 0


def baue(sc, K, neu):
    p = os.path.join(HIER, 'lage.json')
    cache = json.load(open(p, encoding='utf-8')) if os.path.exists(p) and not neu else {}
    auftraege, mass = [], {}
    for b in K['bilder']:
        zone = {**{k: 'JEDER PC' for k in b['pc']}, **{k: 'HOST' for k in b['host']}}
        for modus in 'wm':
            werte = {k: [s['v'][k] for s in b['schritte'] if k in s['v']] for k in zone}
            kk = {k: kasten(K, b, k, modus, b['felder'].get(k, []), werte[k], zone[k]) for k in zone}
            zz = {key: text_groesse(l, modus, b['id']) for key, l in b['linien'].items()}
            zonen = [z for z in (b['pc'], b['host']) if z]
            auftraege.append(mach(f'{b["id"]}/{modus}', modus, zonen, kk, b['linien'], zz, cache))
            mass[f'{b["id"]}/{modus}'] = (kk, {q: v[0] for q, v in zz.items()})
        for i, s in enumerate(b['schritte']):
            ks = [k for k in zone if k in {b['linien'][q][x] for q in s['l'] for x in 'ab'} | set(s['v'])]
            kk = {k: kasten(K, b, k, 'p', [f for f in b['felder'].get(k, []) if f[0] in s['v'].get(k, {})], [s['v'].get(k, {})], zone[k]) for k in ks}
            ll = {q: dict(b['linien'][q], m=[b['linien'][q]['m'][j] for j in s['nur'].get(q, range(len(b['linien'][q]['m'])))]) for q in s['l']}
            zz = {key: text_groesse(l, 'p') for key, l in ll.items()}
            auftraege.append(mach(f'{b["id"]}/p{i}', 'p', [ks], kk, ll, zz, cache))
            mass[f'{b["id"]}/p{i}'] = (kk, {q: v[0] for q, v in zz.items()})
    offen = [a for a in auftraege if cache.get(a['key'], {}).get('sig') != a['sig']]
    if offen:
        print(f'{len(offen)} Bilder neu anordnen, das dauert etwas ...', flush=True)
        offen.sort(key=lambda a: -len(a['linien']))
        with mp.Pool(max(1, (os.cpu_count() or 2) - 1)) as pool:
            for key, r in pool.imap_unordered(auftrag, offen):
                if not r:
                    raise Fehler(f'{key}: keine Anordnung gefunden. Weniger Kaesten ins Bild nehmen.')
                cache[key] = r
    cache = {a['key']: cache[a['key']] for a in auftraege}
    json.dump(cache, open(p, 'w', encoding='utf-8'), separators=(',', ':'))
    for key, r in cache.items():
        kk, zz = mass[key]
        for q in zz:
            if not r['erg'].get(q) or not r['erg'][q][1]:
                print(f'  Hinweis: {key}: Linie {q} hat keinen freien Platz gefunden.')
    return html_seite(sc, K, cache, mass)


def mach(key, modus, zonen, kk, linien, zz, cache):
    ll = [(q, l['a'], l['b'], round(zz[q][1]), round(zz[q][2])) for q, l in linien.items()]
    m = {k: (q['w'], q['h']) for k, q in kk.items()}
    sig = hashlib.md5(json.dumps([modus, MODI[modus], zonen, m, ll], sort_keys=True).encode()).hexdigest()
    return dict(key=key, modus=modus, zonen=zonen, mass=m, linien=ll, sig=sig, alt=cache.get(key))


def html_seite(sc, K, lage, mass):
    st = sc.stand()
    gezeichnet = {}
    for b in K['bilder']:
        for k in b['pc'] + b['host']:
            if b['sys'] == K['sysvon'][k]:
                gezeichnet.setdefault(k, b['id'])
    je_sys = {}
    for b in K['bilder']:
        je_sys.setdefault(b['sys'], []).append(b)
    teile = []
    for b in K['bilder']:
        gesch = je_sys[b['sys']]
        tabs = ''.join(f'<a href="#{g["id"]}"{" aria-current=page" if g is b else ""}>{e(g["titel"])}</a>' for g in gesch) if len(gesch) > 1 else ''
        name = K['sysn'].get(b['sys'])
        knoepfe = '<button type="button" aria-pressed="true">Alles</button>' + ''.join(f'<button type="button" aria-pressed="false">{i} · {e(s["n"])}</button>' for i, s in enumerate(b['schritte'], 1))
        wm = ''.join(bild_svg(b, m, lage[f'{b["id"]}/{m}'], mass[f'{b["id"]}/{m}'][0], mass[f'{b["id"]}/{m}'][1]) for m in 'wm')
        kap = ''.join(f'<div class="kap"><h3>{i} · {e(s["n"])}</h3><p>{e(s["t"])}</p>'
                      + bild_svg(b, 'p', lage[f'{b["id"]}/p{i - 1}'], mass[f'{b["id"]}/p{i - 1}'][0], mass[f'{b["id"]}/p{i - 1}'][1], s) + '</div>'
                      for i, s in enumerate(b['schritte'], 1))
        unten = ''
        if b['sys'] == '-':
            unten = muster_tabelle(K)
        elif b is gesch[-1] or True:
            rest = [k for k, s in K['sysvon'].items() if s == b['sys'] and k not in gezeichnet]
            if rest:
                unten += ('<details class="rest" open><summary>Skripte ohne eigenen Kasten</summary><ul>' + ''.join(
                    f'<li data-c="{k}"><button type="button" class="kn" data-c="{k}">{k}</button> {e(K["satz"][k])}</li>' for k in rest) + '</ul></details>')
        if b.get('fehlt'):
            unten += ('<details><summary>Nicht gezeichnet, aber im Code</summary><ul>' + ''.join(
                f'<li><code>{a} → {c}</code> <span>{e(", ".join(list(mm)[:3]))}{" …" if len(mm) > 3 else ""}</span></li>' for a, c, mm in b['fehlt']) + '</ul></details>')
        kopf = f'<h2>{e(name or b["titel"])}</h2>' + (f'<p class="bt">{e(b["titel"])}</p>' if name and not tabs and name != b['titel'] else '')
        teile.append(f'<section class="view" id="{b["id"]}"><div class="in"><div class="vk"><a class="zurueck" href="#ganzes">← Das Ganze</a>{kopf}</div>{"<nav class=tabs>" + tabs + "</nav>" if tabs else ""}'
                     f'<p>{e(b["satz"])}</p><div class="breit"><div class="bar">{knoepfe}</div><p class="say" aria-live="polite">Tippe auf einen Schritt oder auf einen Kasten.</p>{wm}</div>'
                     f'<div class="schmal">{kap}</div>{unten}</div></section>')
    schritte = {b['id']: [dict(t=s['t'], l=s['l'], v=s['v'], n=s['nur'], k=sorted({b['linien'][q][x] for q in s['l'] for x in 'ab'} | set(s['v']))) for s in b['schritte']] for b in K['bilder']}
    rufe = []
    for (a, c), mm in sorted(sc.kanten.items()):
        rufe.append([a, c, [[m, z, art] for m, (z, art) in mm.items()]])
    klassen = {k: [K['sysvon'][k], gezeichnet.get(k) or je_sys[K['sysvon'][k]][0]['id'], sc.datei[k], K['satz'][k]] for k in sorted(sc.klassen)}
    daten = json.dumps(dict(k=klassen, s=K['sysn'], r=rufe, b=schritte), ensure_ascii=False, separators=(',', ':')).replace('</', '<\\/')
    t = open(os.path.join(HIER, 'vorlage.html'), encoding='utf-8').read()
    quer = sum(1 for (a, c), mm in sc.kanten.items() if c != 'GameLog' and K['sysvon'][a] != K['sysvon'][c])
    for a, c in {
        '%GANZES%': ''.join(ganzes_svg(K, sc, m) for m in 'wmp'), '%VIEWS%': ''.join(teile), '%DATEN%': daten, '%LEGENDE%': legende(),
        '%ANZ%': str(len(sc.klassen)), '%QUER%': str(quer), '%VERSION%': e(st['version']), '%COMMIT%': e(st['commit']) + (' und offene Änderungen' if st['offen'] else ''),
        '%CDATUM%': e(st['datum']), '%DATUM%': time.strftime('%d.%m.%Y'), '%STATUS%': STATUS, '%SYSTEME%': str(len(K['sysn'])),
    }.items():
        t = t.replace(a, c)
    return t


def legende():
    def bild(art):
        l = dict(a='', b='', art=art, m=[])
        return '<svg viewBox="0 0 64 22" aria-hidden="true">' + re.sub(r'<title>.*?</title>', '', linie_svg('', l, [(2, 11), (62, 11)], None, 15)) + '</svg>'
    return ''.join(f'<span>{bild(a)}{t}</span>' for a, t in (('a', 'ändert etwas'), ('l', 'liest nur'), ('e', 'meldet (Event)'), ('v', 'erbt von'))) + (
        '<span><svg viewBox="0 0 64 22" aria-hidden="true"><rect class="lb" x="1" y="1" width="62" height="20" rx="6"/><rect class="li" x="16" y="5" width="42" height="12" rx="4"/></svg>innen dunkel: gehört dem Kasten</span>')


def muster_tabelle(K):
    s = '<h3>Ich baue …</h3><div class="tab"><table><thead><tr><th>Was?</th><th>Name endet auf</th><th>Ordner</th><th>Vorbild</th></tr></thead><tbody>'
    for z in karte.MUSTER.strip().split('\n'):
        was, endung, ordner, vorbild, aufgabe = [q.strip() for q in z.split('|')]
        if vorbild not in K['sysvon']:
            raise Fehler(f'MUSTER: Vorbild {vorbild} gibt es nicht mehr.')
        s += f'<tr><td><b>{e(was)}</b><br>{e(aufgabe)}</td><td><code>…{e(endung)}</code></td><td>{e(ordner)}</td><td><button type="button" class="kn" data-c="{vorbild}">{vorbild}</button></td></tr>'
    return s + '</tbody></table></div>'


if __name__ == '__main__':
    sys.exit(main())
