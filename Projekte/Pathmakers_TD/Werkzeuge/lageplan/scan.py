"""Liest die C#-Skripte und sammelt: welche Klasse benutzt welche, womit, in welcher Zeile.

Kein echter Compiler. Er kennt Felder, lokale Variablen, Parameter, Instance-Zugriffe,
Aufrufketten (GetRig(x).GetBuildGrid().SetContent(...)), Events, Vererbung, new und Instantiate.
"""
import os
import re
import subprocess
from collections import defaultdict

ID = r'[A-Za-z_]\w*'
TYP = r'[A-Za-z_][\w.]*(?:<[^;(){}=]*?>)?(?:\[\]|\?)?'
MOD = r'(?:(?:public|private|protected|internal|static|readonly|override|abstract|virtual|async|const|event)\s+)'
HOLT = {'GetComponent', 'GetComponentInParent', 'GetComponentInChildren', 'FindFirstObjectByType', 'FindAnyObjectByType'}
KEIN_TYP = {'return', 'new', 'else', 'in', 'out', 'case', 'await', 'throw', 'var', 'using', 'namespace', 'if', 'yield', 'is', 'goto', 'typeof', 'ref', 'params'}


def ohne_kommentare(s):
    leer = lambda m: re.sub(r'[^\n]', ' ', m.group(0))
    s = re.sub(r'/\*.*?\*/', leer, s, flags=re.S)
    return re.sub(r'//[^\n]*', leer, s)


def kern(t, klassen):
    """Aus 'Rig[]', 'List<Monster>', 'IReadOnlyList<Rig>' wird der Klassenname."""
    if not t:
        return None
    for w in reversed(re.findall(r'\w+', t)):
        if w in klassen:
            return w
    return None


def klammer_zu(s, i, auf='(', zu=')'):
    tiefe = 0
    while i < len(s):
        if s[i] == auf:
            tiefe += 1
        elif s[i] == zu:
            tiefe -= 1
            if tiefe == 0:
                return i + 1
        i += 1
    return len(s)


class Scan:
    def __init__(self, wurzel):
        self.wurzel = os.path.abspath(wurzel)
        self.datei, self.code = {}, {}
        for d, _, ff in os.walk(self.wurzel):
            for f in sorted(ff):
                if f.endswith('.cs'):
                    p = os.path.join(d, f)
                    k = f[:-3]
                    if k in self.datei:
                        raise SystemExit('FEHLER: Zwei Skripte heissen gleich: %s' % k)
                    self.datei[k] = os.path.relpath(p, self.wurzel).replace('\\', '/')
                    self.code[k] = ohne_kommentare(open(p, encoding='utf-8-sig').read())
        self.klassen = set(self.datei)
        self.enums = {k for k, s in self.code.items() if re.search(r'\benum\s+' + k + r'\b', s)}
        self.glied, self.basis = {}, {}
        for k, s in self.code.items():
            self._glieder(k, s)
        # (a, b) -> {name: (zeile, art)}   art: ruf, event, erbt, new, instantiate, name
        self.kanten = defaultdict(dict)
        for k, s in self.code.items():
            self._lies(k, s)

    # ---- was hat eine Klasse: Felder, Eigenschaften, Methoden mit Rueckgabetyp
    def _glieder(self, k, s):
        g = {}
        for m in re.finditer(r'(?:' + MOD + r')+(' + TYP + r')\s+(' + ID + r')\s*(\(|;|=|\{|=>)', s):
            if m.group(1) not in KEIN_TYP:
                g.setdefault(m.group(2), kern(m.group(1), self.klassen))
        if re.search(r'\binterface\s+' + k + r'\b', s):
            for m in re.finditer(r'(?m)^\s*(?:event\s+)?(' + TYP + r')\s+(' + ID + r')\s*(?:\(|;|\{)', s):
                if m.group(1) not in KEIN_TYP and m.group(1) != 'interface':
                    g.setdefault(m.group(2), kern(m.group(1), self.klassen))
        self.glied[k] = g
        m = re.search(r'\b(?:class|interface)\s+' + k + r'\s*:\s*([^\n{]+)', s)
        self.basis[k] = [t for t in re.findall(r'\w+', m.group(1)) if t in self.klassen] if m else []

    def typ_von(self, k, name):
        while k:
            if name in self.glied.get(k, {}):
                return self.glied[k][name]
            k = self.basis[k][0] if self.basis.get(k) else None
        return None

    def _merke(self, a, b, name, pos, art):
        if a == b or b not in self.klassen:
            return
        zeile = self.code[a].count('\n', 0, pos) + 1
        alt = self.kanten[(a, b)].get(name)
        if not alt or (alt[1] == 'ruf' and art == 'event'):
            self.kanten[(a, b)][name] = (zeile, art)

    def _lies(self, k, s):
        var = {}
        for m in re.finditer(r'\b(' + TYP + r')\s+(' + ID + r')\s*(?=[,)=;]|in\b)', s):
            if m.group(1) in KEIN_TYP or m.group(2) in KEIN_TYP:
                continue
            t = kern(m.group(1), self.klassen)
            if t or m.group(2) not in var:
                var[m.group(2)] = t or var.get(m.group(2))
        for m in re.finditer(r'\bvar\s+(' + ID + r')\s*=\s*Instantiate\((' + ID + r')', s):
            var[m.group(1)] = self.typ_von(k, m.group(2)) or var.get(m.group(2))
        for b in self.basis[k]:
            self._merke(k, b, 'erbt', s.index('class ' + k), 'erbt')
        for m in re.finditer(r'\bnew\s+(' + ID + r')\s*\(', s):
            self._merke(k, m.group(1), 'new ' + m.group(1) + '()', m.start(), 'new')
        for m in re.finditer(r'\bInstantiate\((' + ID + r')', s):
            t = var.get(m.group(1)) or self.typ_von(k, m.group(1))
            if t:
                self._merke(k, t, 'Instantiate()', m.start(), 'instantiate')
        for m in re.finditer(r'(?<![\w.])(' + ID + r')', s):
            self._kette(k, s, m, var)
        for t in self.klassen - {k}:
            if (k, t) not in self.kanten:
                m = re.search(r'\b' + t + r'\b', s)
                if m:
                    self._merke(k, t, t, m.start(), 'name')

    def _kette(self, k, s, m, var):
        name, i = m.group(1), m.end()
        if name in KEIN_TYP:
            return
        if name in self.klassen and name not in var:
            typ = name
        else:
            typ = var.get(name) or self.typ_von(k, name)
            g = re.match(r'<\s*(\w+)\s*>', s[i:])
            if g:
                if name in HOLT:
                    typ = g.group(1)
                i += g.end()
            if s[i:i + 1] == '(':
                i = klammer_zu(s, i)
        letzte = typ
        for _ in range(12):
            while s[i:i + 1] == '[':
                i = klammer_zu(s, i, '[', ']')
            p = re.match(r'\s*\??\.\s*(' + ID + r')', s[i:])
            if not p:
                return
            glied, pos = p.group(1), i + p.start(1)
            i += p.end()
            g = re.match(r'<\s*(\w+)\s*>', s[i:])
            if g:
                i += g.end()
            ruf = s[i:i + 1] == '('
            if ruf:
                i = klammer_zu(s, i)
            event = bool(re.match(r'\s*\+=', s[i:]))
            ab = bool(re.match(r'\s*-=', s[i:]))
            if glied == 'OnValueChanged' and event and letzte:
                self._merke(k, letzte, glied, pos, 'event')
            if glied == 'Instance':
                continue
            if typ in self.klassen and not ab:
                letzte = typ
                bekannt = glied in self.glied[typ] or self.typ_von(typ, glied)
                if typ in self.enums:
                    self._merke(k, typ, glied, pos, 'name')
                elif bekannt or glied in ('transform', 'IsOwner', 'IsSpawned', 'NetworkObject', 'StartCoroutine'):
                    self._merke(k, typ, glied + '()' if ruf else glied, pos, 'event' if event else 'ruf')
            typ = g.group(1) if g and glied in HOLT else (self.typ_von(typ, glied) if typ else None)

    def hat_feld(self, k, feld):
        return bool(re.search(r'\b' + re.escape(feld) + r'\b', self.code.get(k, '')))

    def zeilen(self, k):
        return self.code[k].count('\n')

    def stand(self):
        """Version und Commit aus git. Ohne git steht dort 'unbekannt'."""
        def git(*a):
            return subprocess.run(['git', '-C', self.wurzel, *a], capture_output=True, text=True, encoding='utf-8').stdout.strip()
        try:
            h, datum, text = git('log', '-1', '--format=%h|%ad|%s', '--date=format:%d.%m.%Y').split('|', 2)
            v = re.search(r'V\s*[\d.]+', text)
            offen = bool(git('status', '--porcelain', '--', '.'))
            return dict(commit=h, datum=datum, version=v.group(0) if v else 'ohne Nummer', offen=offen)
        except Exception:
            return dict(commit='unbekannt', datum='', version='unbekannt', offen=False)


if __name__ == '__main__':
    import sys
    sc = Scan(sys.argv[1])
    print(len(sc.klassen), 'Skripte,', len(sc.kanten), 'Paare', sc.stand())
    for (a, b), v in sorted(sc.kanten.items()):
        if b != 'GameLog' and b not in sc.enums:
            print(a, '>', b, ' '.join('%s:%d%s' % (n, z, '' if art == 'ruf' else '[' + art + ']') for n, (z, art) in v.items()))
