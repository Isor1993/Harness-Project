"""Anordnen und Verlegen: setzt Kaesten in Reihen, zieht Linien rechtwinklig und
sucht fuer jede Beschriftung eine freie Stelle. Kennt den Inhalt nicht.

Raster 10 px. Ein Ergebnis besteht aus Rechtecken, Linienzuegen und Textplaetzen.
"""
import heapq
import math
import random

R = 10                      # Raster in px
BIEG, KREUZ = 9, 16         # Kosten in Rasterschritten


def rand(w):
    return 10 if w < 500 else 20


def _klemm(v, a, b):
    return max(a, min(b, v))


class Flaeche:
    """Eine Zeichenflaeche mit festen Kaesten. Verlegt Linien und Beschriftungen."""

    def __init__(self, w, h, kaesten, sperren=()):
        self.nx, self.ny = w // R + 1, h // R + 1
        self.w, self.h, self.k = w, h, kaesten
        self.zu = bytearray(self.nx * self.ny)        # 1 = gesperrt
        self.nah = bytearray(self.nx * self.ny)       # 1 = direkt neben einem Kasten
        self.hz, self.vt, self.ecke = bytearray(self.nx * self.ny), bytearray(self.nx * self.ny), bytearray(self.nx * self.ny)
        for x, y, bw, bh in kaesten.values():
            self._fuell(self.zu, x, y, x + bw, y + bh)
            self._fuell(self.nah, x - R, y - R, x + bw + R, y + bh + R)
        for s in sperren:
            self._fuell(self.zu, *s)
        for i in range(self.nx):
            self.zu[i * self.ny] = self.zu[i * self.ny + self.ny - 1] = 1
        for j in range(self.ny):
            self.zu[j] = self.zu[(self.nx - 1) * self.ny + j] = 1
        self.zuege, self.texte, self.ports = {}, {}, []

    def _fuell(self, feld, x1, y1, x2, y2):
        for i in range(max(0, math.ceil(x1 / R)), min(self.nx - 1, math.floor(x2 / R)) + 1):
            for j in range(max(0, math.ceil(y1 / R)), min(self.ny - 1, math.floor(y2 / R)) + 1):
                feld[i * self.ny + j] = 1

    def _raender(self, k):
        x, y, w, h = (v // R for v in self.k[k])
        for i in range(x + 2, x + w - 1):
            yield i, y, 0, -1
            yield i, y + h, 0, 1
        for j in range(y + 2, y + h - 1):
            yield x, j, -1, 0
            yield x + w, j, 1, 0

    def _port_frei(self, i, j):
        return all(abs(i - a) + abs(j - b) >= 2 for a, b in self.ports)

    def verlege(self, a, b):
        ny, zu, hz, vt, ecke, nah = self.ny, self.zu, self.hz, self.vt, self.ecke, self.nah
        D = ((1, 0), (-1, 0), (0, 1), (0, -1))
        ziel = {(i, j, -dx, -dy) for i, j, dx, dy in self._raender(b) if self._port_frei(i, j)}
        zp = {(i, j) for i, j, _, _ in ziel}
        if not zp:
            return None
        zx1, zx2 = min(p[0] for p in zp), max(p[0] for p in zp)
        zy1, zy2 = min(p[1] for p in zp), max(p[1] for p in zp)

        def heur(i, j):
            return max(zx1 - i, 0, i - zx2) + max(zy1 - j, 0, j - zy2)
        offen, best, her, n = [], {}, {}, 0
        mitte = self.k[a]
        mx, my = (mitte[0] + mitte[2] / 2) / R, (mitte[1] + mitte[3] / 2) / R
        for i, j, dx, dy in self._raender(a):
            if self._port_frei(i, j):
                z = (i, j, dx, dy)
                best[z] = 0
                heapq.heappush(offen, (heur(i, j) + 0.001 * (abs(i - mx) + abs(j - my)), n, 0, z))
                n += 1
        while offen:
            _, _, g, z = heapq.heappop(offen)
            if best.get(z, 1e9) < g:
                continue
            i, j, dx, dy = z
            if z in ziel:
                zug = [(i, j)]
                while z in her:
                    z = her[z]
                    zug.append((z[0], z[1]))
                return self._eintragen(zug[::-1], g)
            for ex, ey in D:
                if (ex, ey) == (-dx, -dy):
                    continue
                if (i, j, dx, dy) not in her and (ex, ey) != (dx, dy):
                    continue                                    # erst gerade aus dem Kasten heraus
                ni, nj = i + ex, j + ey
                if not (0 < ni < self.nx - 1 and 0 < nj < ny - 1):
                    continue
                q = ni * ny + nj
                nz = (ni, nj, ex, ey)
                if zu[q] and nz not in ziel:
                    continue
                if ecke[q] or (hz[q] if ex else vt[q]):
                    continue
                dreh = (ex, ey) != (dx, dy)
                if dreh and (hz[i * ny + j] or vt[i * ny + j]):
                    continue                                    # nicht auf einer fremden Linie abbiegen
                c = g + 1 + (BIEG if dreh else 0)
                if vt[q] if ex else hz[q]:
                    c += KREUZ
                if nah[q] and nz not in ziel:
                    c += 1.5
                if ex:
                    c += 2.5 * (hz[q - 1] + hz[q + 1])
                else:
                    c += 2.5 * (vt[q - ny] + vt[q + ny])
                if c < best.get(nz, 1e9):
                    best[nz] = c
                    her[nz] = z
                    n += 1
                    heapq.heappush(offen, (c + heur(ni, nj), n, c, nz))
        return None

    def _eintragen(self, zug, g):
        self.ports += [zug[0], zug[-1]]
        pkt = [zug[0]]
        for p, q, r in zip(zug, zug[1:], zug[2:]):
            if (q[0] - p[0], q[1] - p[1]) != (r[0] - q[0], r[1] - q[1]):
                pkt.append(q)
                self.ecke[q[0] * self.ny + q[1]] = 1
        pkt.append(zug[-1])
        for (i, j), (k, l) in zip(zug, zug[1:]):
            f = self.hz if j == l else self.vt
            f[i * self.ny + j] = f[k * self.ny + l] = 1
        return [(x * R, y * R) for x, y in pkt], g

    def _frei(self, x, y, w, h):
        if x < 6 or y < 6 or x + w > self.w - 6 or y + h > self.h - 6:
            return False
        for i in range(max(0, math.ceil((x - 5) / R)), math.floor((x + w + 5) / R) + 1):
            for j in range(max(0, math.ceil((y - 4) / R)), math.floor((y + h + 4) / R) + 1):
                q = i * self.ny + j
                if q >= len(self.zu) or self.zu[q] or self.hz[q] or self.vt[q]:
                    return False
        return all(x + w + 8 < a or a + c + 8 < x or y + h + 4 < b or b + d + 4 < y for a, b, c, d in self.texte.values())

    def beschrifte(self, key, zug, w, h):
        """Sucht neben dem Linienzug Platz fuer w x h. Bevorzugt die Mitte des laengsten Stuecks."""
        kand = []
        gesamt = sum(abs(a[0] - b[0]) + abs(a[1] - b[1]) for a, b in zip(zug, zug[1:]))
        for s, ((x1, y1), (x2, y2)) in enumerate(zip(zug, zug[1:])):
            lang = abs(x2 - x1) + abs(y2 - y1)
            if x1 == x2:
                o, u = min(y1, y2), max(y1, y2)
                for y in range(int(o) - 0, int(u - h) + 11, 5):
                    ab = abs((y + h / 2) - (o + u) / 2) + (gesamt - lang) * 0.15
                    kand.append((ab, x1 + 15, y, 'l', x1, y + h / 2))
                    kand.append((ab + 2, x1 - 15 - w, y, 'r', x1, y + h / 2))
            else:
                li, re = min(x1, x2), max(x1, x2)
                for x in range(int(li) - 0, int(re - w) + 11, 5):
                    ab = abs((x + w / 2) - (li + re) / 2) + (gesamt - lang) * 0.15
                    kand.append((ab, x, y1 - 12 - h, 'm', x + w / 2, y1))
                    kand.append((ab + 3, x, y1 + 12, 'm', x + w / 2, y1))
        for ab, x, y, an, px, py in sorted(kand):
            if self._frei(x, y, w, h):
                self.texte[key] = (x, y, w, h)
                self._fuell(self.zu, x - 4, y - 3, x + w + 4, y + h + 3)
                a, b = self._nummer_platz(zug, px, py)
                return dict(x=x, y=y, w=w, h=h, an=an, px=a, py=b), ab
        return None, 400

    def _nummer_platz(self, zug, px, py):
        """Nummer sitzt auf der Linie, neben dem Text, nicht am Pfeil und nicht auf einer Kreuzung."""
        best, wert = (px, py), 1e9
        anfang, ende = zug[0], zug[-1]
        for (x1, y1), (x2, y2) in zip(zug, zug[1:]):
            n = max(1, int((abs(x2 - x1) + abs(y2 - y1)) // 5))
            for t in range(n + 1):
                x, y = x1 + (x2 - x1) * t / n, y1 + (y2 - y1) * t / n
                v = abs(x - px) + abs(y - py)
                if abs(x - ende[0]) + abs(y - ende[1]) < 28:
                    v += 200
                if abs(x - anfang[0]) + abs(y - anfang[1]) < 14:
                    v += 120
                i, j = round(x / R), round(y / R)
                if self.hz[i * self.ny + j] and self.vt[i * self.ny + j] and not self.ecke[i * self.ny + j]:
                    v += 60
                if v < wert:
                    best, wert = (x, y), v
        return best


def loese(w, h, kaesten, linien, sperren=(), versuche=10, rng=None):
    """linien: [(key, a, b, tw, th)]. Gibt (Wertung, {key: (zug, text)}) zurueck."""
    rng = rng or random.Random(1)

    def gerade(l):
        a, b = kaesten[l[1]], kaesten[l[2]]
        ueb = max(min(a[0] + a[2], b[0] + b[2]) - max(a[0], b[0]), min(a[1] + a[3], b[1] + b[3]) - max(a[1], b[1]))
        return (0 if ueb > 30 else 1, abs(a[0] + a[2] / 2 - b[0] - b[2] / 2) + abs(a[1] + a[3] / 2 - b[1] - b[3] / 2))
    grund = sorted(linien, key=gerade)
    bester = (1e9, None)
    for v in range(versuche):
        folge = list(grund)
        if v:
            for _ in range(1 + v // 2):
                i, j = rng.randrange(len(folge)), rng.randrange(len(folge))
                folge[i], folge[j] = folge[j], folge[i]
        f, wert, erg = Flaeche(w, h, kaesten, sperren), 0, {}
        for key, a, b, tw, th in folge:
            r = f.verlege(a, b)
            if not r:
                wert += 3000
                erg[key] = None
                continue
            zug, g = r
            t, ab = (None, 0) if not tw else f.beschrifte(key, zug, tw, th)
            wert += g + (1500 if tw and not t else ab * 0.05) + 6 * (len(zug) - 2)
            erg[key] = (zug, t)
            if wert >= bester[0]:
                break
        if wert < bester[0]:
            bester = (wert, erg)
        if bester[0] < 15 * len(linien):
            break
    return bester


def _proxy(w, reihen, pos, linien, mass, lueckey):
    """Schnelle Schaetzung fuer die Suche: Laenge, Kreuzungen, Kaesten im Weg, Platz fuer Text."""
    kosten, strecken = 0, []
    zr = {k: r for r, reihe in enumerate(reihen) for k in reihe}
    last = {}
    for key, a, b, tw, th in linien:
        xa, ya, wa, ha = pos[a]
        xb, yb, wb, hb = pos[b]
        ra, rb = zr[a], zr[b]
        ueb = min(xa + wa, xb + wb) - max(xa, xb)
        if ra == rb:
            li, re = (a, b) if xa < xb else (b, a)
            frei = pos[re][0] - pos[li][0] - pos[li][2]
            dazw = sum(1 for k in reihen[ra] if pos[li][0] < pos[k][0] < pos[re][0])
            kosten += frei / 10 + dazw * 45 + (0 if frei >= tw + 28 else 75)
            p, q = (pos[li][0] + pos[li][2], ya + 30), (pos[re][0], yb + 30)
        else:
            o, u = (a, b) if ra < rb else (b, a)
            d = abs(ra - rb)
            kosten += d * 9 + (d - 1) * 14
            if ueb < 40:
                kosten += 20 + (40 - ueb) / 12
                xo, xu = pos[o][0] + pos[o][2] / 2, pos[u][0] + pos[u][2] / 2
            else:
                xo = xu = (max(xa, xb) + min(xa + wa, xb + wb)) / 2
            p, q = (xo, pos[o][1] + pos[o][3]), (xu, pos[u][1])
            for r in range(min(ra, rb) + 1, max(ra, rb)):
                xm = xo + (xu - xo) * (r - min(ra, rb)) / d
                for k in reihen[r]:
                    if pos[k][0] - 12 < xm < pos[k][0] + pos[k][2] + 12:
                        kosten += 16
            last[min(ra, rb)] = last.get(min(ra, rb), 0) + tw + 40
        strecken.append((p, q, a, b))
    for r, s in last.items():
        if s > w * 0.95:
            kosten += (s - w * 0.95) / 8
    for i in range(len(strecken)):
        p, q, a, b = strecken[i]
        for j in range(i):
            s, t, c, d = strecken[j]
            d1 = (q[0] - p[0]) * (s[1] - p[1]) - (q[1] - p[1]) * (s[0] - p[0])
            d2 = (q[0] - p[0]) * (t[1] - p[1]) - (q[1] - p[1]) * (t[0] - p[0])
            if d1 * d2 < 0:
                d3 = (t[0] - s[0]) * (p[1] - s[1]) - (t[1] - s[1]) * (p[0] - s[0])
                d4 = (t[0] - s[0]) * (q[1] - s[1]) - (t[1] - s[1]) * (q[0] - s[0])
                if d3 * d4 < 0:
                    kosten += 20
    return kosten


def _setze(w, reihen, versatz, mass, lx, ly, zonen, kopf):
    """Reihen zu Rechtecken. versatz: Wunsch-x je Kasten. Gibt pos, Hoehe, Zonengrenzen oder None."""
    pos, y, grenzen, r = {}, kopf, [], 0
    for z, anz in enumerate(zonen):
        oben = y if z else 0
        if z:
            y += kopf
        for _ in range(anz):
            reihe = reihen[r]
            if sum(mass[k][0] for k in reihe) + lx * (len(reihe) - 1) > w - 2 * rand(w):
                return None
            x = rand(w)
            rest = [sum(mass[k][0] + lx for k in reihe[i + 1:]) for i in range(len(reihe))]
            hoch = max([mass[k][1] for k in reihe], default=0)
            for i, k in enumerate(reihe):
                x = _klemm(versatz[k], x, w - rand(w) - rest[i] - mass[k][0]) // R * R
                pos[k] = (int(x), int(y), mass[k][0], mass[k][1])
                x += mass[k][0] + lx
            y += hoch + ly
            r += 1
        y = y - ly + 40
        grenzen.append((oben, y - 20))
    li, re = min(p[0] for p in pos.values()), max(p[0] + p[2] for p in pos.values())
    mitte = int(((w - li - re) / 2) // R * R)
    pos = {k: (p[0] + mitte, *p[1:]) for k, p in pos.items()}
    return pos, (y - 20 + R - 1) // R * R, grenzen


def ordne(w, zonen, mass, linien, lx, ly, kopf, spalten, such=9000, kand=10, starts=6, saat=1, warm=None, sperre=None, extra=1):
    """Sucht Reihen und x-Lagen. zonen: Liste von Klassenlisten, von oben nach unten."""
    rng = random.Random(saat)
    pool = []
    for s in range(starts):
        reihen, anz = [], []
        for zone in zonen:
            ks = list(zone)
            rng.shuffle(ks)
            n = max(1, math.ceil(len(ks) / spalten)) + (rng.randrange(extra + 1) if len(ks) > 1 else 0)
            rr = [[] for _ in range(n)]
            for k in ks:
                off = [q for q in rr if sum(mass[m][0] + lx for m in q) + mass[k][0] <= w - 2 * rand(w) and len(q) < spalten + 1]
                if not off:
                    rr.append([])
                    off = [rr[-1]]
                rng.choice(off).append(k)
            rr = [q for q in rr if q]
            reihen += rr
            anz.append(len(rr))
        versatz = {k: rng.randrange(rand(w), max(rand(w) + 1, w - rand(w) - mass[k][0]), R) for z in zonen for k in z}
        if warm and s == 0:
            reihen, anz, versatz = [list(q) for q in warm[0]], list(warm[1]), dict(warm[2])
        st = _setze(w, reihen, versatz, mass, lx, ly, anz, kopf)
        if not st:
            continue
        # kleinere Hoehe ist auch etwas wert
        wert = _proxy(w, reihen, st[0], linien, mass, ly) + st[1] / 14
        best = (wert, [list(q) for q in reihen], dict(versatz))
        temp = 30.0
        zr = [z for z, a in enumerate(anz) for _ in range(a)]
        for it in range(such):
            temp = 30.0 * (1 - it / such) + 0.3
            nr, nv = [list(q) for q in reihen], versatz
            art = rng.random()
            r1 = rng.randrange(len(nr))
            if art < 0.35:
                k = rng.choice(nr[r1]) if nr[r1] else None
                if not k:
                    continue
                nv = dict(versatz)
                # Mitte eines Nachbarn oder ein kleiner Schritt
                nb = [l[2] if l[1] == k else l[1] for l in linien if k in (l[1], l[2])]
                if nb and rng.random() < 0.6:
                    q = st[0][rng.choice(nb)]
                    nv[k] = q[0] + (q[2] - mass[k][0]) // 2
                else:
                    nv[k] = _klemm(versatz[k] + rng.choice((-120, -60, -30, 30, 60, 120)), rand(w), w - rand(w) - mass[k][0])
            elif art < 0.7 and len(nr[r1]) > 1:
                i, j = rng.sample(range(len(nr[r1])), 2)
                nr[r1][i], nr[r1][j] = nr[r1][j], nr[r1][i]
                nv = dict(versatz)
                a, b = nr[r1][i], nr[r1][j]
                nv[a], nv[b] = versatz[b], versatz[a]
            else:
                gl = [r for r in range(len(nr)) if zr[r] == zr[r1]]
                r2 = rng.choice(gl)
                if r1 == r2 or not nr[r1]:
                    continue
                k = nr[r1].pop(rng.randrange(len(nr[r1])))
                if rng.random() < 0.6 and nr[r2]:
                    m = nr[r2].pop(rng.randrange(len(nr[r2])))
                    nr[r1].insert(rng.randrange(len(nr[r1]) + 1), m)
                nr[r2].insert(rng.randrange(len(nr[r2]) + 1), k)
                if not nr[r1]:
                    continue
            nst = _setze(w, nr, nv, mass, lx, ly, anz, kopf)
            if not nst:
                continue
            nw = _proxy(w, nr, nst[0], linien, mass, ly) + nst[1] / 14
            if nw < wert or rng.random() < math.exp((wert - nw) / temp):
                reihen, versatz, st, wert = nr, nv, nst, nw
                if wert < best[0]:
                    best = (wert, [list(q) for q in reihen], dict(versatz))
                    pool.append((wert, best[1], best[2], anz))
        pool.append((best[0], best[1], best[2], anz))
    pool.sort(key=lambda p: p[0])
    gesehen, ergebnis = set(), None
    for wert, reihen, versatz, anz in pool:
        sig = tuple(tuple(q) for q in reihen)
        if sum(1 for g in gesehen if g[0] == sig) >= 2:
            continue
        pos, h, grenzen = _setze(w, reihen, versatz, mass, lx, ly, anz, kopf)
        voll = (sig, tuple(sorted((k, p[0]) for k, p in pos.items())))
        if voll in gesehen:
            continue
        gesehen.add(voll)
        sp = sperre(grenzen) if sperre else ()
        g, erg = loese(w, h, pos, linien, sp, 10, rng)
        g += h / 12
        if not ergebnis or g < ergebnis[0]:
            ergebnis = (g, pos, h, grenzen, erg, (reihen, anz, versatz))
        if len(gesehen) >= kand:
            break
    return ergebnis
