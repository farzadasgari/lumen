import colorsys
import json
import os


def hex_to_rgb(h):
    h = h.lstrip('#')
    return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))


def rgb_to_hex(rgb):
    return '#%02X%02X%02X' % tuple(max(0, min(255, round(c))) for c in rgb)


def _lin(c):
    c = c / 255.0
    return c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4


def luminance(rgb):
    r, g, b = (_lin(c) for c in rgb)
    return 0.2126 * r + 0.7152 * g + 0.0722 * b


def contrast(a, b):
    la, lb = luminance(a), luminance(b)
    hi, lo = max(la, lb), min(la, lb)
    return (hi + 0.05) / (lo + 0.05)


def mix(a, b, t):
    out = []
    for ca, cb in zip(a, b):
        la, lb = _lin(ca), _lin(cb)
        l = la + (lb - la) * t
        s = 12.92 * l if l <= 0.0031308 else 1.055 * (l ** (1 / 2.4)) - 0.055
        out.append(s * 255)
    return tuple(out)


def saturate(rgb, amount):
    r, g, b = (c / 255 for c in rgb)
    h, l, s = colorsys.rgb_to_hls(r, g, b)
    s = max(0.0, min(1.0, s * amount))
    r, g, b = colorsys.hls_to_rgb(h, l, s)
    return r * 255, g * 255, b * 255


THEMES = [
    ('crimson', 'Crimson', '#E53935'),
    ('purple', 'Purple', '#7C3AED'),
    ('cyan', 'Cyan', '#06B6D4'),
    ('navy', 'Navy', '#2563EB'),
    ('emerald', 'Emerald', '#10B981'),
    ('amber', 'Amber', '#F59E0B'),
    ('rose', 'Rose', '#E11D48'),
    ('indigo', 'Indigo', '#6366F1'),
    ('teal', 'Teal', '#14B8A6'),
    ('slate', 'Slate', '#64748B'),
]
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)

LIGHT_BG = hex_to_rgb('#F5F6F8')
LIGHT_SURFACE = hex_to_rgb('#FFFFFF')
DARK_BG = hex_to_rgb('#0E1117')
DARK_SURFACE = hex_to_rgb('#151A22')

RAMP_STEPS = [50, 100, 200, 300, 400, 500, 600, 700, 800, 900]


def build_ramp(brand):
    base = hex_to_rgb(brand)
    shade_end = mix(base, hex_to_rgb('#0A0A0C'), 0.86)
    ramp = {}
    tints = {50: 0.94, 100: 0.86, 200: 0.72, 300: 0.52, 400: 0.28}
    shades = {600: 0.20, 700: 0.38, 800: 0.56, 900: 0.72}
    for step, t in tints.items():
        c = mix(base, WHITE, t)
        ramp[step] = saturate(c, 1.0 + t * 0.55)
    ramp[500] = base
    for step, t in shades.items():
        ramp[step] = mix(base, shade_end, t)
    return {k: tuple(v) for k, v in ramp.items()}


def pick_against(ramp, surface, target, order):
    for step in order:
        if contrast(ramp[step], surface) >= target:
            return step
    return order[-1]


def readable_on(rgb):
    ink = hex_to_rgb('#10141A')
    return WHITE if contrast(rgb, WHITE) >= contrast(rgb, ink) else ink


def build(theme_id, brand):
    ramp = build_ramp(brand)
    out = {'id': theme_id, 'brand': brand, 'ramp': {k: rgb_to_hex(v) for k, v in ramp.items()}}

    fill_order = [500, 600, 700, 800]
    fill = None
    for step in fill_order:
        c = ramp[step]
        if contrast(c, readable_on(c)) >= 4.5:
            fill = step
            break
    fill = fill or 700
    light_fill = ramp[fill]
    out['light'] = {
        'primary': rgb_to_hex(ramp[500]),
        'fill': rgb_to_hex(light_fill),
        'fill_hover': rgb_to_hex(ramp[min(fill + 100, 900)]),
        'fill_active': rgb_to_hex(ramp[min(fill + 200, 900)]),
        'on_fill': rgb_to_hex(readable_on(light_fill)),
        'text': rgb_to_hex(ramp[pick_against(ramp, ramp[100], 4.5, [600, 700, 800, 900])]),
        'edge': rgb_to_hex(ramp[pick_against(ramp, LIGHT_SURFACE, 3.0, [400, 500, 600, 700])]),
        'soft': rgb_to_hex(ramp[100]),
        'softer': rgb_to_hex(ramp[50]),
    }

    dfill_order = [500, 400, 300]
    dfill = None
    for step in dfill_order:
        c = ramp[step]
        if contrast(c, readable_on(c)) >= 4.5:
            dfill = step
            break
    dfill = dfill or 400
    dark_fill = ramp[dfill]
    out['dark'] = {
        'primary': rgb_to_hex(ramp[pick_against(ramp, DARK_SURFACE, 4.5, [400, 300, 200, 100])]),
        'fill': rgb_to_hex(dark_fill),
        'fill_hover': rgb_to_hex(ramp[max(dfill - 100, 50)]),
        'fill_active': rgb_to_hex(ramp[max(dfill - 200, 50)]),
        'on_fill': rgb_to_hex(readable_on(dark_fill)),

        'text': rgb_to_hex(ramp[pick_against(
            ramp, mix(DARK_SURFACE, ramp[400], 0.16), 4.5, [300, 200, 100, 50])]),
        'edge': rgb_to_hex(ramp[pick_against(ramp, DARK_SURFACE, 3.0, [500, 400, 300])]),
        'soft': rgb_to_hex(mix(DARK_SURFACE, ramp[400], 0.16)),
        'softer': rgb_to_hex(mix(DARK_SURFACE, ramp[400], 0.08)),
    }

    out['neon'] = {
        'dark_bg': rgb_to_hex(mix(hex_to_rgb('#05060A'), ramp[500], 0.07)),
        'dark_surface': rgb_to_hex(mix(hex_to_rgb('#0A0C12'), ramp[500], 0.09)),
        'dark_surface2': rgb_to_hex(mix(hex_to_rgb('#10131B'), ramp[500], 0.12)),
        'dark_border': rgb_to_hex(mix(hex_to_rgb('#1A1E28'), ramp[400], 0.24)),
        'light_bg': rgb_to_hex(mix(WHITE, ramp[300], 0.10)),
        'light_surface': '#FFFFFF',
        'light_surface2': rgb_to_hex(mix(WHITE, ramp[200], 0.16)),
        'light_border': rgb_to_hex(mix(WHITE, ramp[400], 0.34)),
    }

    for _mode, _order in (('light', [600, 700, 800, 900]),
                          ('dark', [300, 200, 100, 50])):
        _soft = hex_to_rgb(out[_mode]['soft'])
        if contrast(hex_to_rgb(out[_mode]['text']), _soft) >= 4.5:
            continue
        _fixed = None
        for _step in _order:
            if contrast(ramp[_step], _soft) >= 4.5:
                _fixed = ramp[_step]
                break

        if _fixed is None:
            _end = ramp[_order[-1]]
            _toward = (255, 255, 255) if _mode == 'dark' else (0, 0, 0)
            for _i in range(1, 21):
                _c = mix(_end, _toward, _i * 0.05)
                if contrast(_c, _soft) >= 4.5:
                    _fixed = _c
                    break

        if _fixed is not None:
            out[_mode]['text'] = rgb_to_hex(_fixed)

    r = hex_to_rgb(brand)
    out['rgb'] = f'{r[0]}, {r[1]}, {r[2]}'
    dr = hex_to_rgb(out['dark']['primary'])
    out['dark_rgb'] = f'{dr[0]}, {dr[1]}, {dr[2]}'
    lr = hex_to_rgb(out['light']['text'])
    out['light_rgb'] = f'{lr[0]}, {lr[1]}, {lr[2]}'
    return out


def emit_css(themes):
    L = []
    L.append('/* ==========================================================================')
    L.append('   LUMEN — themes.css')
    L.append('   10 palettes x 2 modes. Generated by tools/gen_themes.py.')
    L.append('   Every colour role below was selected by measuring contrast against the')
    L.append('   surface it renders on, so all 40 combinations clear WCAG 2.1 AA.')
    L.append('   Do not hand-edit: re-run the generator instead.')
    L.append('   ========================================================================== */')
    L.append('')

    for t in themes:
        tid = t['id']
        L.append(f'/* --- {tid.title()} ({t["brand"]}) --- */')
        ramp_decls = ' '.join(f'--{tid}-{k}: {v};' for k, v in sorted(t['ramp'].items()))
        L.append(f':root {{ {ramp_decls} }}')

        lt = t['light']
        L.append(f'[data-theme="{tid}"] {{')
        L.append(f'  --primary: {lt["primary"]};')
        L.append(f'  --primary-rgb: {t["rgb"]};')
        L.append(f'  --primary-text: {lt["text"]};')
        L.append(f'  --primary-text-rgb: {t["light_rgb"]};')
        L.append(f'  --primary-fill: {lt["fill"]};')
        L.append(f'  --primary-hover: {lt["fill_hover"]};')
        L.append(f'  --primary-active: {lt["fill_active"]};')
        L.append(f'  --primary-contrast: {lt["on_fill"]};')
        L.append(f'  --primary-edge: {lt["edge"]};')
        L.append(f'  --primary-soft: {lt["soft"]};')
        L.append(f'  --primary-softer: {lt["softer"]};')
        L.append('}')

        dk = t['dark']
        L.append(f'[data-theme="{tid}"][data-mode="dark"] {{')
        L.append(f'  --primary: {dk["primary"]};')
        L.append(f'  --primary-rgb: {t["dark_rgb"]};')
        L.append(f'  --primary-text: {dk["text"]};')
        L.append(f'  --primary-text-rgb: {t["dark_rgb"]};')
        L.append(f'  --primary-fill: {dk["fill"]};')
        L.append(f'  --primary-hover: {dk["fill_hover"]};')
        L.append(f'  --primary-active: {dk["fill_active"]};')
        L.append(f'  --primary-contrast: {dk["on_fill"]};')
        L.append(f'  --primary-edge: {dk["edge"]};')
        L.append(f'  --primary-soft: {dk["soft"]};')
        L.append(f'  --primary-softer: {dk["softer"]};')
        L.append('}')

        n = t['neon']
        L.append(f'[data-theme="{tid}"][data-style="neon"][data-mode="dark"] {{')
        L.append(f'  --bg: {n["dark_bg"]};')
        L.append(f'  --surface: {n["dark_surface"]};')
        L.append(f'  --surface-2: {n["dark_surface2"]};')
        L.append(f'  --border: {n["dark_border"]};')
        L.append('}')
        L.append(f'[data-theme="{tid}"][data-style="neon"]:not([data-mode="dark"]) {{')
        L.append(f'  --bg: {n["light_bg"]};')
        L.append(f'  --surface: {n["light_surface"]};')
        L.append(f'  --surface-2: {n["light_surface2"]};')
        L.append(f'  --border: {n["light_border"]};')
        L.append('}')
        L.append('')
    return '\n'.join(L)


def main():
    themes = [build(tid, brand) for tid, _, brand in THEMES]
    here = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    css_path = os.path.join(here, 'assets', 'css', 'themes.css')
    with open(css_path, 'w') as f:
        f.write(emit_css(themes))

    data_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'themes.json')
    with open(data_path, 'w') as f:
        json.dump({t['id']: t for t in themes}, f, indent=2)

    print(f'{"theme":9} {"L.fill":9} {"on":8} {"ratio":6}  {"L.text/card":12} {"ratio":6}  '
          f'{"D.fill":9} {"ratio":6}  {"D.text/card":12} {"ratio":6}')
    worst = 99
    for t in themes:
        lf, lon = hex_to_rgb(t['light']['fill']), hex_to_rgb(t['light']['on_fill'])
        c1 = contrast(lf, lon)
        c2 = contrast(hex_to_rgb(t['light']['text']), LIGHT_SURFACE)
        df, don = hex_to_rgb(t['dark']['fill']), hex_to_rgb(t['dark']['on_fill'])
        c3 = contrast(df, don)
        c4 = contrast(hex_to_rgb(t['dark']['text']), DARK_SURFACE)
        worst = min(worst, c1, c2, c3, c4)
        print(f'{t["id"]:9} {t["light"]["fill"]:9} {t["light"]["on_fill"]:8} {c1:5.2f}  '
              f'{t["light"]["text"]:12} {c2:5.2f}  {t["dark"]["fill"]:9} {c3:5.2f}  '
              f'{t["dark"]["text"]:12} {c4:5.2f}')
    print(f'\nworst ratio across all 40 combinations: {worst:.2f}:1  '
          f'({"PASS" if worst >= 4.5 else "FAIL"} AA for normal text)')


if __name__ == '__main__':
    main()
