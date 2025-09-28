import matplotlib.pyplot as plt
import os
import random
from PIL import Image
from matplotlib.patches import Rectangle
from matplotlib import rcParams

# global font
rcParams['font.family'] = 'Marker Felt'

# Dir with images
ruta = "Images"  # <--- where your images are located

archivos = sorted([f for f in os.listdir(
    ruta) if f.endswith(('.png', '.jpg', '.jpeg'))])
loteria_dict = {i+1: archivos[i] for i in range(len(archivos))}
nums = list(range(1, len(archivos)+1))

# Generate 16 unique cards
cards = []
while len(cards) < 16:
    card = random.sample(nums, 16)
    if card not in cards:
        cards.append(card)

# Functon to create and save each card


def guardar_carta(card, indice):
    fig, axes = plt.subplots(4, 4, figsize=(
        8.66, 12.2), constrained_layout=False)
    fig.suptitle(
        f"Loteria Mascotas - Tabla {indice}", fontsize=40, fontweight="bold")

    for idx, ax in enumerate(axes.flat):
        num = card[idx]
        img_path = os.path.join(ruta, loteria_dict[num])

        # Redsize and plot image
        img = Image.open(img_path).resize((650, 850), Image.LANCZOS)
        ax.imshow(img)

        # Image name under each image
        ax.set_title(os.path.splitext(loteria_dict[num])[0],
                     fontsize=20, fontweight="bold", pad=4)

        ax.set_xticks([])
        ax.set_yticks([])
        ax.set_frame_on(True)
        for s in ax.spines.values():
            s.set_visible(True)
            s.set_edgecolor("black")
            s.set_linewidth(5)

    # # exterior border for the table card
    # fig.add_artist(Rectangle((0.01, 0.01), 0.98, 0.98,
    #                          transform=fig.transFigure,
    #                          fill=False, edgecolor="black", linewidth=8, zorder=1000))

    # Dir to save tables
    salida = f"Tables"  # <--- where to save the generated tables
    nombre_pdf = os.path.join(salida, f"Tabla_{indice}.pdf")

    plt.savefig(nombre_pdf, format="pdf", bbox_inches="tight")
    plt.close()
    print(f"Saved {nombre_pdf}")


# Save all cards
for i, card in enumerate(cards, 1):
    guardar_carta(card, i)
