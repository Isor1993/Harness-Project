"""Oeffnet index.html unsichtbar in Edge, klickt alles wirklich an und misst jede Ansicht.

    python pruefe_seite.py            Klicks und Messung bei 1400, 720 und 390 px
    python pruefe_seite.py --bilder   dazu Bildschirmfotos nach _bilder/
    python pruefe_seite.py --breite=720   nur eine Breite; drei Laeufe koennen gleichzeitig laufen
"""
import base64
import json
import os
import shutil
import socket
import struct
import subprocess
import sys
import tempfile
import time
import urllib.request

HIER = os.path.dirname(os.path.abspath(__file__))
EDGE = r'C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe'
PORT = 9333


class Tab:
    def __init__(self, url):
        rest = url.split('://')[1]
        host, pfad = rest.split('/', 1)
        h, p = host.split(':')
        self.s = socket.create_connection((h, int(p)), 60)
        self.s.sendall((f'GET /{pfad} HTTP/1.1\r\nHost: {host}\r\nUpgrade: websocket\r\nConnection: Upgrade\r\n'
                        f'Sec-WebSocket-Key: {base64.b64encode(os.urandom(16)).decode()}\r\nSec-WebSocket-Version: 13\r\n\r\n').encode())
        self.puf = b''
        while b'\r\n\r\n' not in self.puf:
            self.puf += self.s.recv(4096)
        self.puf = self.puf.split(b'\r\n\r\n', 1)[1]
        self.n, self.ereignis = 0, []

    def _lies(self, n):
        while len(self.puf) < n:
            self.puf += self.s.recv(1 << 20)
        a, self.puf = self.puf[:n], self.puf[n:]
        return a

    def _nachricht(self):
        daten = b''
        while True:
            a, b = self._lies(2)
            n = b & 127
            n = struct.unpack('>H', self._lies(2))[0] if n == 126 else struct.unpack('>Q', self._lies(8))[0] if n == 127 else n
            daten += self._lies(n)
            if a & 128:
                return json.loads(daten)

    def ruf(self, m, **p):
        self.n += 1
        d = json.dumps(dict(id=self.n, method=m, params=p)).encode()
        k = os.urandom(4)
        kopf = bytes([129]) + (bytes([128 | len(d)]) if len(d) < 126 else bytes([254]) + struct.pack('>H', len(d)))
        self.s.sendall(kopf + k + bytes(c ^ k[i % 4] for i, c in enumerate(d)))
        while True:
            r = self._nachricht()
            if r.get('id') == self.n:
                if 'error' in r:
                    raise RuntimeError(f'{m}: {r["error"]}')
                return r['result']
            self.ereignis.append(r)

    def js(self, t):
        r = self.ruf('Runtime.evaluate', expression=t, returnByValue=True, awaitPromise=True)
        if 'exceptionDetails' in r:
            raise RuntimeError(json.dumps(r['exceptionDetails'])[:600])
        return r['result'].get('value')

    def breite(self, w, h=900):
        self.ruf('Emulation.setDeviceMetricsOverride', width=w, height=h, deviceScaleFactor=1, mobile=w < 640)

    def klick(self, sel, n=0):
        p = self.js(f'''(async()=>{{const a=[...document.querySelectorAll({json.dumps(sel)})].filter(x=>x.getClientRects().length)[{n}];if(!a)return null;
          let r=a.getBoundingClientRect();const o=document.querySelector('#ruf'),u=o.hidden?innerHeight:o.getBoundingClientRect().top;
          if(!o.contains(a)&&(r.top<0||r.bottom>u)){{scrollBy(0,r.top-120)}}else if(o.contains(a))a.scrollIntoView({{block:'nearest'}});
          await new Promise(f=>setTimeout(f,30));r=a.getBoundingClientRect();
          const x=r.left+Math.min(r.width/2,60),y=r.top+Math.min(r.height/2,18),e=document.elementFromPoint(x,y);return [x,y,!!e&&(a.contains(e)||e.contains(a))]}})()''')
        if not p:
            raise RuntimeError('nicht sichtbar: ' + sel)
        if not p[2]:
            raise RuntimeError('verdeckt: ' + sel)
        for t in ('mouseMoved', 'mousePressed', 'mouseReleased'):
            self.ruf('Input.dispatchMouseEvent', type=t, x=p[0], y=p[1], button='left' if t != 'mouseMoved' else 'none', clickCount=0 if t == 'mouseMoved' else 1)
        time.sleep(.03)

    def taste(self, key, code, vk):
        for t in ('keyDown', 'keyUp'):
            self.ruf('Input.dispatchKeyEvent', type=t, key=key, code=code, windowsVirtualKeyCode=vk, **({'text': '\r'} if key == 'Enter' and t == 'keyDown' else {}))
        time.sleep(.03)

    def foto(self, name, voll=True):
        if voll:
            w = self.js('innerWidth')
            self.breite(w, min(self.js('document.body.scrollHeight'), 7000))
            time.sleep(.15)
        d = self.ruf('Page.captureScreenshot', format='png')
        if voll:
            self.breite(w)
        os.makedirs(os.path.join(HIER, '_bilder'), exist_ok=True)
        open(os.path.join(HIER, '_bilder', name + '.png'), 'wb').write(base64.b64decode(d['data']))


# Misst in jedem sichtbaren Bild: Text gegen Text, Text gegen Linie, Text im Kasten, Kasten gegen Kasten, Schriftgroesse
MESS = r'''(()=>{const aus=[];let klein=99;
const hit=(a,b,p=0)=>a.x<b.x+b.w-p&&b.x<a.x+a.w-p&&a.y<b.y+b.h-p&&b.y<a.y+a.h-p;
document.querySelectorAll('svg.map').forEach(s=>{if(!s.getClientRects().length)return;
 const f=s.getBoundingClientRect().width/s.viewBox.baseVal.width,bb=e=>{const r=e.getBBox();return{x:r.x,y:r.y,w:r.width,h:r.height}};
 const name=(s.closest('section')||{}).id+' '+s.getAttribute('aria-label');
 const T=[...s.querySelectorAll('text')].filter(t=>t.textContent&&t.getClientRects().length).map(t=>{const r=bb(t),fs=+t.getAttribute('font-size');klein=Math.min(klein,fs*f);
   return{r:{x:r.x,y:r.y+r.h*.18,w:r.w,h:r.h*.66},t:t.textContent,k:t.closest('.nd'),l:t.closest('.lk'),num:!!t.closest('.num'),off:!!t.closest('.off')}});
 const V=s.viewBox.baseVal;
 T.forEach((a,i)=>{if(a.r.x<0||a.r.x+a.r.w>V.width||a.r.y+a.r.h>V.height)aus.push(name+': ausserhalb '+a.t);
  for(let j=0;j<i;j++)if(hit(a.r,T[j].r)&&!(a.num!==T[j].num&&a.off!==T[j].off))aus.push(name+': Text auf Text '+a.t+' | '+T[j].t)});
 const B=[...s.querySelectorAll('.nd')].map(g=>({r:bb(g.querySelector('.box')),o:g.querySelector('.own')&&bb(g.querySelector('.own')),g}));
 B.forEach((b,i)=>{for(let j=0;j<i;j++)if(hit(b.r,B[j].r))aus.push(name+': Kasten auf Kasten');
  T.forEach(t=>{if(t.k===b.g){const r=t.r;if(r.x<b.r.x+4||r.x+r.w>b.r.x+b.r.w-4||r.y<b.r.y||r.y+r.h>b.r.y+b.r.h-2)aus.push(name+': Text ragt aus Kasten '+t.t);
    if(b.o&&hit(r,b.o)&&(r.x<b.o.x+2||r.x+r.w>b.o.x+b.o.w-2||r.y<b.o.y||r.y+r.h>b.o.y+b.o.h))aus.push(name+': Text ragt aus Feld '+t.t)}
   else if(t.l&&hit(t.r,b.r)&&!t.num)aus.push(name+': Linientext auf Kasten '+t.t)})});
 const L=[...s.querySelectorAll('.lk')].map(g=>({g,p:g.querySelector('.l')}));
 L.forEach(l=>{const n=l.p.getTotalLength();let b=0;for(let q=0;q<=n;q+=4){const p=l.p.getPointAtLength(q);
  T.forEach(t=>{if(!t.num&&!t.k&&p.x>t.r.x&&p.x<t.r.x+t.r.w&&p.y>t.r.y&&p.y<t.r.y+t.r.h)aus.push(name+': Linie '+l.g.dataset.k+' durch Text '+t.t)});
  B.forEach(x=>{if(p.x>x.r.x+3&&p.x<x.r.x+x.r.w-3&&p.y>x.r.y+3&&p.y<x.r.y+x.r.h-3)b++})}
  if(b)aus.push(name+': Linie '+l.g.dataset.k+' durch Kasten')});
});
if(document.documentElement.scrollWidth>innerWidth+1)aus.push('Seite ist breiter als das Fenster: '+location.hash);
return{aus:[...new Set(aus)],klein}})()'''


def main():
    sys.stdout.reconfigure(encoding='utf-8', errors='replace')
    fotos = '--bilder' in sys.argv
    nur = [int(a.split('=')[1]) for a in sys.argv if a.startswith('--breite=')]
    breiten = nur or [1400, 720, 390]
    port = PORT + (nur[0] if nur else 0)
    prof = tempfile.mkdtemp(prefix='_profil', dir=HIER)
    seite = 'file:///' + os.path.join(HIER, 'index.html').replace('\\', '/').replace(' ', '%20')
    pr = subprocess.Popen([EDGE, '--headless=new', '--no-first-run', '--disable-extensions', '--disable-background-networking', '--disable-background-timer-throttling', '--disable-renderer-backgrounding', '--disable-backgrounding-occluded-windows', '--disable-features=CalculateNativeWinOcclusion', f'--remote-debugging-port={port}', f'--user-data-dir={prof}', 'about:blank'],
                          stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    funde, klicks, wenigste = [], 0, {}
    try:
        for _ in range(60):
            try:
                l = json.load(urllib.request.urlopen(f'http://127.0.0.1:{port}/json'))
                ziel = [q for q in l if q['type'] == 'page']
                if ziel:
                    break
            except OSError:
                pass
            time.sleep(.25)
        t = Tab(ziel[0]['webSocketDebuggerUrl'])
        for d in ('Page', 'Runtime', 'Log'):
            t.ruf(d + '.enable')
        for w in breiten:
            t.breite(w)
            t.ruf('Page.navigate', url='about:blank')
            t.ruf('Page.navigate', url=seite)
            time.sleep(.8)
            da = lambda: t.js("[...document.querySelectorAll('.view.on,#ganzes.on')].map(x=>x.id).join()")

            def soll(x, was):
                if da() != x:
                    funde.append(f'{w}: {was}: erwartet {x}, sichtbar {da()}')

            def miss(wo):
                r = t.js(MESS)
                wenigste[w] = min(wenigste.get(w, 99), r['klein'])
                funde.extend(f'{w} {wo}: {q}' for q in r['aus'])
            soll('ganzes', 'Start')
            miss('ganzes')
            if fotos:
                t.foto(f'{w}_ganzes')
            for i in range(t.js("document.querySelectorAll('#ganzes svg.w a').length")):
                zl = t.js(f"[...document.querySelectorAll('#ganzes a.nd')].filter(x=>x.getClientRects().length)[{i}].getAttribute('href').slice(1)")
                t.klick('#ganzes a.nd', i)
                soll(zl, 'Klick auf System')
                ansichten = t.js(f"[...document.querySelectorAll('#{zl} .tabs a')].map(a=>a.getAttribute('href').slice(1))") or [zl]
                for nr, v in enumerate(ansichten):
                    if nr:
                        t.klick(f'.view.on .tabs a[href="#{v}"]')
                        soll(v, 'Reiter')
                    klicks += ansicht(t, v, w, miss, funde, fotos)
                if i % 2:
                    t.js('history.back()')
                    time.sleep(.15)
                    if len(ansichten) > 1:
                        soll(ansichten[-2], 'Zurueck-Taste')
                        t.klick('.view.on .zurueck')
                else:
                    t.klick('.view.on .zurueck')
                soll('ganzes', 'zurueck zum Ganzen')
                klicks += 3
            t.klick('.mlink')
            soll('muster', 'Muster')
            klicks += ansicht(t, 'muster', w, miss, funde, fotos)
            # Suche: jede Klasse ueber die Tastatur
            namen = t.js("[...document.querySelectorAll('svg.map .nd[data-c],li[data-c]')].map(x=>x.dataset.c)")
            namen = sorted(set(namen))
            if len(namen) < 90:
                funde.append(f'nur {len(namen)} Klassen auf der Seite')
            for k in namen:
                t.klick('#suche')
                t.ruf('Input.insertText', text=k)
                if t.js("document.querySelector('#treffer button.an code').textContent") != k:
                    funde.append(f'{w}: Suche {k}: erster Treffer falsch')
                if namen.index(k) % 2:
                    t.taste('Enter', 'Enter', 13)
                else:
                    t.klick('#treffer button')
                ok = t.js(f"(()=>{{const h=[...document.querySelectorAll('.on .hit')].filter(x=>x.getClientRects().length);return h.length&&h.every(x=>x.dataset.c==='{k}')&&h.some(x=>{{const r=x.getBoundingClientRect();return r.bottom>0&&r.top<innerHeight}})}})()")
                if not ok:
                    funde.append(f'{w}: Suche {k}: kein sichtbarer Treffer')
                klicks += 2
            # Direktlink
            t.ruf('Page.navigate', url='about:blank')
            t.ruf('Page.navigate', url=seite + '#mine')
            time.sleep(.6)
            soll('mine', 'Direktlink')
        # ohne Skript
        t.ruf('Emulation.setScriptExecutionDisabled', value=True)
        for w in breiten:
            t.breite(w)
            t.ruf('Page.navigate', url='about:blank')
            t.ruf('Page.navigate', url=seite)
            time.sleep(.5)
            if fotos:
                t.foto(f'{w}_ohne_skript', False)
        for q in t.ereignis:
            if q.get('method') == 'Runtime.exceptionThrown' or q.get('method') == 'Log.entryAdded' and q['params']['entry']['level'] in ('error', 'warning') \
                    or q.get('method') == 'Runtime.consoleAPICalled' and q['params']['type'] in ('error', 'warning'):
                funde.append('Konsole: ' + json.dumps(q['params'])[:300])
    finally:
        try:
            t.ruf('Browser.close')
        except Exception:
            pr.terminate()
        try:
            pr.wait(8)
        except subprocess.TimeoutExpired:
            pr.terminate()
        time.sleep(.8)
        shutil.rmtree(prof, ignore_errors=True)
    print(f'{klicks} Klicks und Eingaben, kleinste Schrift im Bild: ' + ', '.join(f'{w} px: {v:.1f}' for w, v in wenigste.items()))
    print(f'{len(funde)} Funde')
    for f in funde:
        print('  ' + f)
    return 1 if funde else 0


def ansicht(t, v, w, miss, funde, fotos):
    """Alle Schritte und alle Kaesten einer Ansicht anklicken."""
    n = 0
    miss(v)
    if fotos:
        t.foto(f'{w}_{v}')
    if w >= 640:
        for i in range(1, t.js("document.querySelectorAll('.view.on .bar button').length")):
            t.klick('.view.on .bar button', i)
            st = t.js("(()=>{const v=document.querySelector('.view.on');return [v.querySelectorAll('.breit svg:not([style]) .lk:not(.off)').length,v.querySelector('.bar [aria-pressed=true]').textContent]})()")
            if not st[0] or not st[1].startswith(str(i)):
                funde.append(f'{w} {v}: Schritt {i} wirkt nicht')
            miss(f'{v} Schritt {i}')
            if fotos and i == 1:
                t.foto(f'{w}_{v}_s1')
            n += 1
        t.klick('.view.on .bar button', 0)
    for i in range(t.js("[...document.querySelectorAll('.view.on svg .nd')].filter(x=>x.getClientRects().length).length")):
        k = t.js(f"[...document.querySelectorAll('.view.on svg .nd')].filter(x=>x.getClientRects().length)[{i}].dataset.c")
        t.klick('.view.on svg .nd', i)
        o = t.js("(()=>{const r=document.querySelector('#ruf');return r.hidden?null:r.querySelector('h3').textContent})()")
        if o != k:
            funde.append(f'{w} {v}: Kasten {k} oeffnet {o}')
        n += 1
    if fotos and v in ('welle', 'mine'):
        t.foto(f'{w}_{v}_ruf', False)
    t.klick('#ruf .zu')
    return n + 1


if __name__ == '__main__':
    sys.exit(main())
