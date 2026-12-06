#!/usr/bin/env python3
"""
Color toolkit for the material-design-3-ui skill. Python 3.8+, standard library only
(Pillow is optional and only needed for `from-image`).

Subcommands
  palette    SEED   Generate an M3-style light/dark scheme (+ status colors) from a seed color
  contrast   FG BG  WCAG contrast ratio and pass/fail
  harmony    SEED   Harmony colors (complementary, analogous, triadic, split, tetradic)
  gradient   A B    Perceptually smooth gradient (OKLab) as hex stops, CSS and Qt QSS
  from-image PATH   Suggest seed colors from a logo/image
  chart             Categorical chart palette + color-blind separation check
  convert    HEX    Show hex / rgb / hsl / oklch
  cvd        HEX..  Simulate color-vision deficiency for one or more colors

Method: tones are built so that tone t has CIE L* == t (same luminance guarantee as Material's
HCT tones), using OKLCH hue/chroma. It is an approximation of Material Color Utilities, not a
byte-exact copy. For release-critical branding, confirm with Material Theme Builder.
"""
import argparse, json, math, sys

# ---------------------------------------------------------------- color math
def hex_to_rgb(h):
    h = h.strip().lstrip("#")
    if len(h) == 3:
        h = "".join(ch * 2 for ch in h)
    if len(h) != 6:
        raise ValueError(f"bad hex color: {h!r}")
    return tuple(int(h[i:i + 2], 16) / 255 for i in (0, 2, 4))

def rgb_to_hex(rgb):
    return "#%02X%02X%02X" % tuple(round(max(0.0, min(1.0, c)) * 255) for c in rgb)

def _lin(c):
    return c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4

def _delin(c):
    c = max(0.0, min(1.0, c))
    return 12.92 * c if c <= 0.0031308 else 1.055 * c ** (1 / 2.4) - 0.055

def _cbrt(x):
    return math.copysign(abs(x) ** (1 / 3), x)

def linear_to_oklab(r, g, b):
    l = _cbrt(0.4122214708 * r + 0.5363325363 * g + 0.0514459929 * b)
    m = _cbrt(0.2119034982 * r + 0.6806995451 * g + 0.1073969566 * b)
    s = _cbrt(0.0883024619 * r + 0.2817188376 * g + 0.6299787005 * b)
    return (0.2104542553 * l + 0.7936177850 * m - 0.0040720468 * s,
            1.9779984951 * l - 2.4285922050 * m + 0.4505937099 * s,
            0.0259040371 * l + 0.7827717662 * m - 0.8086757660 * s)

def oklab_to_linear(L, a, b):
    l = (L + 0.3963377774 * a + 0.2158037573 * b) ** 3
    m = (L - 0.1055613458 * a - 0.0638541728 * b) ** 3
    s = (L - 0.0894841775 * a - 1.2914855480 * b) ** 3
    return (4.0767416621 * l - 3.3077115913 * m + 0.2309699292 * s,
            -1.2684380046 * l + 2.6097574011 * m - 0.3413193965 * s,
            -0.0041960863 * l - 0.7034186147 * m + 1.7076147010 * s)

def hex_to_oklab(h):
    return linear_to_oklab(*[_lin(c) for c in hex_to_rgb(h)])

def oklab_to_hex(L, a, b):
    return rgb_to_hex([_delin(c) for c in oklab_to_linear(L, a, b)])

def hex_to_oklch(h):
    L, a, b = hex_to_oklab(h)
    return L, math.hypot(a, b), math.degrees(math.atan2(b, a)) % 360

def oklch_to_hex(L, C, h):
    return oklab_to_hex(L, C * math.cos(math.radians(h)), C * math.sin(math.radians(h)))

def luminance(h):
    r, g, b = [_lin(c) for c in hex_to_rgb(h)]
    return 0.2126729 * r + 0.7151522 * g + 0.0721750 * b

def contrast(fg, bg):
    a, b = sorted((luminance(fg), luminance(bg)), reverse=True)
    return (a + 0.05) / (b + 0.05)

def delta_e(h1, h2):
    a, b = hex_to_oklab(h1), hex_to_oklab(h2)
    return math.dist(a, b) * 100

def rgb_to_hsl(h):
    import colorsys
    r, g, b = hex_to_rgb(h)
    hh, ll, ss = colorsys.rgb_to_hls(r, g, b)
    return hh * 360, ss * 100, ll * 100

# ---------------------------------------------------------------- tones
def _tone_to_y(t):
    return ((t + 16) / 116) ** 3 if t > 8 else t / 903.3

def _y_of(L, C, h):
    r, g, b = oklab_to_linear(L, C * math.cos(math.radians(h)), C * math.sin(math.radians(h)))
    return 0.2126729 * r + 0.7151522 * g + 0.0721750 * b, (r, g, b)

def tone_color(hue, chroma, tone):
    """Color of given OKLCH hue/chroma at CIE L* == tone, chroma reduced until it fits sRGB."""
    if tone <= 0:
        return "#000000"
    if tone >= 100:
        return "#FFFFFF"
    target = _tone_to_y(tone)
    c = chroma
    for _ in range(120):
        lo, hi = 0.0, 1.0
        for _ in range(42):
            mid = (lo + hi) / 2
            if _y_of(mid, c, hue)[0] < target:
                lo = mid
            else:
                hi = mid
        _, rgb = _y_of((lo + hi) / 2, c, hue)
        if all(-0.0005 <= v <= 1.0005 for v in rgb):
            return rgb_to_hex([_delin(v) for v in rgb])
        c *= 0.96
    g = _delin(target)
    return rgb_to_hex((g, g, g))

TONES = [0, 10, 20, 30, 40, 50, 60, 70, 80, 90, 95, 99, 100]

# ---------------------------------------------------------------- palette
VARIANTS = {            # primary chroma, secondary, tertiary, neutral, neutral-variant (OKLCH chroma)
    "tonal":    dict(primary=0.10, secondary=0.04, tertiary=0.06, neutral=0.010, nvariant=0.016, tert_shift=60),
    "vibrant":  dict(primary=0.16, secondary=0.07, tertiary=0.10, neutral=0.012, nvariant=0.020, tert_shift=45),
    "fidelity": dict(primary=None, secondary=0.045, tertiary=0.07, neutral=0.010, nvariant=0.016, tert_shift=60),
    "neutral":  dict(primary=0.03, secondary=0.02, tertiary=0.03, neutral=0.006, nvariant=0.010, tert_shift=60),
}

def harmonize(hue, toward, max_shift=15.0):
    d = ((toward - hue + 540) % 360) - 180
    return (hue + max(-max_shift, min(max_shift, d * 0.5))) % 360

def build(seed, variant="tonal"):
    L0, C0, h0 = hex_to_oklch(seed)
    v = VARIANTS[variant]
    pc = v["primary"] if v["primary"] is not None else max(C0, 0.05)
    if C0 < 0.02 and variant != "neutral":      # near-gray seed: stay calm instead of inventing a hue
        pc = max(C0, 0.02)
    pal = {
        "primary":   (h0, pc),
        "secondary": (h0, v["secondary"]),
        "tertiary":  ((h0 + v["tert_shift"]) % 360, v["tertiary"]),
        "neutral":   (h0, v["neutral"]),
        "nvariant":  (h0, v["nvariant"]),
        "error":     (27.0, 0.19),
        "success":   (harmonize(150.0, h0), 0.12),
        "warning":   (harmonize(80.0, h0), 0.12),
        "info":      (harmonize(245.0, h0), 0.12),
    }
    tone = lambda key, t: tone_color(pal[key][0], pal[key][1], t)
    tonal = {k: {t: tone(k, t) for t in TONES + [4, 6, 12, 17, 22, 24, 87, 92, 94, 96, 98]} for k in pal}

    def accent(key, light):
        if light:
            return dict(main=tonal[key][40], on=tonal[key][100], container=tonal[key][90], onContainer=tonal[key][10])
        return dict(main=tonal[key][80], on=tonal[key][20], container=tonal[key][30], onContainer=tonal[key][90])

    def scheme(light):
        n, nv = tonal["neutral"], tonal["nvariant"]
        out = {}
        for key in ("primary", "secondary", "tertiary", "error", "success", "warning", "info"):
            a = accent(key, light)
            out[key] = a["main"]
            out["on" + key[0].upper() + key[1:]] = a["on"]
            out[key + "Container"] = a["container"]
            out["on" + key[0].upper() + key[1:] + "Container"] = a["onContainer"]
        if light:
            out.update(surface=n[98], surfaceDim=n[87], surfaceBright=n[98],
                       surfaceContainerLowest=n[100], surfaceContainerLow=n[96], surfaceContainer=n[94],
                       surfaceContainerHigh=n[92], surfaceContainerHighest=n[90],
                       onSurface=n[10], onSurfaceVariant=nv[30], outline=nv[50], outlineVariant=nv[80],
                       inverseSurface=n[20], inverseOnSurface=n[95], inversePrimary=tonal["primary"][80])
        else:
            out.update(surface=n[6], surfaceDim=n[6], surfaceBright=n[24],
                       surfaceContainerLowest=n[4], surfaceContainerLow=n[10], surfaceContainer=n[12],
                       surfaceContainerHigh=n[17], surfaceContainerHighest=n[22],
                       onSurface=n[90], onSurfaceVariant=nv[80], outline=nv[60], outlineVariant=nv[30],
                       inverseSurface=n[90], inverseOnSurface=n[20], inversePrimary=tonal["primary"][40])
        out["background"] = out["surface"]
        out["onBackground"] = out["onSurface"]
        return out

    return {"seed": seed.upper(), "variant": variant, "light": scheme(True), "dark": scheme(False),
            "tones": {k: {str(t): tonal[k][t] for t in TONES} for k in ("primary", "secondary", "tertiary", "neutral", "nvariant", "error")}}

CHECKS = [("onPrimary", "primary", 4.5), ("onPrimaryContainer", "primaryContainer", 4.5),
          ("onSecondary", "secondary", 4.5), ("onSecondaryContainer", "secondaryContainer", 4.5),
          ("onTertiary", "tertiary", 4.5), ("onTertiaryContainer", "tertiaryContainer", 4.5),
          ("onError", "error", 4.5), ("onErrorContainer", "errorContainer", 4.5),
          ("onSuccess", "success", 4.5), ("onSuccessContainer", "successContainer", 4.5),
          ("onWarning", "warning", 4.5), ("onWarningContainer", "warningContainer", 4.5),
          ("onInfo", "info", 4.5), ("onInfoContainer", "infoContainer", 4.5),
          ("onSurface", "surface", 4.5), ("onSurfaceVariant", "surface", 4.5),
          ("onSurfaceVariant", "surfaceContainerHighest", 4.5),
          ("primary", "surface", 4.5), ("outline", "surface", 3.0), ("outlineVariant", "surface", 1.0)]

def run_checks(pal):
    rows = []
    for mode in ("light", "dark"):
        s = pal[mode]
        for fg, bg, need in CHECKS:
            r = contrast(s[fg], s[bg])
            rows.append((mode, fg, bg, r, need, r >= need))
    return rows

# ---------------------------------------------------------------- formatting
def fmt_palette(pal, fmt, mode):
    modes = ["light", "dark"] if mode == "both" else [mode]
    if fmt == "json":
        d = {m: pal[m] for m in modes}
        d.update(seed=pal["seed"], variant=pal["variant"])
        return json.dumps(d, indent=2)
    out = []
    for m in modes:
        s = pal[m]
        if fmt == "css":
            sel = ":root" if m == "light" else "@media (prefers-color-scheme: dark) { :root"
            out.append(f"{sel} {{")
            out += [f"  --md-{k.replace('_','-')}: {v};" for k, v in s.items()]
            out.append("}" if m == "light" else "} }")
        elif fmt == "python":
            out.append(f"{m.upper()} = {{")
            out += [f'    "{k}": "{v}",' for k, v in s.items()]
            out.append("}")
        elif fmt == "compose":
            out.append(f"// {m} scheme")
            out += [f"val md_{m}_{k} = Color(0xFF{v[1:]})" for k, v in s.items()]
        else:
            out.append(f"--- {m} ---")
            w = max(len(k) for k in s)
            out += [f"{k:<{w}}  {v}" for k, v in s.items()]
    return "\n".join(out)

# ---------------------------------------------------------------- harmony / gradient
def harmony(seed, scheme):
    L, C, h = hex_to_oklch(seed)
    offs = {"complementary": [180], "analogous": [-30, 30], "triadic": [120, 240],
            "split": [150, 210], "tetradic": [90, 180, 270], "monochrome": []}[scheme]
    out = [("seed", seed.upper())]
    for o in offs:
        out.append((f"{o:+d} deg", oklch_to_hex(L, C, (h + o) % 360)))
    if scheme == "monochrome":
        out += [(f"L{int(l*100)}", oklch_to_hex(l, C, h)) for l in (0.35, 0.55, 0.75, 0.9)]
    return out

def gradient(a, b, steps):
    A, B = hex_to_oklab(a), hex_to_oklab(b)
    stops = []
    for i in range(steps):
        t = i / (steps - 1)
        stops.append(oklab_to_hex(*[A[k] + (B[k] - A[k]) * t for k in range(3)]))
    return stops

# ---------------------------------------------------------------- color vision deficiency
CVD = {
    "protan": ((0.152286, 1.052583, -0.204868), (0.114503, 0.786281, 0.099216), (-0.003882, -0.048116, 1.051998)),
    "deutan": ((0.367322, 0.860646, -0.227968), (0.280085, 0.672501, 0.047413), (-0.011820, 0.042940, 0.968881)),
    "tritan": ((1.255528, -0.076749, -0.178779), (-0.078411, 0.930809, 0.147602), (0.004733, 0.691367, 0.303900)),
}

def simulate(hexc, kind):
    lin = [_lin(c) for c in hex_to_rgb(hexc)]
    m = CVD[kind]
    return rgb_to_hex([_delin(sum(m[i][j] * lin[j] for j in range(3))) for i in range(3)])

OKABE_ITO = ["#E69F00", "#56B4E9", "#009E73", "#F0E442", "#0072B2", "#D55E00", "#CC79A7", "#000000"]

def chart_palette(n, seed, mode):
    base = 0.62 if mode == "light" else 0.78
    C = 0.13
    h0 = hex_to_oklch(seed)[2] if seed else 250
    # alternate lightness so neighbours also differ in brightness (helps color-blind readers)
    return [oklch_to_hex(base + (0.09 if i % 2 else -0.06), C, (h0 + i * 360 / n) % 360) for i in range(n)]

def min_cvd_separation(colors):
    res = {}
    for kind in ["normal"] + list(CVD):
        sim = colors if kind == "normal" else [simulate(c, kind) for c in colors]
        res[kind] = min((delta_e(sim[i], sim[j]), i, j) for i in range(len(sim)) for j in range(i + 1, len(sim)))
    return res

# ---------------------------------------------------------------- image seed
def from_image(path, n):
    try:
        from PIL import Image
    except ImportError:
        sys.exit("Pillow is needed for from-image: pip install pillow")
    im = Image.open(path).convert("RGBA")
    im.thumbnail((120, 120))
    buckets = {}
    data = im.tobytes()
    total = 0
    for i in range(0, len(data), 4):
        r, g, b, a = data[i:i + 4]
        if a < 200:
            continue
        total += 1
        key = (r >> 4, g >> 4, b >> 4)
        e = buckets.setdefault(key, [0, 0, 0, 0])
        e[0] += r; e[1] += g; e[2] += b; e[3] += 1
    cands = []
    for cnt in buckets.values():
        k = cnt[3]
        if k < 0.015 * max(total, 1):      # ignore anti-aliasing / noise colors
            continue
        hx = rgb_to_hex((cnt[0] / k / 255, cnt[1] / k / 255, cnt[2] / k / 255))
        L, C, h = hex_to_oklch(hx)
        if L < 0.15 or L > 0.96:
            continue
        cands.append((k * (C + 0.03), hx, C))
    cands.sort(reverse=True)
    picked = []
    for score, hx, C in cands:
        if all(delta_e(hx, p) > 12 for p in picked):
            picked.append(hx)
        if len(picked) == n:
            break
    return picked

# ---------------------------------------------------------------- CLI
def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    p = sub.add_parser("palette"); p.add_argument("seed")
    p.add_argument("--variant", choices=VARIANTS, default="tonal")
    p.add_argument("--format", choices=["table", "json", "css", "python", "compose"], default="table")
    p.add_argument("--mode", choices=["light", "dark", "both"], default="both")
    p.add_argument("--no-check", action="store_true")
    p = sub.add_parser("contrast"); p.add_argument("fg"); p.add_argument("bg")
    p = sub.add_parser("harmony"); p.add_argument("seed")
    p.add_argument("--scheme", choices=["complementary", "analogous", "triadic", "split", "tetradic", "monochrome"], default="analogous")
    p = sub.add_parser("gradient"); p.add_argument("a"); p.add_argument("b"); p.add_argument("--steps", type=int, default=5)
    p = sub.add_parser("from-image"); p.add_argument("path"); p.add_argument("--n", type=int, default=5)
    p = sub.add_parser("chart"); p.add_argument("--n", type=int, default=6); p.add_argument("--seed")
    p.add_argument("--mode", choices=["light", "dark"], default="light"); p.add_argument("--safe", action="store_true")
    p = sub.add_parser("convert"); p.add_argument("hex")
    p = sub.add_parser("cvd"); p.add_argument("hexes", nargs="+")
    a = ap.parse_args()

    if a.cmd == "palette":
        pal = build(a.seed, a.variant)
        print(fmt_palette(pal, a.format, a.mode))
        if not a.no_check and a.format == "table":
            print("\nContrast checks (need >= target):")
            bad = 0
            for mode, fg, bg, r, need, ok in run_checks(pal):
                if not ok or "-v" in sys.argv:
                    print(f"  FAIL {mode:5} {fg} on {bg}: {r:.2f} (need {need})")
                bad += (not ok)
            print("  all checks passed" if not bad else f"  {bad} check(s) failed: adjust the seed/variant or pick other tones")
    elif a.cmd == "contrast":
        r = contrast(a.fg, a.bg)
        print(f"{r:.2f}:1  normal text(4.5) {'PASS' if r >= 4.5 else 'FAIL'} | large text/UI(3.0) {'PASS' if r >= 3 else 'FAIL'} | AAA(7.0) {'PASS' if r >= 7 else 'FAIL'}")
    elif a.cmd == "harmony":
        for name, hx in harmony(a.seed, a.scheme):
            print(f"{name:>12}  {hx}")
    elif a.cmd == "gradient":
        stops = gradient(a.a, a.b, a.steps)
        print("stops:", " ".join(stops))
        print(f"CSS : linear-gradient(135deg, {', '.join(stops)})")
        qss = ", ".join(f"stop:{i/(len(stops)-1):.2f} {c}" for i, c in enumerate(stops))
        print(f"QSS : qlineargradient(x1:0, y1:0, x2:1, y2:1, {qss})")
        print("note: gradients carry no meaning; keep text contrast >= 4.5 against the WORST stop behind it")
    elif a.cmd == "from-image":
        for hx in from_image(a.path, a.n):
            L, C, h = hex_to_oklch(hx)
            print(f"{hx}  chroma {C:.2f}  hue {h:.0f}")
    elif a.cmd == "chart":
        cols = OKABE_ITO[:a.n] if a.safe else chart_palette(a.n, a.seed, a.mode)
        print(" ".join(cols))
        for kind, (d, i, j) in min_cvd_separation(cols).items():
            need = 10 if kind == "normal" else 6
            flag = "ok" if d >= need else "CLOSE: add direct labels/patterns/markers, or use --safe"
            print(f"  {kind:7} closest pair #{i+1}/#{j+1}: dE {d:.1f}  {flag}")
    elif a.cmd == "convert":
        r = hex_to_rgb(a.hex); h, s, l = rgb_to_hsl(a.hex); L, C, hh = hex_to_oklch(a.hex)
        print(f"hex   {a.hex.upper()}\nrgb   {round(r[0]*255)}, {round(r[1]*255)}, {round(r[2]*255)}\n"
              f"hsl   {h:.0f}, {s:.0f}%, {l:.0f}%\noklch {L:.3f} {C:.3f} {hh:.0f}\nlum   {luminance(a.hex):.4f}")
    elif a.cmd == "cvd":
        for hx in a.hexes:
            print(f"{hx.upper()}: " + "  ".join(f"{k} {simulate(hx, k)}" for k in CVD))

if __name__ == "__main__":
    main()
