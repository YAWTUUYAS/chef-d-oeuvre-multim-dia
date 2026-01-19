import os

os.makedirs("assets", exist_ok=True)

def generate_algue_svg(filename, curve, color):
    svg = f"""
<svg xmlns="http://www.w3.org/2000/svg" width="80" height="250" viewBox="0 0 80 250">
  <path d="{curve}"
        stroke="{color}"
        stroke-width="12"
        fill="none"
        stroke-linecap="round"
        opacity="0.75"/>
</svg>
"""
    with open(filename, "w") as f:
        f.write(svg)

# Algue 1 : droite
generate_algue_svg(
    "assets/algue1.svg",
    "M40 250 C 40 180, 40 120, 40 40",
    "#2ecc71"
)

# Algue 2 : courbée à gauche
generate_algue_svg(
    "assets/algue2.svg",
    "M40 250 C 20 180, 60 120, 30 40",
    "#27ae60"
)

# Algue 3 : ondulée
generate_algue_svg(
    "assets/algue3.svg",
    "M40 250 C 60 200, 20 140, 50 80",
    "#1abc9c"
)

print("SVG des algues générés dans assets/")

