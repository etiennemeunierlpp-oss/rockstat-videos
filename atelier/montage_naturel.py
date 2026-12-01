"""Montage réaliste et naturel (Etienne, 01/12/2026) : coupes franches entre les plans.
Retire du Video.tsx final : zoom/flou/whip/glitch d'entrée de plan, zoom lent (Ken Burns),
flashs blancs/roses, tremblements d'écran et light leaks. Les incrustations (logo, abonne-toi,
compteurs...) ne changent pas. Idempotent ; lancé par bootstrap.sh après tous les patchs.
Usage : python3 montage_naturel.py [chemin Video.tsx]"""
import sys

p = sys.argv[1] if len(sys.argv) > 1 else "remotion/src/Video.tsx"
s = open(p, encoding="utf-8").read()
if "MONTAGE_NATUREL" in s:
    print("montage naturel : déjà appliqué"); sys.exit(0)
R = [
    # plan : aucune animation d'entrée, aucun zoom lent
    ('const kb = interpolate(f, [0, shot.dur], [1.0, 1.08]);', 'const kb = 1; // MONTAGE_NATUREL'),
    ('const kind = shot.trans || (shot.cut === "section" ? "whip" : "punch");', 'const kind: string = "cut";'),
    ('    default:\n      transform = `scale(', '    case "cut": break;\n    default:\n      transform = `scale('),
    # pas de flash aux changements de partie
    ('{s.cut === "section" && i > 0 ? <Flash color={i % 3 === 0 ? PINK : "white"} /> : null}', ''),
    # ni tremblement, ni light leak, ni flash
    ('const shakes = p.shakes || [];', 'const shakes: number[] = [];'),
    ('{(p.leaks || []).map(', '{([] as { src: string; frame: number; dur: number }[]).map('),
    ('{(p.flashes || []).map(', '{([] as number[]).map('),
]
for a, b in R:
    if a not in s:
        sys.exit(f"montage naturel : motif introuvable -> {a[:60]}")
    s = s.replace(a, b, 1)
open(p, "w", encoding="utf-8").write(s)
print("montage naturel : coupes franches (0 zoom, 0 flash, 0 tremblement)")
