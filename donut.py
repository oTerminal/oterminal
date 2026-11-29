"""Render the classic spinning ASCII donut into a looping animated SVG.

    python3 donut.py > donut.svg
"""
from math import cos, sin, pi, tau

W, H = 44, 22          # character grid
FRAMES = 90            # frames per loop
DURATION = 6           # seconds per loop
CHARS = ".,-~:;=!*#$@"
R1, R2, K2 = 1, 2, 5
K1 = W * K2 * 3 / (8 * (R1 + R2))


def frame(A, B):
    out = [[" "] * W for _ in range(H)]
    zbuf = [[0.0] * W for _ in range(H)]
    cA, sA, cB, sB = cos(A), sin(A), cos(B), sin(B)
    theta = 0.0
    while theta < tau:
        ct, st = cos(theta), sin(theta)
        phi = 0.0
        while phi < tau:
            cp, sp = cos(phi), sin(phi)
            cx, cy = R2 + R1 * ct, R1 * st
            x = cx * (cB * cp + sA * sB * sp) - cy * cA * sB
            y = cx * (sB * cp - sA * cB * sp) + cy * cA * cB
            z = K2 + cA * cx * sp + cy * sA
            ooz = 1 / z
            xp = int(W / 2 + K1 * ooz * x)
            yp = int(H / 2 - K1 * ooz * y * 0.5)
            L = cp * ct * sB - cA * ct * sp - sA * st + cB * (cA * st - ct * sA * sp)
            if L > 0 and 0 <= xp < W and 0 <= yp < H and ooz > zbuf[yp][xp]:
                zbuf[yp][xp] = ooz
                out[yp][xp] = CHARS[min(int(L * 8), len(CHARS) - 1)]
            phi += 0.02
        theta += 0.07
    return ["".join(r).rstrip() for r in out]


def esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def main():
    cw, lh = 8.4, 14          # char width / line height in px at 14px mono
    width, height = int(W * cw), int(H * lh) + 4
    slot = 100 / FRAMES
    parts = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" '
        f'viewBox="0 0 {width} {height}">',
        "<style>",
        "text{font:14px ui-monospace,SFMono-Regular,Menlo,Consolas,monospace;"
        "white-space:pre;fill:#8b8fa3}",
        f"g{{visibility:hidden;animation:f {DURATION}s linear infinite}}",
        f"@keyframes f{{0%{{visibility:visible}}{slot:.4f}%,100%{{visibility:hidden}}}}",
        "</style>",
    ]
    for i in range(FRAMES):
        t = i / FRAMES
        # A and B both complete whole turns so the loop is seamless
        lines = frame(t * 2 * tau, t * tau)
        delay = DURATION * i / FRAMES - DURATION  # negative: all frames start in sync
        parts.append(f'<g style="animation-delay:{delay:.4f}s">')
        for y, line in enumerate(lines):
            if line.strip():
                parts.append(f'<text x="0" y="{(y + 1) * lh}" xml:space="preserve">{esc(line)}</text>')
        parts.append("</g>")
    parts.append("</svg>")
    print("\n".join(parts))


if __name__ == "__main__":
    main()
