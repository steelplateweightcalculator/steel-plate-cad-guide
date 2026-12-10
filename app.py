from base64 import b64encode
from pathlib import Path

import streamlit as st

APP_DIR = Path(__file__).resolve().parent
IMAGE_FILES = (
    "cnc-plasma-steel-plate.webp",
    "freecad-part-sketch.webp",
    "thermal-cut-steel-edge.webp",
    "formed-holes-sheet-metal.webp",
)
PAGE_TITLE = "Steel Plate Weight from CAD Face Area | Formula & Estimator"

st.set_page_config(page_title=PAGE_TITLE)


@st.cache_data(show_spinner=False)
def load_article() -> str:
    html = (APP_DIR / "article.html").read_text(encoding="utf-8")
    for filename in IMAGE_FILES:
        encoded = b64encode((APP_DIR / filename).read_bytes()).decode("ascii")
        html = html.replace(
            f'src="{filename}"',
            f'src="data:image/webp;base64,{encoded}"',
        )
    return html


article, footer = load_article().split("<!-- estimator -->", maxsplit=1)
st.html(article)

st.header("CAD plate weight estimator", anchor="cad-estimator")
st.caption("Enter the net face area for one flat plate. Through-cut openings should already be excluded.")
area_column, thickness_column = st.columns(2)
net_area = area_column.number_input(
    "Net face area (mm²)", min_value=0.01, value=320_000.0, step=100.0
)
thickness = thickness_column.number_input(
    "Thickness (mm)", min_value=0.01, value=8.0, step=0.1
)
density_column, quantity_column = st.columns(2)
density = density_column.number_input(
    "Material density (kg/m³)", min_value=1, value=7_850, step=10
)
quantity = quantity_column.number_input("Quantity", min_value=1, value=16, step=1)

volume_cm3 = net_area * thickness / 1_000
mass_kg = net_area * thickness * density / 1_000_000_000
volume, mass, batch = st.columns(3)
volume.metric("Volume per plate", f"{volume_cm3:,.1f} cm³")
mass.metric("Weight per plate", f"{mass_kg:,.2f} kg")
batch.metric("Batch weight", f"{mass_kg * quantity:,.2f} kg")

st.html(footer)
