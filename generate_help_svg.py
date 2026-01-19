import os

def create_svg_icon(filename, color_main):
    # On utilise les balises apprises en TP3 : circle et path (pour la forme de l'oeil)
    # L'oeil est composé d'une forme en amande (path) et d'un iris (circle)
    svg_template = f"""<svg width="100" height="100" viewBox="0 0 100 100" xmlns="http://www.w3.org/2000/svg">
    <circle cx="50" cy="50" r="48" stroke="{color_main}" stroke-width="2" fill="none" opacity="0.3" />
    
    <path d="M 15 50 Q 50 15 85 50 Q 50 85 15 50" 
          stroke="{color_main}" stroke-width="5" fill="none" />
    
    <circle cx="50" cy="50" r="15" fill="{color_main}" />
    
    <circle cx="50" cy="50" r="7" fill="#081937" />
</svg>"""

    if not os.path.exists("assets"):
        os.makedirs("assets")
        
    with open(f"assets/{filename}.svg", "w") as f:
        f.write(svg_template)
    print(f"Asset généré : assets/{filename}.svg")

if __name__ == "__main__":
    # Génération des deux états du bouton
    create_svg_icon("help_idle", "white")
    create_svg_icon("help_active", "#00ffff") # Cyan pour l'appui