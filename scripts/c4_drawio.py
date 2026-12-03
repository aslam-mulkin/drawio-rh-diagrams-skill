#!/usr/bin/env python3
"""C4-style draw.io diagram builder using Red Hat icon libraries.

Usage: import this module, build sheets with the helpers, then write().

Key guarantees:
- Icons keep their native aspect ratio (square icons -> square cells). Labels
  render BELOW the shape and never stretch it.
- Elements follow C4-PlantUML notation: Name + [Technology] + description.
- Every relationship is labeled.
"""
import base64
import html
import json
import os
import urllib.parse
from xml.sax.saxutils import escape as _xesc


def _attr(value):
    """Escape text for a double-quoted XML attribute."""
    return _xesc(value, {'"': '&quot;'})


def _label(value):
    """Preserve literal text through XML parsing and draw.io's HTML labels."""
    return _attr(html.escape(value, quote=False))

# Resolve bundled libraries relative to this file, independent of the working directory.
DEFAULT_LIBDIR = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                              '..', 'diagrams')

GRAY = '#6A6E73'
DARK = '#151515'
RED = '#EE0000'
AWS = '#232F3E'

USERS_URI = ('data:image/svg+xml,%3Csvg%20xmlns%3D%22http%3A%2F%2Fwww.w3.org%2F2000%2Fsvg%22%20viewBox%3D%220%200%2036%2036%22%3E%0A%20%20%3Cpath%20d%3D%22M31%2029.38h-7.46a2.62%202.62%200%201%200%200%201.24h2.84V32a.62.62%200%200%200%201.24%200v-1.38h.76V32a.62.62%200%200%200%201.24%200v-1.38h.76V31a.62.62%200%200%200%201.24%200v-1a.62.62%200%200%200-.62-.62Z%22%2F%3E%0A%20%20%3Cpath%20d%3D%22M18%2018.62a12.35%2012.35%200%200%201%2011.78%208.57.62.62%200%200%200%20.79.4.62.62%200%200%200%20.4-.78%2013.58%2013.58%200%200%200-9.63-9%207.12%207.12%200%201%200-6.66%200A13.63%2013.63%200%200%200%204.38%2031a.62.62%200%200%200%20.62.62h11a.62.62%200%200%200%200-1.24H5.64A12.4%2012.4%200%200%201%2018%2018.62Zm-5.88-7.12A5.88%205.88%200%201%201%2018%2017.38a5.89%205.89%200%200%201-5.88-5.88Z%22%2F%3E%0A%3C%2Fsvg%3E')


def load_icons(libdir=DEFAULT_LIBDIR):
    """Return {title: (url_encoded_data_uri, native_w, native_h)}."""
    icons = {}
    for fname in os.listdir(libdir):
        if not fname.endswith('.xml') or 'style' in fname:
            continue
        data = open(os.path.join(libdir, fname)).read()
        try:
            lib = json.loads(data[data.index('['):data.rindex(']') + 1])
        except ValueError:
            continue
        for e in lib:
            d = e.get('data', '')
            if d.startswith('data:image/svg+xml;base64,'):
                raw = base64.b64decode(d.split(',', 1)[1]).decode('utf-8')
                uri = 'data:image/svg+xml,' + urllib.parse.quote(raw, safe='')
                icons[e.get('title', '')] = (uri, e.get('w', 60), e.get('h', 60))
    icons['__users__'] = (USERS_URI, 36, 36)
    return icons


class Sheet:
    def __init__(self, name, diagram_id, subtitle=''):
        self.name, self.did = name, diagram_id
        self.cells = []
        self._n = 1
        if name:
            self._title(name, subtitle)

    def _id(self):
        self._n += 1
        return f'c{self._n}'

    def _title(self, t, sub):
        self.cells.append(
            f'<mxCell id="{self._id()}" value="{_label(t)}" style="text;html=1;align=left;verticalAlign=top;'
            f'fontFamily=Red Hat Display;fontSize=20;fontStyle=1;fontColor={DARK};" vertex="1" parent="1">'
            f'<mxGeometry x="40" y="20" width="720" height="30" as="geometry" /></mxCell>')
        if sub:
            self.cells.append(
                f'<mxCell id="{self._id()}" value="{_label(sub)}" style="text;html=1;align=left;verticalAlign=top;'
                f'fontFamily=Red Hat Text;fontSize=12;fontColor={GRAY};" vertex="1" parent="1">'
                f'<mxGeometry x="40" y="52" width="500" height="20" as="geometry" /></mxCell>')

    # ---- C4 elements ----

    def element(self, icon, name, x, y, tech='', desc='', size=48, external=False):
        """C4 Container/Component/System: icon + Name + [Technology] + description.

        `icon` is (uri, w, h) from load_icons(). Geometry preserves the native
        aspect ratio — square icons yield square cells (the label sits below
        the shape and adds no height).
        """
        uri, iw, ih = icon
        w = size
        h = round(size * ih / iw)  # NEVER stretch: native ratio
        name_color = GRAY if external else DARK
        label = f'&lt;b&gt;{_label(name)}&lt;/b&gt;'
        if tech:
            label += (f'&#10;&lt;font color=&quot;{GRAY}&quot; style=&quot;font-size:10px&quot;&gt;'
                      f'[{_label(tech)}]&lt;/font&gt;')
        if desc:
            label += (f'&#10;&lt;font color=&quot;{GRAY}&quot; style=&quot;font-size:9px&quot;&gt;&lt;i&gt;'
                      f'{_label(desc)}&lt;/i&gt;&lt;/font&gt;')
        style = (f'shape=image;html=1;verticalLabelPosition=bottom;labelBackgroundColor=default;'
                 f'verticalAlign=top;aspect=fixed;imageAspect=0;image={uri};'
                 f'fontFamily=Red Hat Text;fontSize=11;fontColor={name_color};')
        i = self._id()
        self.cells.append(f'<mxCell id="{i}" value="{label}" style="{style}" vertex="1" parent="1">'
                          f'<mxGeometry x="{x}" y="{y}" width="{w}" height="{h}" as="geometry" /></mxCell>')
        return i

    def person(self, icons, name, x, y, desc=''):
        return self.element(icons['__users__'], name, x, y, desc=desc, size=44)

    def boundary(self, label, x, y, w, h, kind='logical'):
        """C4 boundary. kind: 'site' (solid red), 'aws' (solid dark), 'logical' (dashed gray)."""
        color, dashed, bold = {'site': (RED, False, True),
                               'aws': (AWS, False, True),
                               'logical': (GRAY, True, False)}[kind]
        style = (f'rounded=1;whiteSpace=wrap;html=1;fillColor=none;verticalAlign=top;align=left;spacingLeft=8;'
                 f'strokeColor={color};fontColor={color};fontFamily=Red Hat Display;fontSize=12;arcSize=4;'
                 + ('dashed=1;dashPattern=5 5;' if dashed else 'strokeWidth=2;')
                 + ('fontStyle=1;' if bold else ''))
        i = self._id()
        self.cells.append(f'<mxCell id="{i}" value="{_label(label)}" style="{style}" vertex="1" parent="1">'
                          f'<mxGeometry x="{x}" y="{y}" width="{w}" height="{h}" as="geometry" /></mxCell>')
        return i

    def rel(self, src, dst, verb, tech='', dashed=False, both=False):
        """C4 Rel(): every edge is labeled 'verb [tech]'. dashed = management/control plane."""
        label = _label(verb)
        if tech:
            label += f'&#10;[{_label(tech)}]'
        style = (f'endArrow=blockThin;endFill=1;html=1;rounded=0;strokeColor={GRAY};'
                 f'fontFamily=Red Hat Text;fontSize=10;fontColor={GRAY};'
                 + ('dashed=1;' if dashed else '')
                 + ('startArrow=blockThin;startFill=1;' if both else ''))
        i = self._id()
        self.cells.append(f'<mxCell id="{i}" value="{label}" style="{style}" edge="1" parent="1" '
                          f'source="{src}" target="{dst}"><mxGeometry relative="1" as="geometry" /></mxCell>')
        return i

    def legend(self, lines, x=860, y=700, w=280):
        """Bottom-right legend. lines: list of short strings."""
        h = 18 * len(lines) + 26
        body = '&#10;'.join(_label(l) for l in lines)
        style = (f'rounded=1;whiteSpace=wrap;html=1;fillColor=#F0F0F0;strokeColor={GRAY};verticalAlign=top;'
                 f'align=left;spacingLeft=8;spacingTop=4;fontFamily=Red Hat Text;fontSize=9;fontColor={DARK};arcSize=6;')
        self.cells.append(f'<mxCell id="{self._id()}" value="&lt;b&gt;Legend&lt;/b&gt;&#10;{body}" style="{style}" '
                          f'vertex="1" parent="1"><mxGeometry x="{x}" y="{y}" width="{w}" height="{h}" as="geometry" /></mxCell>')

    def xml(self):
        body = '\n        '.join(self.cells)
        return f'''  <diagram id="{_attr(self.did)}" name="{_attr(self.name)}">
    <mxGraphModel dx="1200" dy="800" grid="1" gridSize="10" guides="1" tooltips="1" connect="1" arrows="1" fold="1" page="1" pageScale="1" pageWidth="1169" pageHeight="827" math="0" shadow="0">
      <root>
        <mxCell id="0" />
        <mxCell id="1" parent="0" />
        {body}
      </root>
    </mxGraphModel>
  </diagram>'''


def write(path, sheets):
    xml = ('<?xml version="1.0" encoding="UTF-8"?>\n'
           '<mxfile host="app.diagrams.net" agent="C4 diagram builder" version="24.0.0">\n'
           + '\n'.join(s.xml() for s in sheets) + '\n</mxfile>\n')
    with open(path, 'w', encoding='utf-8') as output:
        output.write(xml)
    import xml.etree.ElementTree as ET
    ET.parse(path)  # raises if invalid
    return path
