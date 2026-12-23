#!/usr/bin/env python3
"""Wandelt fragen/fragen.txt (UTF-8, von Hand gepflegt) in
Fahrschule/ffragen.goh um: je Thema eine Ressource, je Frage ein Chunk.
Prueft dabei jede Frage auf Vollstaendigkeit.
Aufruf:  python3 tools/gen_fragen.py"""
import os, re, sys

here = os.path.dirname(os.path.abspath(__file__))
src = os.path.join(here, '..', 'fragen', 'fragen.txt')
dst = os.path.join(here, '..', 'Fahrschule', 'ffragen.goh')
MAXLEN = 1000                               # wie QBUF_MAX in fahrsc.goc

GEOS = {'Ä': 0x80, 'Ö': 0x85, 'Ü': 0x86, 'ä': 0x8a, 'ö': 0x9a, 'ü': 0x9f, 'ß': 0xa7}


def esc(s):
    """Text als C-String im GEOS-Zeichensatz (Umlaute oktal)"""
    out = ''
    for c in s:
        if c in '"\\':
            out += '\\' + c
        elif ord(c) < 128:
            out += c
        else:
            out += '\\%03o' % GEOS[c]       # KeyError = Zeichen nicht erlaubt
    return out


themes = []                                 # [Name, [Frage-Zeilen, ...]]
for nr, line in enumerate(open(src, encoding='utf-8'), 1):
    line = line.rstrip('\n')
    if not line or line[0] == ';':
        continue
    if line[0] == '#':
        themes.append([line[1:].strip(), []])
    elif line[0] == '?':
        if not re.match(r'\? [2-5] (-|Z\d+|T\d+|A[1-4]|W[1-3]|K[glr-]{4}[0-3]) \S', line):
            sys.exit('Zeile %d: Kopf der Frage falsch: %s' % (nr, line))
        themes[-1][1].append([line])
    elif line[0] in '+-!':
        themes[-1][1][-1].append(line)
    else:
        sys.exit('Zeile %d: unbekannt: %s' % (nr, line))

for name, qs in themes:
    for q in qs:
        kinds = ''.join(l[0] for l in q[1:])
        if not re.match(r'^\+{1,3}-{0,3}!$', kinds) or not 2 <= len(kinds) - 1 <= 4:
            sys.exit('Antworten unvollstaendig (%s): %s' % (kinds, q[0]))
        if len('\r'.join(q)) >= MAXLEN:
            sys.exit('Frage zu lang: ' + q[0])

out = ['/* Erzeugt von tools/gen_fragen.py aus fragen/fragen.txt - nicht von Hand\n'
       ' * aendern. Jede Frage ist ein Chunk (im ResEdit uebersetzbar), Aufbau wie\n'
       ' * in der Textdatei: Zeilen mit "?", "+", "-", "!", getrennt durch \\r. */\n\n']
tab, first = [], [0]
for t, (name, qs) in enumerate(themes):
    out.append('/* ---------- %s ---------- */\n@start Fragen%d, data;\n\n'
               % (name.encode('ascii', 'replace').decode(), t))
    for i, q in enumerate(qs):
        lab = 'Q%d_%02d' % (t, i + 1)
        tab.append(lab)
        out.append('@chunk char %s[] =\n%s;\n\n' % (lab, '\n'.join(
            '    "%s%s"' % (esc(l), '\\r' if l is not q[-1] else '') for l in q)))
    first.append(len(tab))
    out.append('@end Fragen%d;\n\n' % t)

out.append('/* Namen der Themen, getrennt durch "|" */\n@start StringsUI, data;\n'
           '@chunk char StrThemen[] =\n%s;\n@end StringsUI;\n\n'
           % '\n'.join('    "%s|"' % esc(n) for n, _ in themes + [['Eigene Fragen', 0]]))
out.append('#define NUM_THEMES  %d      /* eingebaute Themen */\n' % len(themes))
out.append('#define NUM_BUILTIN %d     /* eingebaute Fragen */\n\n' % len(tab))
out.append('/* themeFirst[t] = erste Frage von Thema t, der letzte Wert = Anzahl */\n'
           'static const word themeFirst[NUM_THEMES + 1] = {\n    %s\n};\n\n'
           % ', '.join(map(str, first)))
out.append('/* Verweise auf alle Fragen-Chunks */\nstatic const optr questTab[NUM_BUILTIN] = {\n')
for i in range(0, len(tab), 8):
    out.append('    ' + ', '.join('@' + x for x in tab[i:i + 8]) + ',\n')
out[-1] = out[-1].rstrip(',\n') + '\n'
out.append('};\n')
open(dst, 'w', encoding='ascii').write(''.join(out))

# dieselben Bild-Kuerzel duerfen auch in eigenen Fragen stehen
print('%d Fragen in %d Themen, %d Punkte im Schnitt x100'
      % (len(tab), len(themes), sum(int(q[0][2]) for _, qs in themes for q in qs) * 100 // len(tab)))
