"""
LogistiCR - Monitor del Paso Cristo Redentor
MVP para logística en Mendoza · Las Cuevas, Argentina
"""

import streamlit as st
import requests
from datetime import datetime, timedelta
import random

# ─── CONFIG ────────────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="LogistiCR · Paso Cristo Redentor",
    page_icon="🏔️",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# ─── ESTILOS DARK MODE ─────────────────────────────────────────────────────────
st.markdown("""
<style>
  /* Base dark */
  :root {
    --bg-0:      #0D1117;
    --bg-1:      #161B22;
    --bg-2:      #21262D;
    --border:    #30363D;
    --text-1:    #E6EDF3;
    --text-2:    #8B949E;
    --accent:    #58A6FF;
    --green:     #3FB950;
    --yellow:    #D29922;
    --red:       #F85149;
    --snow:      #79C0FF;
  }

  html, body, [data-testid="stAppViewContainer"],
  [data-testid="stApp"], section.main {
    background-color: var(--bg-0) !important;
    color: var(--text-1) !important;
  }

  [data-testid="stHeader"] { background-color: var(--bg-0) !important; }
  [data-testid="stSidebar"] { background-color: var(--bg-1) !important; }

  /* Tipografía */
  h1, h2, h3, h4 { color: var(--text-1) !important; font-weight: 700 !important; }
  p, span, label, div { color: var(--text-2) !important; }

  /* Hero header */
  .hero {
    background: linear-gradient(135deg, #161B22 0%, #0D1117 60%, #0a1628 100%);
    border: 1px solid var(--border);
    border-radius: 12px;
    padding: 2rem 2.5rem;
    margin-bottom: 1.5rem;
    position: relative;
    overflow: hidden;
  }
  .hero::before {
    content: "🏔️";
    position: absolute;
    right: 2rem;
    top: 50%;
    transform: translateY(-50%);
    font-size: 5rem;
    opacity: 0.08;
  }
  .hero h1 {
    font-size: 2rem !important;
    letter-spacing: -0.5px;
    margin: 0 0 0.25rem 0 !important;
  }
  .hero p {
    font-size: 0.95rem;
    color: var(--text-2) !important;
    margin: 0;
  }
  .hero .badge {
    display: inline-block;
    background: #1f6feb33;
    border: 1px solid #1f6feb88;
    color: var(--accent) !important;
    font-size: 0.7rem;
    font-weight: 600;
    letter-spacing: 1px;
    text-transform: uppercase;
    padding: 3px 10px;
    border-radius: 20px;
    margin-bottom: 0.75rem;
  }

  /* Tarjetas KPI */
  .kpi-card {
    background: var(--bg-1);
    border: 1px solid var(--border);
    border-radius: 10px;
    padding: 1.25rem 1.5rem;
    height: 100%;
    transition: border-color 0.2s;
  }
  .kpi-card:hover { border-color: var(--accent); }
  .kpi-card.danger { border-left: 3px solid var(--red); }
  .kpi-card.warning { border-left: 3px solid var(--yellow); }
  .kpi-card.safe { border-left: 3px solid var(--green); }

  .kpi-label {
    font-size: 0.72rem;
    font-weight: 600;
    letter-spacing: 1.2px;
    text-transform: uppercase;
    color: var(--text-2) !important;
    margin-bottom: 0.4rem;
  }
  .kpi-value {
    font-size: 2.4rem;
    font-weight: 700;
    line-height: 1;
    color: var(--text-1) !important;
    margin-bottom: 0.3rem;
  }
  .kpi-delta {
    font-size: 0.8rem;
    font-weight: 500;
  }
  .kpi-delta.safe  { color: var(--green) !important; }
  .kpi-delta.warn  { color: var(--yellow) !important; }
  .kpi-delta.bad   { color: var(--red) !important; }

  /* Status banner */
  .status-banner {
    border-radius: 10px;
    padding: 1rem 1.5rem;
    margin-bottom: 1.5rem;
    font-weight: 600;
    font-size: 0.95rem;
    display: flex;
    align-items: center;
    gap: 0.75rem;
  }
  .status-banner.open {
    background: #1a3a1e;
    border: 1px solid var(--green);
    color: var(--green) !important;
  }
  .status-banner.caution {
    background: #2d2208;
    border: 1px solid var(--yellow);
    color: var(--yellow) !important;
  }
  .status-banner.closed {
    background: #2d0f0f;
    border: 1px solid var(--red);
    color: var(--red) !important;
  }

  /* Forecast table */
  .forecast-row {
    display: flex;
    justify-content: space-between;
    align-items: center;
    padding: 0.65rem 0;
    border-bottom: 1px solid var(--border);
    font-size: 0.85rem;
  }
  .forecast-row:last-child { border-bottom: none; }
  .forecast-time { color: var(--text-2) !important; min-width: 90px; }
  .forecast-temp { color: var(--text-1) !important; font-weight: 600; }
  .forecast-snow { color: var(--snow) !important; }
  .forecast-wind { color: var(--text-2) !important; }
  .forecast-pill {
    font-size: 0.7rem;
    font-weight: 600;
    padding: 2px 8px;
    border-radius: 20px;
  }
  .pill-safe    { background: #1a3a1e; color: var(--green) !important; }
  .pill-warn    { background: #2d2208; color: var(--yellow) !important; }
  .pill-danger  { background: #2d0f0f; color: var(--red) !important; }

  /* Reportes comunitarios */
  .report-card {
    background: var(--bg-2);
    border: 1px solid var(--border);
    border-radius: 8px;
    padding: 1rem 1.25rem;
    margin-bottom: 0.75rem;
  }
  .report-meta {
    font-size: 0.72rem;
    color: var(--text-2) !important;
    margin-bottom: 0.3rem;
    display: flex;
    justify-content: space-between;
  }
  .report-text {
    font-size: 0.9rem;
    color: var(--text-1) !important;
    font-weight: 500;
  }
  .report-urgency {
    font-size: 0.65rem;
    font-weight: 700;
    padding: 2px 7px;
    border-radius: 20px;
    letter-spacing: 0.5px;
  }
  .urg-high { background: #2d0f0f; color: var(--red) !important; }
  .urg-med  { background: #2d2208; color: var(--yellow) !important; }
  .urg-low  { background: #1a2a1a; color: var(--green) !important; }

  /* Section headers */
  .section-header {
    font-size: 0.7rem;
    font-weight: 600;
    letter-spacing: 1.5px;
    text-transform: uppercase;
    color: var(--text-2) !important;
    margin-bottom: 1rem;
    padding-bottom: 0.5rem;
    border-bottom: 1px solid var(--border);
  }

  /* Streamlit metric override */
  [data-testid="stMetric"] {
    background: var(--bg-1) !important;
    border: 1px solid var(--border) !important;
    border-radius: 10px !important;
    padding: 1rem !important;
  }
  [data-testid="stMetricLabel"] { color: var(--text-2) !important; }
  [data-testid="stMetricValue"] { color: var(--text-1) !important; }

  /* Input / button */
  textarea, input[type="text"] {
    background: var(--bg-2) !important;
    border: 1px solid var(--border) !important;
    color: var(--text-1) !important;
    border-radius: 8px !important;
  }
  .stButton > button {
    background: var(--accent) !important;
    color: #0D1117 !important;
    border: none !important;
    font-weight: 600 !important;
    border-radius: 8px !important;
  }
  .stButton > button:hover { opacity: 0.85; }

  /* Hide Streamlit chrome */
  #MainMenu, footer, [data-testid="stToolbar"] { display: none !important; }
  .block-container { padding: 1.5rem 2rem 3rem !important; }
</style>
""", unsafe_allow_html=True)


# ─── DATOS: OPEN-METEO ─────────────────────────────────────────────────────────
@st.cache_data(ttl=1800)
def get_forecast():
    """
    Trae pronóstico horario desde Open-Meteo para Las Cuevas, Mendoza.
    Variables: temperatura 2m, probabilidad de nieve, ráfagas de viento.
    """
    url = "https://api.open-meteo.com/v1/forecast"
    params = {
        "latitude": -32.83,
        "longitude": -70.06,
        "hourly": "temperature_2m,snowfall,windgusts_10m,snow_depth,precipitation_probability",
        "forecast_days": 2,
        "timezone": "America/Argentina/Mendoza",
        "windspeed_unit": "kmh",
    }
    try:
        resp = requests.get(url, params=params, timeout=10)
        resp.raise_for_status()
        return resp.json(), None
    except requests.exceptions.ConnectionError:
        return None, "Sin conexión a Internet."
    except requests.exceptions.Timeout:
        return None, "La API tardó demasiado. Reintentá en unos segundos."
    except Exception as e:
        return None, f"Error inesperado: {e}"


def parse_forecast(data):
    """Convierte la respuesta de la API en una lista de dicts por hora."""
    hourly = data["hourly"]
    times  = hourly["time"]
    temps  = hourly["temperature_2m"]
    snow   = hourly["snowfall"]
    gusts  = hourly["windgusts_10m"]
    depth  = hourly["snow_depth"]
    precip = hourly["precipitation_probability"]

    rows = []
    for i, t in enumerate(times):
        rows.append({
            "time":    t,
            "temp":    temps[i],
            "snow":    snow[i],
            "gusts":   gusts[i],
            "depth":   (depth[i] or 0) * 100,   # metros → cm
            "precip":  precip[i],
        })
    return rows


def classify_row(row):
    """Retorna 'safe', 'warning' o 'danger' según umbrales operativos."""
    if row["snow"] > 5 or row["gusts"] > 80 or row["depth"] > 30:
        return "danger"
    if row["snow"] > 1 or row["gusts"] > 50 or row["depth"] > 10:
        return "warning"
    return "safe"


# ─── REPORTES SIMULADOS ────────────────────────────────────────────────────────
REPORTS_INICIALES = [
    {
        "autor": "Camionero · TIR-482",
        "tiempo": "hace 12 min",
        "texto": "Uspallata colapsado, demora de 4 hs. Hay cola desde la YPF.",
        "urgencia": "alta",
    },
    {
        "autor": "Transportes del Sol",
        "tiempo": "hace 35 min",
        "texto": "Ruta 7 libre hasta El Challao. A partir del Km 1.085 hay controles de GN por nevadas anteriores.",
        "urgencia": "media",
    },
    {
        "autor": "Anónimo",
        "tiempo": "hace 1 h",
        "texto": "Paso habilitado solo para tráfico liviano. Camiones detenidos en Las Cuevas.",
        "urgencia": "alta",
    },
    {
        "autor": "Logística Andina SRL",
        "tiempo": "hace 2 h",
        "texto": "Nieve compactada en el Caracol. Recomiendo cadenas y baja velocidad.",
        "urgencia": "media",
    },
    {
        "autor": "Camionerito · RN-7",
        "tiempo": "hace 3 h",
        "texto": "Todo despejado hasta Los Andes (CL). Temperatura -4°C al cruce.",
        "urgencia": "baja",
    },
]

if "reports" not in st.session_state:
    st.session_state.reports = list(REPORTS_INICIALES)


# ─── RENDER ────────────────────────────────────────────────────────────────────

# ── Hero ──────────────────────────────────────────────────────────────────────
st.markdown(f"""
<div class="hero">
  <div class="badge">Monitor en tiempo real</div>
  <h1>🏔️ Paso Cristo Redentor</h1>
  <p>Las Cuevas, Mendoza · Lat -32.83 · Lon -70.06 · Actualizado {datetime.now().strftime('%d/%m/%Y %H:%M')}</p>
</div>
""", unsafe_allow_html=True)


# ── Fetch datos ───────────────────────────────────────────────────────────────
data, err = get_forecast()

if err:
    st.error(f"⚠️ No se pudo obtener el pronóstico: {err}")
    st.info("Revisá tu conexión o recargá la página en unos segundos.")
    st.stop()

rows = parse_forecast(data)

# Próximas 48 h desde ahora
now = datetime.now()
rows_48 = [r for r in rows if datetime.fromisoformat(r["time"]) >= now][:48]

# Condición general = peor de las próximas 6 h
next_6 = rows_48[:6]
conditions_6 = [classify_row(r) for r in next_6]
if "danger"  in conditions_6: overall = "danger"
elif "warning" in conditions_6: overall = "warning"
else: overall = "safe"

# Valores actuales (primera hora disponible)
cur = next_6[0] if next_6 else {}

# ── Banner de estado ──────────────────────────────────────────────────────────
banner_cfg = {
    "danger":  ("closed",  "🔴 PASO CERRADO O EN RIESGO ALTO — Evitá el cruce en las próximas horas"),
    "warning": ("caution", "🟡 PRECAUCIÓN — Condiciones adversas. Viajá con cadenas y monitoréa el estado"),
    "safe":    ("open",    "🟢 PASO ABIERTO — Condiciones normales para tráfico pesado y liviano"),
}
banner_cls, banner_msg = banner_cfg[overall]
st.markdown(f'<div class="status-banner {banner_cls}">{banner_msg}</div>', unsafe_allow_html=True)


# ── KPI Cards ─────────────────────────────────────────────────────────────────
st.markdown('<div class="section-header">Condiciones actuales</div>', unsafe_allow_html=True)

col1, col2, col3, col4 = st.columns(4)

def kpi_status(value, warn_th, danger_th, invert=False):
    """Retorna clase CSS y emoji según umbrales."""
    if invert:
        if value <= danger_th: return "bad",  "⬇️ Peligroso"
        if value <= warn_th:   return "warn", "⚠️ Atención"
        return "safe", "✅ Normal"
    else:
        if value >= danger_th: return "bad",  "🚨 Peligroso"
        if value >= warn_th:   return "warn", "⚠️ Atención"
        return "safe", "✅ Normal"

temp_val  = cur.get("temp",  -5)
snow_val  = cur.get("snow",   0)
gust_val  = cur.get("gusts",  0)
depth_val = cur.get("depth",  0)

_, temp_lbl  = kpi_status(temp_val, -10, -15, invert=True)
snow_cls, snow_lbl = kpi_status(snow_val,  1,  5)
gust_cls, gust_lbl = kpi_status(gust_val, 50, 80)
dep_cls,  dep_lbl  = kpi_status(depth_val, 10, 30)

with col1:
    st.markdown(f"""
    <div class="kpi-card safe">
      <div class="kpi-label">🌡️ Temperatura</div>
      <div class="kpi-value">{temp_val:.1f}°C</div>
      <div class="kpi-delta safe">{temp_lbl}</div>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown(f"""
    <div class="kpi-card {snow_cls}">
      <div class="kpi-label">❄️ Nevadas (cm/h)</div>
      <div class="kpi-value">{snow_val:.1f}</div>
      <div class="kpi-delta {snow_cls.replace('danger','bad')}">{snow_lbl}</div>
    </div>
    """, unsafe_allow_html=True)

with col3:
    st.markdown(f"""
    <div class="kpi-card {gust_cls}">
      <div class="kpi-label">💨 Ráfagas de Viento</div>
      <div class="kpi-value">{gust_val:.0f} <span style='font-size:1rem;'>km/h</span></div>
      <div class="kpi-delta {gust_cls.replace('danger','bad')}">{gust_lbl}</div>
    </div>
    """, unsafe_allow_html=True)

with col4:
    st.markdown(f"""
    <div class="kpi-card {dep_cls}">
      <div class="kpi-label">🏔️ Acumulado de Nieve</div>
      <div class="kpi-value">{depth_val:.0f} <span style='font-size:1rem;'>cm</span></div>
      <div class="kpi-delta {dep_cls.replace('danger','bad')}">{dep_lbl}</div>
    </div>
    """, unsafe_allow_html=True)

st.markdown("<br>", unsafe_allow_html=True)


# ── Pronóstico 48 h ───────────────────────────────────────────────────────────
left_col, right_col = st.columns([3, 2])

with left_col:
    st.markdown('<div class="section-header">Pronóstico · próximas 48 horas</div>', unsafe_allow_html=True)

    pill_map = {
        "safe":    ("pill-safe",   "✅ OK"),
        "warning": ("pill-warn",   "⚠️ Precaución"),
        "danger":  ("pill-danger", "🚨 Riesgo"),
    }

    # Mostrar cada 3 horas (16 filas)
    rows_display = rows_48[::3][:16]

    rows_html = ""
    for r in rows_display:
        dt  = datetime.fromisoformat(r["time"])
        cls = classify_row(r)
        pill_cls, pill_txt = pill_map[cls]
        label = dt.strftime("%-d %b · %H:%M")

        rows_html += f"""
        <div class="forecast-row">
          <span class="forecast-time">{label}</span>
          <span class="forecast-temp">{r['temp']:.1f}°C</span>
          <span class="forecast-snow">❄️ {r['snow']:.1f} cm/h</span>
          <span class="forecast-wind">💨 {r['gusts']:.0f} km/h</span>
          <span class="forecast-pill {pill_cls}">{pill_txt}</span>
        </div>
        """

    st.markdown(f"""
    <div class="kpi-card safe" style="padding: 1rem 1.5rem;">
      {rows_html}
    </div>
    """, unsafe_allow_html=True)


# ── Reportes Comunitarios ─────────────────────────────────────────────────────
with right_col:
    st.markdown('<div class="section-header">Reportes Comunitarios</div>', unsafe_allow_html=True)

    urg_map = {
        "alta":  ("urg-high", "URGENTE"),
        "media": ("urg-med",  "ATENCIÓN"),
        "baja":  ("urg-low",  "INFO"),
    }

    for r in st.session_state.reports[:5]:
        u_cls, u_txt = urg_map.get(r["urgencia"], ("urg-low", "INFO"))
        st.markdown(f"""
        <div class="report-card">
          <div class="report-meta">
            <span>👤 {r['autor']} · {r['tiempo']}</span>
            <span class="report-urgency {u_cls}">{u_txt}</span>
          </div>
          <div class="report-text">{r['texto']}</div>
        </div>
        """, unsafe_allow_html=True)

    # Formulario nuevo reporte
    st.markdown("<br>", unsafe_allow_html=True)
    st.markdown('<div class="section-header">Enviá un reporte</div>', unsafe_allow_html=True)

    new_text = st.text_area(
        "Contá qué está pasando en la ruta",
        placeholder="Ej: Km 1.092 bloqueado por accidente, esperen desvío...",
        label_visibility="collapsed",
        height=80,
    )
    urg_sel = st.selectbox(
        "Urgencia",
        ["baja", "media", "alta"],
        format_func=lambda x: {"baja": "ℹ️ Informativo", "media": "⚠️ Atención", "alta": "🚨 Urgente"}[x],
        label_visibility="collapsed",
    )

    if st.button("Publicar reporte →", use_container_width=True):
        if new_text.strip():
            st.session_state.reports.insert(0, {
                "autor":    "Vos · Anónimo",
                "tiempo":   "ahora mismo",
                "texto":    new_text.strip(),
                "urgencia": urg_sel,
            })
            st.success("✅ Reporte publicado. Gracias por ayudar a la comunidad.")
            st.rerun()
        else:
            st.warning("Escribí algo antes de publicar.")


# ── Footer ─────────────────────────────────────────────────────────────────────
st.markdown("<br>", unsafe_allow_html=True)
st.markdown("""
<div style="text-align:center; padding: 1.5rem 0; border-top: 1px solid #30363D; margin-top: 1rem;">
  <p style="font-size:0.75rem; color: #484f58 !important;">
    LogistiCR MVP · Datos meteorológicos provistos por
    <a href="https://open-meteo.com" target="_blank" style="color:#58A6FF; text-decoration:none;">Open-Meteo</a>
    · Pronóstico para Las Cuevas, Mendoza (Lat -32.83, Lon -70.06)
    · Los reportes comunitarios son responsabilidad de sus autores.
  </p>
</div>
""", unsafe_allow_html=True)
