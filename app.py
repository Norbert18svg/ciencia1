from pathlib import Path
import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(
    page_title="Ciencia con soberanía",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# Oculta la interfaz de Streamlit y ajusta el iframe al 100% de la ventana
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

# Ruta al archivo HTML en la misma carpeta que app.py
html_path = Path(__file__).parent / "index.html"

if html_path.exists():
    html_code = html_path.read_text(encoding="utf-8")
    # scrolling=True es fundamental aquí porque tu HTML navega haciendo scroll entre secciones
    components.html(html_code, height=900, scrolling=True)
else:
    st.error("No se encontró 'index.html'. Asegúrate de subirlo a la misma carpeta que 'app.py'.")
