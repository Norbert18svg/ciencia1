from pathlib import Path
import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(
    page_title="Ciencia con soberanía",
    layout="wide",
    initial_sidebar_state="collapsed"
)

st.markdown("""
    <style>
        #MainMenu, header, footer, [data-testid="stToolbar"], [data-testid="stDecoration"] {
            display: none !important;
        }
        .stApp, .main, .block-container {
            padding: 0 !important;
            margin: 0 !important;
            max-width: 100% !important;
            overflow: hidden !important;
        }
        iframe {
            width: 100vw !important;
            height: 100vh !important;
            border: none !important;
            display: block !important;
        }
    </style>
""", unsafe_allow_html=True)

# Busca cualquier archivo .html en la misma carpeta que app.py
carpeta = Path(__file__).parent
archivos_html = list(carpeta.glob("*.html"))

if archivos_html:
    html_code = archivos_html[0].read_text(encoding="utf-8")
    components.html(html_code, height=900, scrolling=True)
else:
    # Muestra qué archivos sí ve Streamlit en esa carpeta para detectar el problema
    archivos_presentes = [f.name for f in carpeta.iterdir()]
    st.error(f"No hay ningún archivo .html junto a app.py. Archivos encontrados: {archivos_presentes}")
