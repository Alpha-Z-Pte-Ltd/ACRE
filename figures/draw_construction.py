"""Figure 1: automated construction and failure-guided review (schematic, drawn as SVG)."""
from pathlib import Path
import xml.etree.ElementTree as ET
import cairosvg

OUT = Path(__file__).resolve().parent / 'output'
NS = 'http://www.w3.org/2000/svg'
ET.register_namespace('', NS)
root = ET.Element(f'{{{NS}}}svg', {
    'viewBox': '0 0 1080 1136', 'role': 'img',
    'aria-label': 'ACRE automatic construction: mathematical formulation and evaluation, '
                  'checked instance synthesis, algorithm generation and complementary '
                  'selection, and failure-guided review across the three modules.'})

def add(tag, **attrs):
    return ET.SubElement(root, f'{{{NS}}}{tag}',
                         {k.replace('_', '-'): str(v) for k, v in attrs.items()})

style = add('style')
style.text = 'text{font-family:Helvetica,Arial,sans-serif;fill:#202020} '
defs = add('defs')
colors = {'blue': '#2f6699', 'green': '#5c9e55', 'purple': '#9b6a92', 'grey': '#777777'}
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

def box(x, y, w, title, lines=(), h=62):
    rect(x, y, w, h)
    text(x+w/2, y+20, title, weight='bold', anchor='middle')
    for i, line in enumerate(lines):
        text(x+w/2, y+39+i*16, line, anchor='middle')

def chip(x, y, w, lines, color='grey', h=29):
    rect(x, y, w, h, stroke=colors[color], radius=3)
    first = y+h/2+4-(len(lines)-1)*8
    for i, line in enumerate(lines):
        text(x+w/2, first+i*16, line, size=12.5, anchor='middle')


from PIL import ImageFont
from matplotlib import font_manager

# Text widths for the mixed upright/italic labels are measured with Helvetica
# (faces 0-3 of Helvetica.ttc: regular, bold, oblique, bold oblique). Where
# Helvetica.ttc is unavailable, DejaVu Sans is used and spacing differs slightly.
_HV = next((f for f in font_manager.findSystemFonts() if Path(f).name == 'Helvetica.ttc'), None)
def _w(seg, size, bold, it):
    if _HV:
        idx = {(False, False): 0, (True, False): 1, (False, True): 2, (True, True): 3}[(bold, it)]
        font = ImageFont.truetype(_HV, int(size*20), index=idx)
    else:
        prop = font_manager.FontProperties(family='DejaVu Sans', weight='bold' if bold else 'normal',
                                           style='oblique' if it else 'normal')
        font = ImageFont.truetype(font_manager.findfont(prop), int(size*20))
    return font.getlength(seg) / 20

def rich(x, y, parts, size=13, color='#202020', weight='normal', anchor='start'):
    """Text with italic math symbols; segments are placed one by one."""
    bold = weight == 'bold'
    parts = [(p, False) if isinstance(p, str) else p for p in parts]
    total = sum(_w(seg, size, bold, it) for seg, it in parts)
    cx = x - total/2 if anchor == 'middle' else x
    for seg, it in parts:
        attrs = dict(x=cx, y=y, font_size=size, font_weight=weight, style=f'fill:{color}')
        if it:
            attrs['font_style'] = 'oblique'
        el = add('text', **attrs)
        el.text = seg
        el.set('xml:space', 'preserve')
        cx += _w(seg, size, bold, it)

K = ('k', True)

def panel(letter, y, title):
    text(16, y, letter, size=20, weight='bold')
    text(40, y, title, size=15, weight='bold')

def module(n, y, label, color, fill):
    text(174, y, f'Module {n}', size=17, color=colors[color], weight='bold')
    text(263, y, label, size=14, color='#555555')
    rect(164, y+10, 700, 77, fill=fill, stroke='none')

rect(0, 0, 1080, 1148, fill='white', stroke='none')
panel('a', 24, 'Automatic construction from natural-language descriptions')
text(1064, 24, 'LLM: large language model', size=12, color='#666666', anchor='end')
text(16, 51, 'Inputs', size=12, color='#666666')
text(898, 51, 'Outputs', size=12, color='#666666')

module(1, 56, 'Mathematical formulation and evaluation', 'blue', '#e6edf5')
chip(16, 85, 128, ['Natural-language', 'description'], h=43)
arrow('M148 105 H164')
box(177, 74, 207, 'LLM: formulate', ['Decisions, constraints', 'and optimization objective'])
box(410, 74, 207, 'LLM: implement', ['Feasibility check', 'and objective evaluation'])
box(643, 74, 207, 'Audit declarations', ['Optimization direction', 'and constraint coverage'])
arrow('M386 105 H407'); arrow('M619 105 H640')
arrow('M866 105 H889', 'blue')
chip(898, 65, 166, ['Mathematical formulation'], 'blue', h=24)
chip(898, 92, 166, ['Feasibility check'], 'blue', h=24)
chip(898, 119, 166, ['Objective evaluation'], 'blue', h=24)

module(2, 172, 'Construct and check evaluation instances', 'green', '#ebf3ea')
chip(16, 183, 128, ['Mathematical', 'formulation'], 'blue', h=40)
chip(16, 229, 128, ['Feasibility check'], 'blue')
arrow('M148 225 H164')
for x, title, lines in [
    (177, 'LLM: propose', ['Candidate solution']),
    (353, 'LLM: construct', ['Compatible instance']),
    (529, 'Execute check', ['Test instance-solution', 'feasibility']),
    (705, 'Accept if feasible', ['Retain the instance', 'in the evaluation set'])]:
    box(x, 190, 145, title, lines)
for start, end in [(325,350),(501,526),(677,702)]:
    arrow(f'M{start} 221 H{end}')
arrow('M866 221 H889', 'green')
chip(898, 206, 166, ['Evaluation instances'], 'green')
arrow('M777 254 V267 H249 V254', 'green')
text(513, 283, 'Repeat synthesis and checking', size=12, color='#666666', anchor='middle')

module(3, 310, 'Generate, evaluate and select algorithms', 'purple', '#f4ecf3')
chip(16, 339, 128, ['Mathematical', 'formulation'], 'blue', h=40)
arrow('M148 359 H164')
box(177, 328, 207, 'LLM: generate algorithms', ['Independent proposals', 'or feedback-guided revision'])
box(410, 328, 207, 'Execute evaluation', ['Run on evaluation instances', 'Check feasibility and quality'])
box(643, 328, 207, 'Select algorithms', ['Retain complementary', 'performance across instances'])
arrow('M386 359 H407'); arrow('M619 359 H640')
arrow('M866 359 H889', 'purple')
chip(898, 344, 166, ['Algorithm portfolio'], 'purple')
text(174, 412, 'Algorithm-generating LLMs receive the mathematical formulation and feedback; evaluation materials remain with the evaluator.',
     size=12, color='#666666')

panel('b', 448, 'Algorithm evolution across generations')
OPC = ['#9b6a92', '#4f7cac', '#d08c3f', '#5c9e55', '#c25b5b', '#6f63a8']
rect(16, 460, 1048, 432, fill='#f4ecf3', stroke='none')
add('path', d='M28 744 H1052', stroke='white', stroke_width=2, fill='none')
S, PITCH, Y0, YNEW = 16, 20, 506, 592
def ys(r):
    return Y0 + r*PITCH if r < 4 else YNEW + (r-4)*PITCH
def sq(x, y, color, kept=False, faded=False):
    el = rect(x, y, S, S, fill=color, stroke='#202020' if kept else 'white')
    if kept:
        el.set('stroke-width', '1.8')
    if faded:
        el.set('opacity', '0.35')
def link(x1, y1, x2, y2, color='#8f7a8c'):
    mx = (x1 + x2) / 2
    add('path', d=f'M{x1} {y1} C{mx} {y1} {mx} {y2} {x2} {y2}', stroke=color,
        stroke_width=1.1, fill='none', opacity=0.8)

gen0 = [0, 0, 0, 0]
pool1 = gen0 + [0, 1, 2, 3, 4, 5]; keep1 = [0, 2, 6, 9]
gen1 = [pool1[r] for r in keep1]
pool2 = gen1 + [0, 1, 2, 3, 4, 5]; keep2 = [0, 1, 5, 7]
gen2 = [pool2[r] for r in keep2]
final = [5, 1, 3, 2]

# headers
text(78, 482, 'Generation 0', size=13, weight='bold', anchor='middle')
text(308, 482, 'Generation 1', size=13, weight='bold', anchor='middle')
text(578, 482, 'Generation 2', size=13, weight='bold', anchor='middle')
text(728, 482, '…', size=16, weight='bold', anchor='middle')
text(818, 482, 'Final portfolio', size=13, weight='bold', anchor='middle')
for x, lab in [(238, 'evaluated'), (378, 'kept'), (508, 'evaluated'), (648, 'kept')]:
    text(x, 498, lab, size=11, color='#777777', anchor='middle')

# generation 0
for r, c in enumerate(gen0):
    sq(70, ys(r), OPC[c], kept=True)
rich(78, 604, [K, ' algorithms'], size=12, color='#555555', anchor='middle')
text(78, 619, 'generated', size=12, color='#555555', anchor='middle')
text(78, 634, 'independently', size=12, color='#555555', anchor='middle')

def generation(xp, xk, pool, keep, prev_x):
    for r in range(4):
        link(prev_x + S, ys(r) + S/2, xp, ys(r) + S/2)
    for r, c in enumerate(pool):
        sq(xp, ys(r), OPC[c], kept=r in keep, faded=r not in keep)
    for slot, r in enumerate(keep):
        link(xp + S, ys(r) + S/2, xk, ys(slot) + S/2, '#9b6a92')
        sq(xk, ys(slot), OPC[pool[r]], kept=True)

generation(230, 370, pool1, keep1, 70)
generation(500, 640, pool2, keep2, 370)
text(222, 626, 'One new', size=11, color='#777777', anchor='end')
text(222, 640, 'candidate', size=11, color='#777777', anchor='end')
text(222, 654, 'per operator', size=11, color='#777777', anchor='end')
for r in range(4):
    add('path', d=f'M{656} {ys(r)+S/2} H{700}', stroke='#8f7a8c', stroke_width=1.1,
        fill='none', stroke_dasharray='3 3')
    add('path', d=f'M{756} {ys(r)+S/2} H{808}', stroke='#8f7a8c', stroke_width=1.1,
        fill='none', stroke_dasharray='3 3')
    sq(810, ys(r), OPC[final[r]], kept=True)
rich(818, 604, [K, ' complementary'], size=12, color='#555555', anchor='middle')
text(818, 619, 'algorithms', size=12, color='#555555', anchor='middle')

rich(440, 728, ['Each generation: the ', K, ' kept algorithms and the new candidates are evaluated on the same instances;',
                ' complementary selection keeps ', K, '.'], size=12, color='#555555', anchor='middle')

# key
text(880, 518, 'Colour: operator that', size=11.5, color='#555555')
text(880, 532, 'produced the algorithm', size=11.5, color='#555555')
sq(880, 548, '#bbbbbb', kept=True); text(902, 560, 'Kept by complementary', size=11.5, color='#555555')
text(902, 574, 'selection', size=11.5, color='#555555')
sq(880, 588, '#bbbbbb', faded=True); text(902, 600, 'Not kept', size=11.5, color='#555555')
text(880, 628, 'Selection keeps the', size=11.5, color='#555555')
rich(880, 642, [K, ' algorithms whose best'], size=11.5, color='#555555')
text(880, 656, 'rank on each instance is', size=11.5, color='#555555')
text(880, 670, 'lowest on average', size=11.5, color='#555555')

# operator legend
text(28, 764, 'Operators: each proposes one new candidate per generation', size=12.5, weight='bold')
ops = [('Independent generation', 'Receives no existing algorithm and designs from the problem structure'),
       ('Refine the leader', "Keeps the leading algorithm's framework and replaces its weakest mechanism"),
       ("Replace the leader's framework", 'Diagnoses where others beat the leader, then builds a different framework'),
       ('Fuse a complementary pair', 'Combines the mechanisms of two algorithms that win on different instances'),
       ('Contrast strong and weak', 'Finds what makes the leader stronger and pushes that mechanism further'),
       ('Survey all kept algorithms', 'Reviews the approaches already explored and pursues the most promising one')]
for r, (name, desc) in enumerate(ops):
    y = 786 + r*19
    rect(28, y-11, 12, 12, fill=OPC[r], stroke='white')
    text(48, y, name, size=12, weight='bold')
    text(258, y, desc, size=12, color='#555555')

_svg = root
root = ET.SubElement(_svg, f'{{{NS}}}g', {'transform': 'translate(0,318)'})
panel('c', 614, 'Evaluation feedback directs review to the construction stage')
rect(16, 626, 326, 176, fill='#f3f3f3', stroke='none')

def matrix(x, y, mode, color='grey', cell=8, gap=2):
    for r in range(5):
        for c in range(8):
            failed = mode == 'all' or (mode == 'column' and c == 3) or (mode == 'row' and r == 2)
            scattered = mode == 'scattered' and (r,c) in [(0,4),(2,1),(4,6)]
            fill = colors[color] if failed else '#202020' if scattered else 'white'
            rect(x+c*(cell+gap), y+r*(cell+gap), cell, cell, fill=fill,
                 stroke='white' if failed or scattered else '#c5c5c5')

text(167, 644, 'One run per cell', size=12, color='#666666', anchor='middle')
matrix(77, 657, 'scattered', cell=17, gap=4)
axis = text(52, 708, 'Algorithms', size=12, color='#666666', anchor='middle')
axis.set('transform', 'rotate(-90 52 708)')
arrow('M66 758 V657')
arrow('M77 768 H239')
text(161, 789, 'Evaluation instances', size=12, color='#666666', anchor='middle')
rect(270, 669, 11, 11); text(288, 679, 'Feasible', size=12, color='#666666')
rect(270, 692, 11, 11, fill='#202020', stroke='#202020')
text(288, 702, 'Failed', size=12, color='#666666')

text(381, 634, 'Possible cases, checked in order', size=12, color='#666666')
TINT = {'blue': '#e6edf5', 'green': '#ebf3ea', 'purple': '#f4ecf3', 'grey': '#f1f1f1'}
for n, (x, y, mode, color, title, action, detail) in enumerate([
    (397, 652, 'all', 'blue', 'All runs fail', 'Review Module 1', 'Formulation and evaluation'),
    (737, 652, 'column', 'green', 'A full column fails', 'Review Module 2', 'Inspect the instance'),
    (397, 742, 'row', 'purple', 'A full row fails', 'Repair in Module 3', 'Revise the algorithm'),
    (737, 742, 'scattered', 'grey', 'No or scattered failures', 'Continue evolution', 'Results returned as feedback')], 1):
    rect(x-26, y-10, 318, 72, fill=TINT[color], stroke='none')
    add('circle', cx=x-12, cy=y+5, r=8, fill=colors[color])
    text(x-12, y+9.5, str(n), size=11, color='white', weight='bold', anchor='middle')
    matrix(x, y, mode, color)
    arrow(f'M{x+82} {y+24} H{x+98}', color)
    text(x+105, y+9, title, size=13, weight='bold')
    text(x+105, y+28, action, size=13, color=colors[color], weight='bold')
    text(x+105, y+47, detail, size=12, color='#666666')


root = _svg
target = OUT / 'fig1'
ET.ElementTree(root).write(target.with_suffix('.svg'), encoding='unicode')
cairosvg.svg2png(url=str(target.with_suffix('.svg')), write_to=str(target.with_suffix('.png')), scale=2)
cairosvg.svg2pdf(url=str(target.with_suffix('.svg')), write_to=str(target.with_suffix('.pdf')))
print('fig1')
