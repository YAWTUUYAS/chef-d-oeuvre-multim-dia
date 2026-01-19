from PIL import Image, ImageFilter
import math

WIDTH, HEIGHT = 800, 600

def generate_improved_background():
    img = Image.new("RGB", (WIDTH, HEIGHT))
    pixels = img.load()

    # Couleurs de base (Thématique Marine)
    color_top = (20, 100, 160)    # Bleu clair
    color_bottom = (5, 10, 30)     # Presque noir

    for y in range(HEIGHT):
        # 1. Facteur de profondeur (Quadratique pour l'absorption lumineuse)
        t = (y / HEIGHT) ** 1.5 
        
        # 2. Interpolation linéaire (LERP) entre haut et bas
        r_base = int(color_top[0] + (color_bottom[0] - color_top[0]) * t)
        g_base = int(color_top[1] + (color_bottom[1] - color_top[1]) * t)
        b_base = int(color_top[2] + (color_bottom[2] - color_top[2]) * t)

        for x in range(WIDTH):
            # 3. Simulation de rayons lumineux (Somme de sinus)
            # On crée des colonnes de lumière irrégulières
            light_rays = (
                math.sin(x * 0.01 + y * 0.005) * 0.5 +
                math.sin(x * 0.05 - y * 0.01) * 0.25 +
                math.sin(x * 0.1) * 0.1
            )
            
            # On n'applique les rayons que près de la surface
            ray_intensity = light_rays * (1 - t) * 40 

            r = max(0, min(255, int(r_base + ray_intensity)))
            g = max(0, min(255, int(g_base + ray_intensity * 1.2)))
            b = max(0, min(255, int(b_base + ray_intensity * 1.5)))

            pixels[x, y] = (r, g, b)

    # 4. Un léger flou pour lisser les bandes de couleurs (Banding)
    img = img.filter(ImageFilter.GaussianBlur(radius=2))
    
    img.save("assets/background_marin.png")
    print("Nouveau background généré avec rayons lumineux.")

if __name__ == "__main__":
    generate_improved_background()