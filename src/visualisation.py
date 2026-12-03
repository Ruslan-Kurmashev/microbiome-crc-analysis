"""SVG research figures for local use only; no external assets or sample identifiers."""
from html import escape
import math
import statistics as stats

NAVY = '#18344d'
BLUE = '#3979a3'
GOLD = '#ad7240'
GREY = '#84919c'
PALETTE = ['#315b87', '#368d85', '#b48c42', '#7860ad', '#bb6b69',
           '#7792a5', '#648396', '#8e9b5b', '#a8a8a8', '#d2d6da']


def text(x, y, value, size=15, color=NAVY, anchor='start', weight='normal'):
    return (f'<text x="{x}" y="{y}" font-family="Arial,sans-serif" font-size="{size}" '
            f'fill="{color}" text-anchor="{anchor}" font-weight="{weight}">{escape(str(value))}</text>')


def start(title, subtitle, width=900, height=650):
    return [f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}">',
            '<rect width="100%" height="100%" fill="white"/>',
            text(32, 38, title, 23, weight='bold'), text(32, 63, subtitle, 14)]


def finish(parts, height=650):
    parts.append(text(32, height - 23, 'Exploratory QC | REVIEW - not approved for scientific release', 12, GREY))
    return '\n'.join(parts + ['</svg>']) + '\n'


def line(x1, y1, x2, y2, color=GREY, opacity=1, width=1):
    return (f'<line x1="{x1:.3f}" y1="{y1:.3f}" x2="{x2:.3f}" y2="{y2:.3f}" '
            f'stroke="{color}" stroke-width="{width}" opacity="{opacity}"/>')


def pca_svg(scores, ratios, scenario):
    if len(scores) % 2 or not scores:
        raise ValueError('Expected paired PCA coordinates')
    if any(not math.isfinite(v) for row in scores for v in row):
        raise ValueError('Nonfinite PCA coordinates')
    parts = start('Paired tissue PCA - ' + scenario,
                  f'{len(scores) // 2} complete pairs | CLR-transformed OTU counts')
    left, top, w, h = 95, 105, 650, 435
    xs, ys = zip(*scores)
    xmin, xmax, ymin, ymax = min(xs), max(xs), min(ys), max(ys)
    # Common physical scale for both axes to preserve projected geometry.
    scale = min(w / max((xmax - xmin) * 1.12, 1e-8),
                h / max((ymax - ymin) * 1.12, 1e-8))
    xm, ym = (xmin + xmax) / 2, (ymin + ymax) / 2
    x = lambda v: left + w / 2 + (v - xm) * scale
    y = lambda v: top + h / 2 - (v - ym) * scale
    parts.append(f'<rect x="{left}" y="{top}" width="{w}" height="{h}" fill="#f7f9fa" stroke="#bac4cc"/>')
    for axis in range(5):
        xp, yp = left + axis * w / 4, top + axis * h / 4
        xv, yv = xm + (xp - left - w / 2) / scale, ym - (yp - top - h / 2) / scale
        parts += [line(xp, top, xp, top + h, '#dce3e8'),
                  line(left, yp, left + w, yp, '#dce3e8'),
                  text(xp, top + h + 22, f'{xv:.1f}', 12, GREY, 'middle'),
                  text(left - 9, yp + 4, f'{yv:.1f}', 12, GREY, 'end')]
    for i in range(0, len(scores), 2):
        a, b = scores[i], scores[i+1]
        parts.append(line(x(a[0]), y(a[1]), x(b[0]), y(b[1]), GREY, .30, .9))
    for i, (a, b) in enumerate(scores):
        color = BLUE if i % 2 == 0 else GOLD
        parts.append(f'<circle cx="{x(a):.3f}" cy="{y(b):.3f}" r="3.6" fill="{color}" opacity=".87"/>')
    parts += [text(left + w / 2, top + h + 50, f'PC1 ({ratios[0]*100:.2f}%)', 16, anchor='middle'),
              f'<g transform="translate(24 {top+h/2}) rotate(-90)">{text(0,0,f"PC2 ({ratios[1]*100:.2f}%)",16,anchor="middle")}</g>',
              f'<circle cx="773" cy="135" r="5" fill="{BLUE}"/>', text(786,140,'Nonaffected',12),
              f'<circle cx="773" cy="162" r="5" fill="{GOLD}"/>', text(786,167,'Tumour',12),
              line(768,189,779,189,GREY), text(786,194,'Same pair',12)]
    return finish(parts)


def selected_taxa(names, matrix, k=8):
    relative = [[v / sum(row) for v in row] for row in matrix]
    means = [stats.mean(row[i] for row in relative) for i in range(len(names))]
    # Select by pooled abundance, not by largest observed group difference.
    chosen = sorted((i for i in range(len(names)) if names[i] != 'Unknown'),
                    key=lambda i: (-means[i], names[i]))[:k]
    if 'Unknown' in names:
        chosen.append(names.index('Unknown'))
    return relative, chosen


def display_taxon(name):
    if name == 'Unknown':
        return 'Unknown annotation'
    if name.startswith(('f__', 'o__')):
        return name[3:]
    return name


def composition_svg(names, matrix, rank):
    relative, chosen = selected_taxa(names, matrix)
    labels = [display_taxon(names[i]) for i in chosen] + ['Other annotated categories']
    means = [[stats.mean(row[i] for row in relative[g::2]) for i in chosen] for g in (0,1)]
    for values in means:
        remainder = 1 - sum(values)
        if remainder < -1e-10:
            raise ValueError('Composition exceeds 100%')
        values.append(max(0, remainder))
    parts = start(f'{rank}-level microbiome composition',
                  'Group mean relative abundance | top 8 by pooled abundance + unknown + other')
    top, h, barw = 110, 420, 120
    for i in range(6):
        yy = top + h - h * i / 5
        parts += [line(82, yy, 486, yy, '#dce3e8'),
                  text(73, yy + 4, f'{i*20}%', 12, GREY, 'end')]
    for j, values in enumerate(means):
        x, pos = 155 + j*200, top+h
        for i, v in enumerate(values):
            seg = h*v
            pos -= seg
            parts.append(f'<rect x="{x}" y="{pos:.3f}" width="{barw}" height="{seg:.3f}" fill="{PALETTE[i]}"/>')
        parts.append(text(x+barw/2, top+h+28, ('Nonaffected','Tumour')[j], 15, anchor='middle'))
    for i, label in enumerate(labels):
        yy=130+i*31
        parts += [f'<rect x="525" y="{yy-13}" width="14" height="14" fill="{PALETTE[i]}"/>',
                  text(548,yy,label,13)]
    return finish(parts)


def paired_difference_svg(names, matrix, summaries, rank):
    _, chosen = selected_taxa(names, matrix)
    lookup = {r['taxon']: r for r in summaries}
    values = [lookup[names[i]]['mean_difference'] * 100 for i in chosen]
    maxabs = max(max(map(abs, values)), 0.1)
    parts = start(f'{rank}-level within-pair differences',
                  'Mean tumour minus nonaffected relative abundance (percentage points)')
    x0, width = 560, 245
    parts.append(line(x0,100,x0,545,NAVY,1,1.3))
    for j, i in enumerate(chosen):
        v, yy = values[j], 125+j*44
        dx = v / maxabs * width
        parts += [text(32,yy+4,display_taxon(names[i]),14),
                  f'<rect x="{min(x0,x0+dx):.3f}" y="{yy-13}" width="{abs(dx):.3f}" height="22" fill="{GOLD if v>=0 else BLUE}"/>',
                  text(872,yy+4,f'{v:+.2f} pp',13,anchor='end')]
    parts += [text(x0-width,575,f'−{maxabs:.1f}',12,GREY,'middle'),
              text(x0,575,'0',12,GREY,'middle'),
              text(x0+width,575,f'+{maxabs:.1f}',12,GREY,'middle'),
              text(32,601,'Descriptive paired differences only; no inferential significance claim.',12,GREY)]
    return finish(parts)
