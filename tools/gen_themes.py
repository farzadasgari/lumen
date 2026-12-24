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
