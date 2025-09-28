import matplotlib.pyplot as plt
import os
from PIL import Image
from matplotlib.patches import Rectangle
from matplotlib import rcParams

# Use your preferred font
rcParams['font.family'] = 'Marker Felt'

# Folder with your images
ruta = "Images"  # <--- replace with your "Images" folder
archivos = sorted([f for f in os.listdir(
    ruta) if f.endswith(('.png', '.jpg', '.jpeg'))])

# Folder where you want to save the PDFs
salida = "Cards"  # <--- replace with your output folder

# Size of each card (cm → inches)
ancho_cm, alto_cm = 10, 14
ancho_in, alto_in = ancho_cm / 2.54, alto_cm / 2.54  # convert to inches
for i, archivo in enumerate(archivos, 1):
    fig, ax = plt.subplots(figsize=(ancho_in, alto_in))

    img_path = os.path.join(ruta, archivo)
    img = Image.open(img_path).resize((700, 950), Image.LANCZOS)
    ax.imshow(img)

    # Title under each image
    ax.set_title(os.path.splitext(archivo)[0],
                 fontsize=24, fontweight="bold", pad=10)

    # Hide ticks but keep frame
    ax.set_xticks([])
    ax.set_yticks([])
    ax.set_frame_on(True)

    # Bolder border around each image
    for s in ax.spines.values():
        s.set_visible(True)
        s.set_edgecolor("black")
        s.set_linewidth(5)

    # Outer border for the card
    fig.add_artist(Rectangle((0.01, 0.01), 0.98, 0.98,
                             transform=fig.transFigure,
                             fill=False, edgecolor="black",
                             linewidth=10, zorder=1000))

    # 🔹 Add the index number onto the card (top-left corner)
    ax.text(0.02, 0.05, str(i),
            transform=ax.transAxes,   # relative to axes (0–1)
            fontsize=36, fontweight="bold",
            color="black",
            bbox=dict(facecolor="white", edgecolor="black", boxstyle="round,pad=0.3"))

    # Save as PDF
    base_name = os.path.splitext(archivo)[0]
    nombre_pdf = os.path.join(salida, f"Tarjeta_{i}_{base_name}.pdf")
    plt.savefig(nombre_pdf, format="pdf", bbox_inches="tight")
    plt.close()
    print(f"✅ Saved {nombre_pdf}")
