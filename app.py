import streamlit as st
import pandas as pd
import mysql.connector
import plotly.express as px
import plotly.graph_objects as go


st.set_page_config(
    page_title="Neural-Link Global Mind-Mesh",
    page_icon="🧠",
    layout="wide",
    initial_sidebar_state="expanded"
)

st.markdown("""
    <style>
    .reportview-container { background: #0a0e17; }
    .main { background-color: #0a0e17; color: #00ffcc; }
    h1 { color: #00ffcc !important; font-family: 'Courier New', Courier, monospace; font-weight: bold; }
h2, h3 { color: #00bfff !important; font-weight: bold; }

    div[data-testid="stMetricValue"] { color: #ff007f !important; text-shadow: 0 0 10px #ff007f; font-size: 32px !important; }
    .stDataFrame { border: 1px solid #00bfff; box-shadow: 0 0 10px #00bfff; }
    </style>
""", unsafe_allow_html=True)


def get_db_connection():
    return mysql.connector.connect(
        host="localhost",
        user="root",          
        password="MEIN APNA PASSWORD KYU BTAUN ",  
        database="mind_mesh_db"
    )


@st.cache_data(ttl=10) 
def load_dashboard_data():
    conn = get_db_connection()
    

    matrix_query = """
    SELECT 
        (SELECT COUNT(*) FROM cyber_users) as total_nodes,
        (SELECT COUNT(*) FROM implant_health WHERE hardware_status LIKE 'Critical%') as critical_anomalies,
        AVG(cognitive_load) as avg_mesh_load,
        AVG(focus_score) as avg_mesh_focus
    FROM neural_logs;
    """
    metrics = pd.read_sql(matrix_query, conn).iloc[0]
    

    ts_query = """
    SELECT timestamp, alpha_wave, beta_wave, gamma_wave, cognitive_load, focus_score 
    FROM neural_logs 
    ORDER BY timestamp DESC 
    LIMIT 5000;
    """
    ts_df = pd.read_sql(ts_query, conn)
    

    overload_query = """
    SELECT u.user_id, u.codename, u.country, l.cognitive_load, l.focus_score, h.hardware_status,
           RANK() OVER (ORDER BY l.cognitive_load DESC) as risk_rank
    FROM neural_logs l
    JOIN cyber_users u ON l.user_id = u.user_id
    JOIN implant_health h ON l.user_id = h.user_id
    WHERE l.cognitive_load > 85
    LIMIT 10;
    """
    overload_df = pd.read_sql(overload_query, conn)
    
    conn.close()
    return metrics, ts_df, overload_df


metrics, ts_df, overload_df = load_dashboard_data()


st.title("🧠 NEURAL-LINK GLOBAL MIND-MESH")
st.subheader("🌐 Live Cognitive Load & Cybernetic Health Node Analytics OS")
st.markdown("---")


col1, col2, col3, col4 = st.columns(4)
with col1:
    st.metric(label="🖥️ TOTAL ACTIVE CYBERNETIC NODES", value=f"{int(metrics['total_nodes']):,}")
with col2:
    st.metric(label="🚨 LIVE CRITICAL ANOMALIES", value=f"{int(metrics['critical_anomalies'])} NODES")
with col3:
    st.metric(label="⚡ MESH AVG COGNITIVE LOAD", value=f"{metrics['avg_mesh_load']:.2f} %")
with col4:
    st.metric(label="🎯 SYNAPSE FOCUS INDEX", value=f"{metrics['avg_mesh_focus']:.2f} / 100")

st.markdown("---")


col_left, col_right = st.columns([3, 2])

with col_left:
    st.write("### 📉 Real-Time Brainwave Frequency (Alpha, Beta, Gamma Waves)")
   
    ts_df = ts_df.sort_values('timestamp')
    
    fig_waves = px.line(
        ts_df.head(200), 
        x='timestamp', 
        y=['alpha_wave', 'beta_wave', 'gamma_wave'],
        labels={'value': 'Frequency (Hz)', 'variable': 'Wave Type'},
        color_discrete_sequence=["#00ffcc", "#ff007f", "#00bfff"]
    )
    fig_waves.update_layout(
        template="plotly_dark", 
        paper_bgcolor='rgba(0,0,0,0)', 
        plot_bgcolor='rgba(0,0,0,0)',
        xaxis_showgrid=False, yaxis_showgrid=False
    )
    st.plotly_chart(fig_waves, use_container_width=True)

with col_right:
    st.write("### 🧠 Cognitive Load vs Focus Density")
    fig_scatter = px.scatter(
        ts_df.head(500),
        x='cognitive_load',
        y='focus_score',
        color='cognitive_load',
        color_continuous_scale='Bluered',
        labels={'cognitive_load': 'Cognitive Load %', 'focus_score': 'Focus Index'}
    )
    fig_scatter.update_layout(
        template="plotly_dark", 
        paper_bgcolor='rgba(0,0,0,0)', 
        plot_bgcolor='rgba(0,0,0,0)',
        xaxis_showgrid=False, yaxis_showgrid=False
    )
    st.plotly_chart(fig_scatter, use_container_width=True)

st.markdown("---")


st.write("### 🔴 NEURAL OVERLOAD REPORT - TOP 10 HIGH-RISK NODES (SQL RANKED)")
st.write("The following nodes have triggered brainwave anomalies exceeding safe cybernetic thresholds (Cognitive Load > 85%):")


st.dataframe(
    overload_df.style.format({'cognitive_load': '{:.2f}%', 'focus_score': '{:.2f}'})
               .background_gradient(subset=['cognitive_load'], cmap='cool'), 
    use_container_width=True
)

st.success("🤖 Core Matrix Synchronization Active. All 2,50,000+ data nodes are actively parsed by SQL Backend Engine.")
