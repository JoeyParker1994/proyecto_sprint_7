import pandas as pd
import plotly.express as px
import streamlit as st
import os
import requests
from streamlit_lottie import st_lottie

st.set_page_config(
    page_title="EVA-01 Analytics Pro",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="expanded",
)


def load_lottieurl(url):
    try:
        r = requests.get(url)
        if r.status_code != 200:
            return None
        return r.json()
    except:
        return None


lottie_car = load_lottieurl(
    "https://assets5.lottiefiles.com/packages/lf20_p5yqaevz.json"
)
lottie_analytics = load_lottieurl(
    "https://lottie.host/0a86616a-ed0d-4581-9319-74d32049e6f3/O0O6p4E7n3.json"
)

if not lottie_analytics:
    lottie_analytics = load_lottieurl(
        "https://assets9.lottiefiles.com/packages/lf20_qp1q7mct.json"
    )

st.markdown(
    """
<style>
    @import url('https://fonts.googleapis.com/css2?family=Roboto:wght@300;400;700&display=swap');

    .stApp {
        background-color: #0E0E12; 
        background-image: 
            linear-gradient(180deg, rgba(14,14,18,1) 0%, rgba(20,10,30,1) 100%);
        font-family: 'Roboto', sans-serif;
    }

    h1, h2, h3 {
        color: #FFFFFF !important;
        font-weight: 700;
        text-shadow: 0px 0px 10px rgba(157, 0, 255, 0.5);
    }
    
    h1 {
        background: linear-gradient(90deg, #39FF14, #9D00FF);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        font-size: 3rem !important;
    }

    p, li, label, .stMarkdown {
        color: #E0E0E0 !important;
        font-size: 1.1rem;
        line-height: 1.6;
    }

    div[data-testid="stMetric"] {
        background-color: rgba(255, 255, 255, 0.05);
        border: 1px solid rgba(157, 0, 255, 0.3);
        border-radius: 10px;
        padding: 15px;
        backdrop-filter: blur(5px);
        transition: transform 0.2s;
    }
    div[data-testid="stMetric"]:hover {
        transform: scale(1.02);
        border-color: #39FF14;
    }
    
    div[data-testid="stMetricValue"] {
        color: #39FF14 !important;
        text-shadow: 0px 0px 10px rgba(57, 255, 20, 0.4);
    }

    .stButton>button {
        background: linear-gradient(45deg, #4B0082, #9D00FF);
        color: white;
        border: none;
        border-radius: 20px;
        font-weight: bold;
        transition: all 0.3s;
    }
    .stButton>button:hover {
        background: linear-gradient(45deg, #006400, #39FF14);
        color: black;
        box-shadow: 0 0 15px #39FF14;
    }

    .stTabs [data-baseweb="tab-list"] {
        gap: 10px;
    }
    .stTabs [data-baseweb="tab"] {
        background-color: rgba(255,255,255,0.05);
        border-radius: 5px;
        color: #E0E0E0;
    }
    .stTabs [aria-selected="true"] {
        background-color: #9D00FF !important;
        color: white !important;
        font-weight: bold;
    }
</style>
""",
    unsafe_allow_html=True,
)

directory = os.path.dirname(os.path.abspath(__file__))
file_path = os.path.join(directory, "vehicles_us.csv")

try:
    car_data = pd.read_csv(file_path)
    car_data["manufacturer"] = car_data["model"].apply(lambda x: str(x).split()[0])
except FileNotFoundError:
    st.error("⚠️ ERROR CRÍTICO: No se encontró el archivo de datos.")
    st.stop()
except Exception as e:
    st.error(f"⚠️ Error al leer el archivo: {e}")
    st.stop()

st.sidebar.markdown(
    """
    <div style="text-align: center;">
        <img src="https://cdn-icons-png.flaticon.com/512/3135/3135715.png" width="80" />
        <h2 style="color: #39FF14; margin-top: 10px;">Panel EVA-01</h2>
    </div>
    """,
    unsafe_allow_html=True,
)
st.sidebar.markdown("---")

st.sidebar.header("🎛️ Configuración de Sensores")

solo_4wd = st.sidebar.checkbox("Activación 4WD", value=False)

lista_fabricantes = sorted(car_data["manufacturer"].astype(str).unique())
fabricante_seleccionado = st.sidebar.multiselect(
    "Filtrar por Fabricante", lista_fabricantes
)

min_year = int(car_data["model_year"].min())
max_year = int(car_data["model_year"].max())
year_range = st.sidebar.slider(
    "Sincronización de Año", min_year, max_year, (min_year, max_year)
)

min_price = int(car_data["price"].min())
max_price = int(car_data["price"].max())
price_range = st.sidebar.slider(
    "Rango de Precios ($)", min_price, max_price, (min_price, max_price)
)

car_data_filtered = car_data.copy()

if solo_4wd:
    car_data_filtered = car_data_filtered[car_data_filtered["is_4wd"] == 1]

if fabricante_seleccionado:
    car_data_filtered = car_data_filtered[
        car_data_filtered["manufacturer"].isin(fabricante_seleccionado)
    ]

car_data_filtered = car_data_filtered[
    (car_data_filtered["model_year"] >= year_range[0])
    & (car_data_filtered["model_year"] <= year_range[1])
]

car_data_filtered = car_data_filtered[
    (car_data_filtered["price"] >= price_range[0])
    & (car_data_filtered["price"] <= price_range[1])
]

st.sidebar.markdown("---")
if lottie_analytics:
    with st.sidebar:
        st_lottie(lottie_analytics, height=150, key="sidebar_anim")

col_logo, col_title = st.columns([1, 4])

with col_logo:
    if lottie_car:
        st_lottie(lottie_car, height=150, key="car_anim")
    else:
        st.image("https://cdn-icons-png.flaticon.com/512/741/741407.png", width=100)

with col_title:
    st.title("SISTEMA DE ANÁLISIS")
    st.markdown("**PROYECTO EVA | SPRINT 7**")

st.markdown("---")

col1, col2, col3 = st.columns(3)
col1.metric("Vehículos Rastreados", len(car_data_filtered))
col2.metric("Valor de Mercado Promedio", f"${car_data_filtered['price'].mean():,.0f}")
col3.metric(
    "Año Modelo Promedio",
    int(car_data_filtered["model_year"].mean()) if not car_data_filtered.empty else 0,
)

st.markdown("---")

if car_data_filtered.empty:
    st.warning(
        "⚠️ No se encontraron vehículos con los parámetros actuales. Recalibrando sensores..."
    )
else:
    tab1, tab2 = st.tabs(["📊 ANÁLISIS DE DISTRIBUCIÓN", "📈 RELACIÓN PRECIO-DESGASTE"])

    with tab1:
        st.header("Distribución de Kilometraje")
        col_text, col_img = st.columns([3, 1])
        with col_text:
            st.markdown(
                "Análisis de frecuencia para detectar los rangos de uso más comunes."
            )
            if st.button("🔄 Actualizar Escáner"):
                st.toast("Datos actualizados correctamente", icon="✅")
        with col_img:
            st.image(
                "https://cdn-icons-png.flaticon.com/512/2920/2920323.png", width=50
            )

        fig_hist = px.histogram(
            car_data_filtered,
            x="odometer",
            nbins=50,
            title="Frecuencia de Vehículos",
            color_discrete_sequence=["#9D00FF"],
            opacity=0.8,
        )
        fig_hist.update_layout(
            plot_bgcolor="rgba(0,0,0,0)",
            paper_bgcolor="rgba(0,0,0,0)",
            font_color="#E0E0E0",
            xaxis=dict(showgrid=False, title="Kilometraje"),
            yaxis=dict(
                showgrid=True, gridcolor="rgba(255,255,255,0.1)", title="Cantidad"
            ),
        )
        st.plotly_chart(fig_hist, use_container_width=True)

    with tab2:
        st.header("Correlación Precio vs. Kilometraje")
        col_text2, col_img2 = st.columns([3, 1])
        with col_text2:
            st.markdown("Visualización de impacto de desgaste en valor monetario.")
            scale_log = st.checkbox("Activar Escala Logarítmica", value=True)
        with col_img2:
            st.image(
                "https://cdn-icons-png.flaticon.com/512/1055/1055644.png", width=50
            )

        fig_scatter = px.scatter(
            car_data_filtered,
            x="odometer",
            y="price",
            color="odometer",
            color_continuous_scale=["#39FF14", "#9D00FF"],
            opacity=0.7,
            log_x=scale_log,
        )
        fig_scatter.update_layout(
            plot_bgcolor="rgba(0,0,0,0)",
            paper_bgcolor="rgba(0,0,0,0)",
            font_color="#E0E0E0",
            xaxis=dict(showgrid=False, title="Kilometraje"),
            yaxis=dict(
                showgrid=True, gridcolor="rgba(255,255,255,0.1)", title="Precio"
            ),
        )
        st.plotly_chart(fig_scatter, use_container_width=True)
