from PIL import Image

# Charger l'image source (RGB)
img = Image.open("assets/medusa.png").convert("RGB")

# PALETTE STRUCTURÉE POUR L'ANIMATION
COLORS = [
    (0, 0, 0),       # 0: Fond (Transparent)
    
    # Groupe Rose Clair
    (255, 115, 167), # 1: ff73a7
    (255, 41, 178),  # 2: ff29b2
    
    # Groupe Rose Moyen / Foncé
    (158, 0, 87),    # 3: 9e0057
    (173, 0, 95),    # 4: ad005f
    
    # Groupe Bleu (Transition)
    (15, 75, 117),   # 5: 0f4b75
    (17, 74, 112),   # 6: 114a70
    
    # Autres couleurs de ton image (Détails)
    (229, 35, 122),  # 7: e5237a
    (7, 55, 92),     # 8: 07375c
    (0, 59, 104),    # 9: 003b68
    (255, 116, 166), # 10: ff74a6
    (233, 41, 113),  # 11: e92971
    (168, 0, 90)     # 12: a8005a
]

palette = []
for c in COLORS:
    palette.extend(c)
palette += [0] * (256 * 3 - len(palette))

pal_img = Image.new("P", (1, 1))
pal_img.putpalette(palette)

# Quantification sans mélange de couleurs
img_p = img.quantize(palette=pal_img, dither=Image.NONE)

# Sauvegarde avec l'index 0 transparent
img_p.save("assets/meduse_palette_exact.png", transparency=0)
print("✔ Image préparée avec les nouveaux index.")