"""Figure 2: reusable records, retrieval and continued evolution (schematic, drawn as SVG)."""
from pathlib import Path
import xml.etree.ElementTree as ET
import cairosvg

OUT = Path(__file__).resolve().parent / 'output'
NS = 'http://www.w3.org/2000/svg'
ET.register_namespace('', NS)
root = ET.Element(f'{{{NS}}}svg', {
    'viewBox': '0 0 1080 841', 'role': 'img',
    'aria-label': 'ACRE reusable optimization records connect applicability assessment '
                  'for new descriptions with continued algorithm improvement. New and '
                  'stored algorithms are compared under shared evaluation conditions. '
                  'Evaluation instance renewal precedes algorithm generation and comparison. Illustrative score matrices highlight the replacement of a tied instance column.'})

def add(tag, **attrs):
    return ET.SubElement(root, f'{{{NS}}}{tag}',
                         {k.replace('_', '-'): str(v) for k, v in attrs.items()})

add('style').text = 'text{font-family:Helvetica,Arial,sans-serif;fill:#202020}'
colors = {'blue': '#2f6699', 'green': '#5c9e55', 'purple': '#9b6a92',
          'gold': '#a77c40', 'slate': '#536475', 'grey': '#777777'}
defs = add('defs')
for name, color in colors.items():
    marker = ET.SubElement(defs, f'{{{NS}}}marker', {
        'id': name, 'viewBox': '0 0 10 10', 'refX': '9', 'refY': '5',
        'markerWidth': '6', 'markerHeight': '6', 'orient': 'auto'})
    ET.SubElement(marker, f'{{{NS}}}path', {'d': 'M0 0 L10 5 L0 10 Z', 'fill': color})

def text(x, y, content, size=13, color='#202020', weight='normal', anchor='start'):
    el = add('text', x=x, y=y, font_size=size, font_weight=weight,
             text_anchor=anchor, style=f'fill:{color}')
    el.text = content
    return el

def rect(x, y, w, h, fill='white', stroke='#c5c5c5', radius=0):
    return add('rect', x=x, y=y, width=w, height=h, rx=radius,
               fill=fill, stroke=stroke, stroke_width=1)

def arrow(path, color='grey', dash=False):
    attrs = {'d': path, 'stroke': colors[color], 'stroke_width': 1.3,
             'fill': 'none', 'marker_end': f'url(#{color})'}
    if dash:
        attrs['stroke_dasharray'] = '4 3'
    return add('path', **attrs)

def box(x, y, w, h, title, lines=(), color=None, size=13):
    rect(x, y, w, h, stroke=colors[color] if color else '#c5c5c5')
    text(x+w/2, y+22, title, size=size, weight='bold', anchor='middle')
    for i, line in enumerate(lines):
        text(x+w/2, y+45+i*18, line, size=size, anchor='middle')

def chip(x, y, w, h, lines, color='grey', size=13):
    rect(x, y, w, h, stroke=colors[color], radius=3)
    start = y+h/2+4-(len(lines)-1)*9
    for i, line in enumerate(lines):
        text(x+w/2, start+i*18, line, size=size, anchor='middle')

def panel(letter, y, title):
    text(16, y, letter, size=20, weight='bold')
    text(40, y, title, size=15, weight='bold')

rect(0, 0, 1080, 841, fill='white', stroke='none')
panel('a', 24, 'Preserve optimization algorithms together with their problem and evaluation context')
text(1064, 24, 'LLM: large language model', size=12, color='#666666', anchor='end')

# The complete record keeps the three Figure 1 output groups together.
chip(16, 95, 153, 56, ['Construction outputs', 'from Fig. 1'])
arrow('M173 123 H203', 'gold')
rect(211, 42, 605, 168, fill='#f3eee5', stroke=colors['gold'])
text(227, 66, 'Reusable optimization record', size=17, color=colors['gold'], weight='bold')
box(225, 80, 181, 90, 'Mathematical formulation',
    ['Decisions and constraints', 'Optimization objective'], color='blue', size=12.5)
box(423, 80, 176, 90, 'Evaluation materials',
    ['Checks and objective', 'Evaluation instances'], color='green')
box(616, 80, 186, 90, 'Algorithms and results',
    ['Stored algorithms', 'Measured performance'], color='purple')
text(513, 196, 'One linked record for reuse and continued improvement',
     size=12, color='#666666', anchor='middle')

arrow('M819 123 H845', 'gold')

def model(x, y, w, h):
    # The same text-embedding model encodes stored cards and new descriptions.
    rect(x, y, w, h, fill='#fbf5ea', stroke=colors['gold'], radius=3)
    text(x+w/2, y+h/2-3, 'Text-embedding', size=12.5, weight='bold', anchor='middle')
    text(x+w/2, y+h/2+13, 'model', size=12.5, weight='bold', anchor='middle')

rect(852, 42, 212, 168, fill='#f3eee5', stroke='none')
text(958, 60, 'Search card and embedding', size=13.5, color=colors['gold'], weight='bold', anchor='middle')
chip(866, 66, 184, 36, ['Title, decisions,', 'constraints and objective'], 'gold', size=12)
arrow('M958 103 V115', 'gold')
model(891, 117, 134, 32)
arrow('M958 150 V162', 'gold')
chip(891, 164, 134, 24, ['Embedding vector'], 'gold', size=12.5)
text(958, 203, 'Linked to the complete record', size=11.5, color='#666666', anchor='middle')

panel('b', 234, 'Retrieval-augmented matching of a new description (RAG)')
rect(16, 246, 1048, 184, fill='#edf0f3', stroke='none')
# Stored embeddings, directly below panel a, form the index searched here.
arrow('M1028 176 H1044 V256', 'gold')
chip(866, 260, 184, 48, ['Embedding index', 'of stored search cards'], 'gold', size=12.5)
arrow('M862 284 H655', 'gold')

chip(28, 260, 104, 48, ['New optimization', 'description'], 'slate', size=12)
arrow('M135 284 H145', 'slate')
# An LLM first extracts the decisions, constraints and objective from the description.
rect(148, 253, 158, 62, stroke=colors['slate'])
text(227, 272, 'LLM: extract', size=12.5, weight='bold', anchor='middle')
text(227, 290, 'decisions, constraints', size=12, anchor='middle')
text(227, 306, 'and objective', size=12, anchor='middle')
arrow('M309 284 H319', 'slate')
model(322, 265, 110, 38)
arrow('M435 284 H466', 'slate')
text(450, 276, 'query', size=10.5, color='#666666', anchor='middle')
box(470, 253, 182, 62, 'Similarity search', ['over the embedding index'], color='slate', size=12.5)

arrow('M561 317 V337', 'slate')
text(569, 331, 'top cards', size=10.5, color='#666666')
rect(416, 340, 290, 66, stroke=colors['slate'])
text(561, 361, 'LLM selects the best match', size=14, weight='bold', anchor='middle')
text(561, 380, 'Top-ranked cards are given as context', size=12.5, anchor='middle')
text(561, 397, 'and compared with the description', size=12.5, anchor='middle')

# Absence of a compatible record returns the description to construction.
arrow('M412 373 H254', 'slate')
text(333, 364, 'No compatible record', size=11, color='#666666', anchor='middle')
chip(28, 349, 222, 48, ['Automatic construction', 'Fig. 1'], 'slate', size=12.5)

arrow('M710 373 H744', 'slate')
box(748, 340, 168, 66, 'Full formulation', ['Checked before reuse'], color='gold', size=12.5)
text(832, 422, 'Complete record (a)', size=11.5, color=colors['gold'], anchor='middle')
arrow('M920 373 H928', 'slate')
chip(932, 348, 120, 50, ['Reuse', 'algorithms'], 'purple', size=12.5)

_svg = root
root = ET.SubElement(_svg, f'{{{NS}}}g', {'transform': 'translate(0,-%d)' % 127})
panel('c', 587, 'Continued evolution of stored algorithms')
GT, PT = '#ebf3ea', '#f4ecf3'
GS = ['#dfe9dc', '#b9d3b3', '#8fb686', '#5f8f55']
PS = ['#eadcea', '#d2b6cf', '#b58daf']
TIE = '#e3ebe1'

def cellrect(x, y, fill, stroke='white', sw=1, opacity=None):
    el = rect(x, y, 20, 12, fill=fill, stroke=stroke)
    el.set('stroke-width', str(sw))
    if opacity:
        el.set('opacity', str(opacity))

def mat(x, y, rows, frame_col=None, kept=None, faded=None):
    """rows: list of (label, [fills]); one row per algorithm, one column per instance."""
    for r, (lab, fills) in enumerate(rows):
        yy = y + r*15
        text(x-8, yy+10, lab, size=10, color='#777777', anchor='middle')
        for c, f in enumerate(fills):
            fade = faded and r in faded
            cellrect(x + c*24, yy, f, opacity=0.35 if fade else None)
        if kept and r in kept:
            k = rect(x-2, yy-2, 4*24, 16, fill='none', stroke='#202020')
            k.set('stroke-width', '1.4')
    if frame_col is not None:
        rect(x + frame_col*24 - 2, y - 3, 24, len(rows)*15 + 3, fill='none', stroke=colors['gold'])

def cbox(x, y, w, h, title, color='#c5c5c5'):
    rect(x, y, w, h, stroke=color)
    text(x+w/2, y+20, title, size=12.5, weight='bold', anchor='middle')

# Stage 1: renew evaluation instances
rect(16, 600, 1048, 146, fill=GT, stroke='none')
text(60, 620, 'Renew evaluation instances', size=15, color=colors['green'], weight='bold')
text(268, 620, 'Review the scores of the stored algorithms', size=12.5, color='#666666')
tie = [('A', [GS[2], TIE, GS[1], GS[3]]), ('B', [GS[1], TIE, GS[2], GS[1]]), ('C', [GS[3], TIE, GS[3], GS[2]])]
new = [('A', [GS[2], GS[0], GS[1], GS[3]]), ('B', [GS[1], GS[2], GS[2], GS[1]]), ('C', [GS[3], GS[3], GS[3], GS[2]])]
cbox(60, 632, 300, 104, 'Identify uninformative instances')
mat(96, 666, tie, frame_col=1)
text(222, 677, 'All algorithms tie', size=11.5, color=colors['gold'])
text(222, 692, 'on this instance', size=11.5, color=colors['gold'])
arrow('M362 684 H396', 'green')
cbox(400, 632, 300, 104, 'Replace instances as needed')
mat(436, 666, new, frame_col=1)
text(562, 677, 'A validated instance', size=11.5, color=colors['gold'])
text(562, 692, 'reveals differences', size=11.5, color=colors['gold'])
arrow('M702 684 H736', 'green')
cbox(740, 632, 300, 104, 'Update evaluation set and scores')
mat(776, 666, new)
text(902, 677, 'Existing scores', size=11.5, color='#555555')
text(902, 692, 'are refreshed', size=11.5, color='#555555')
text(200, 728, 'Rows: stored algorithms; columns: instances', size=11, color='#777777', anchor='middle')

# Stage 2: improve algorithms with newer LLMs
rect(16, 770, 1048, 188, fill=PT, stroke='none')
arrow('M890 738 V796', 'purple')
text(882, 762, 'Continue on the updated instances', size=11.5, color=colors['purple'], anchor='end')
text(60, 790, 'Improve algorithms with newer, more capable LLMs', size=15, color=colors['purple'], weight='bold')

pool = new + [('+', [PS[1], PS[2], PS[0], PS[2]]), ('+', [PS[2], PS[1], PS[2], PS[0]])]
# Generate: the only solid header, so the newer LLM stands out.
rect(740, 800, 300, 122, stroke=colors['purple'])
rect(740, 800, 300, 26, fill=colors['purple'], stroke=colors['purple'])
text(890, 818, 'Newer, more capable LLM', size=13.5, color='white', weight='bold', anchor='middle')
mat(776, 838, new + [('+', [PS[0]]*4), ('+', [PS[0]]*4)])
text(902, 865, 'Generates new', size=11.5, color=colors['purple'], weight='bold')
text(902, 880, 'candidates that', size=11.5, color=colors['purple'], weight='bold')
text(902, 895, 'build on stored', size=11.5, color=colors['purple'])
text(902, 910, 'algorithms', size=11.5, color=colors['purple'])
arrow('M736 880 H704', 'purple')
cbox(400, 800, 300, 122, 'Compare with existing algorithms', colors['purple'])
mat(436, 838, pool)
text(562, 865, 'Same instances,', size=11.5, color='#555555')
text(562, 880, 'evaluation version', size=11.5, color='#555555')
text(562, 895, 'and conditions', size=11.5, color='#555555')
arrow('M396 880 H364', 'purple')
cbox(60, 800, 300, 122, 'Keep leading algorithms', colors['purple'])
mat(96, 838, pool, kept=[0, 2, 3], faded=[1, 4])
text(222, 865, 'Leading algorithms', size=11.5, color='#555555')
text(222, 880, 'are kept for later', size=11.5, color='#555555')
text(222, 895, 'development', size=11.5, color='#555555')

# Kept algorithms return to a later instance review.
arrow('M58 880 H36 V684 H56', 'gold')
text(60, 946, 'Kept algorithms return to later instance review', size=12, color=colors['gold'])
text(1040, 946, 'Shading illustrates scores; + marks a new candidate', size=11, color='#777777', anchor='end')

root = _svg
target = OUT / 'fig2'
ET.ElementTree(root).write(target.with_suffix('.svg'), encoding='unicode')
cairosvg.svg2png(url=str(target.with_suffix('.svg')), write_to=str(target.with_suffix('.png')), scale=2)
cairosvg.svg2pdf(url=str(target.with_suffix('.svg')), write_to=str(target.with_suffix('.pdf')))
print('fig2')
