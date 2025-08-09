import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from datetime import datetime


st.set_page_config(layout="wide", page_title="Tableau de Bord des Ventes", page_icon="📊")

st.markdown("""
    <style>
    .stSidebar {
        background-color: #f0f2f6;
    }
    .stApp {
        background-color: #ffffff;
    }
    .stHeader {
        background-color: #2c3e50;
        color: white;
        padding: 10px;
        border-radius: 5px;
    }
    .metric-container {
        text-align: center;
        padding: 10px;
        border: 1px solid #ddd;
        border-radius: 5px;
        background-color: #ecf0f1;
    }
    </style>
""", unsafe_allow_html=True)


@st.cache_data
def load_data():
    df = pd.read_csv("donnees_ventes_etudiants.csv")
    
    
    df['order_date'] = pd.to_datetime(df['order_date'], errors='coerce')
    
    
    numeric_cols = ['total', 'age', 'discount_amount']
    for col in numeric_cols:
        if col in df.columns:
            df[col] = pd.to_numeric(df[col], errors='coerce')
        else:
            st.warning(f"Colonne {col} non trouvée dans le dataset.")
    
    
    critical_cols = ['order_date'] + [col for col in numeric_cols if col in df.columns]
    df = df.dropna(subset=critical_cols)
    
    
    string_cols = ['Region', 'State', 'City', 'status', 'category', 'full_name', 'Gender', 'County']
    for col in string_cols:
        if col in df.columns:
            df[col] = df[col].astype(str)
        else:
            st.warning(f"Colonne {col} non trouvée. Passage à l'étape suivante.")
    
   
    state_mapping = {
        'AL': 'Alabama', 'AK': 'Alaska', 'AZ': 'Arizona', 'AR': 'Arkansas', 'CA': 'Californie',
        'CO': 'Colorado', 'CT': 'Connecticut', 'DE': 'Delaware', 'FL': 'Floride', 'GA': 'Géorgie',
        'HI': 'Hawaï', 'ID': 'Idaho', 'IL': 'Illinois', 'IN': 'Indiana', 'IA': 'Iowa',
        'KS': 'Kansas', 'KY': 'Kentucky', 'LA': 'Louisiane', 'ME': 'Maine', 'MD': 'Maryland',
        'MA': 'Massachusetts', 'MI': 'Michigan', 'MN': 'Minnesota', 'MS': 'Mississippi', 'MO': 'Missouri',
        'MT': 'Montana', 'NE': 'Nebraska', 'NV': 'Nevada', 'NH': 'New Hampshire', 'NJ': 'New Jersey',
        'NM': 'Nouveau-Mexique', 'NY': 'New York', 'NC': 'Caroline du Nord', 'ND': 'Dakota du Nord', 'OH': 'Ohio',
        'OK': 'Oklahoma', 'OR': 'Oregon', 'PA': 'Pennsylvanie', 'RI': 'Rhode Island', 'SC': 'Caroline du Sud',
        'SD': 'Dakota du Sud', 'TN': 'Tennessee', 'TX': 'Texas', 'UT': 'Utah', 'VT': 'Vermont',
        'VA': 'Virginie', 'WA': 'Washington', 'WV': 'Virginie-Occidentale', 'WI': 'Wisconsin', 'WY': 'Wyoming'
    }
    if 'State' in df.columns:
        df['State'] = df['State'].str.upper().str.strip()
        df['State Complet'] = df['State'].map(state_mapping).fillna('Inconnu')
        df['State Complet'] = df['State Complet'].astype(str)
    else:
        st.error("Colonne 'State' non trouvée dans le dataset.")
        df['State Complet'] = 'Inconnu'
    
    
    state_coords = {
        'Alabama': [32.806671, -86.791130], 'Alaska': [61.370716, -152.404419], 'Arizona': [33.729759, -111.431221],
        'Arkansas': [34.969704, -92.373123], 'Californie': [36.116203, -119.681564], 'Colorado': [39.059811, -105.311104],
        'Connecticut': [41.597782, -72.755371], 'Delaware': [39.318523, -75.507141], 'Floride': [27.766279, -81.686783],
        'Géorgie': [33.040619, -83.643074], 'Hawaï': [21.094318, -157.498337], 'Idaho': [44.240459, -114.478828],
        'Illinois': [40.349457, -88.986137], 'Indiana': [39.849426, -86.258278], 'Iowa': [42.011539, -93.210526],
        'Kansas': [38.526600, -96.726486], 'Kentucky': [37.668140, -84.670067], 'Louisiane': [31.169546, -91.867805],
        'Maine': [44.693947, -69.381927], 'Maryland': [39.063946, -76.802101], 'Massachusetts': [42.230171, -71.530106],
        'Michigan': [43.326618, -84.536095], 'Minnesota': [45.694454, -93.900192], 'Mississippi': [32.741646, -89.678696],
        'Missouri': [38.456085, -92.288368], 'Montana': [46.921925, -110.454353], 'Nebraska': [41.125370, -98.268082],
        'Nevada': [38.313515, -117.055374], 'New Hampshire': [43.452492, -71.563896], 'New Jersey': [40.298904, -74.521011],
        'Nouveau-Mexique': [34.840515, -106.248482], 'New York': [42.165726, -74.948051], 'Caroline du Nord': [35.630066, -79.806419],
        'Dakota du Nord': [47.528912, -99.784012], 'Ohio': [40.388783, -82.764915], 'Oklahoma': [35.565342, -96.928917],
        'Oregon': [44.572021, -122.070938], 'Pennsylvanie': [40.590752, -77.209755], 'Rhode Island': [41.680893, -71.511780],
        'Caroline du Sud': [33.856892, -80.945007], 'Dakota du Sud': [44.299782, -99.438828], 'Tennessee': [35.747845, -86.692345],
        'Texas': [31.054487, -97.563461], 'Utah': [40.150032, -111.862434], 'Vermont': [44.045876, -72.710686],
        'Virginie': [37.769337, -78.169968], 'Washington': [47.400902, -121.490494], 'Virginie-Occidentale': [38.491226, -80.954453],
        'Wisconsin': [44.268543, -89.616508], 'Wyoming': [42.755966, -107.302490], 'Inconnu': [0, 0]
    }
    df['Latitude'] = df['State Complet'].map(lambda x: state_coords.get(x, [0, 0])[0])
    df['Longitude'] = df['State Complet'].map(lambda x: state_coords.get(x, [0, 0])[1])
    
    return df

df = load_data()


st.markdown('<div class="stHeader">Sélectionner une Plage de Dates</div>', unsafe_allow_html=True)
col1, col2 = st.columns(2)
with col1:
    start_date = st.date_input("Date de Début", df['order_date'].min().date() if not df['order_date'].isna().all() else datetime(2025, 1, 1).date())
with col2:
    end_date = st.date_input("Date de Fin", df['order_date'].max().date() if not df['order_date'].isna().all() else datetime.today().date())


df_filtered = df[(df['order_date'].dt.date >= start_date) & (df['order_date'].dt.date <= end_date)]


st.sidebar.header("Filtres")
regions = sorted(df_filtered['Region'].unique()) if 'Region' in df_filtered.columns else []
selected_regions = st.sidebar.multiselect("Région", regions)


states = sorted(df_filtered[df_filtered['Region'].isin(selected_regions)]['State Complet'].unique(), key=lambda x: str(x)) if 'Region' in df_filtered.columns else []
selected_states = st.sidebar.multiselect("État", states)


counties = sorted(df_filtered[df_filtered['State Complet'].isin(selected_states)]['County'].unique()) if 'County' in df_filtered.columns else []
selected_counties = st.sidebar.multiselect("Comté", counties)


cities = sorted(df_filtered[df_filtered['County'].isin(selected_counties)]['City'].unique()) if 'County' in df_filtered.columns else []
selected_cities = st.sidebar.multiselect("Ville", cities)


df_filtered = df_filtered[
    (df_filtered['Region'].isin(selected_regions)) &
    (df_filtered['State Complet'].isin(selected_states)) &
    (df_filtered['County'].isin(selected_counties)) &
    (df_filtered['City'].isin(selected_cities))
]


st.markdown('<div class="stHeader">Filtre d\'État des Commandes & KPI</div>', unsafe_allow_html=True)
col_status, col_kpi1, col_kpi2, col_kpi3 = st.columns([2, 2, 2, 2])
with col_status:
    order_statuses = sorted(df_filtered['status'].unique()) if 'status' in df_filtered.columns else []
    selected_status = st.multiselect("État des Commandes", order_statuses, default=order_statuses)
    df_filtered = df_filtered[df_filtered['status'].isin(selected_status)]

with col_kpi1:
    st.markdown('<div class="metric-container">', unsafe_allow_html=True)
    total_sales = df_filtered['total'].sum()
    st.metric("Ventes Totales", f"{total_sales:,.2f} €")
    st.markdown('</div>', unsafe_allow_html=True)

with col_kpi2:
    st.markdown('<div class="metric-container">', unsafe_allow_html=True)
    unique_customers = df_filtered['cust_id'].nunique()
    st.metric("Clients Uniques", unique_customers)
    st.markdown('</div>', unsafe_allow_html=True)

with col_kpi3:
    st.markdown('<div class="metric-container">', unsafe_allow_html=True)
    total_orders = df_filtered['order_id'].nunique()
    st.metric("Total Commandes", total_orders)
    st.markdown('</div>', unsafe_allow_html=True)


st.markdown('<div class="stHeader">Visualisations des Ventes</div>', unsafe_allow_html=True)
col1, col2 = st.columns(2)
with col1:
    sales_by_category = df_filtered.groupby('category')['total'].sum().reset_index()
    fig_bar = px.bar(sales_by_category, x='category', y='total', title="Ventes Totales par Catégorie")
    st.plotly_chart(fig_bar, use_container_width=True)

with col2:
    sales_by_region = df_filtered.groupby('Region')['total'].sum().reset_index()
    fig_pie = px.pie(sales_by_region, names='Region', values='total', title="Pourcentage des Ventes par Région")
    st.plotly_chart(fig_pie, use_container_width=True)


st.markdown('<div class="stHeader">Top 10 Clients</div>', unsafe_allow_html=True)
top_customers = df_filtered.groupby('full_name')['total'].sum().nlargest(10).reset_index()
fig_top_customers = px.bar(top_customers, x='full_name', y='total', title="Top 10 Clients")
st.plotly_chart(fig_top_customers, use_container_width=True)


st.markdown('<div class="stHeader">Démographie des Clients</div>', unsafe_allow_html=True)
col1, col2 = st.columns(2)
with col1:
    fig_age = px.histogram(df_filtered, x='age', nbins=20, title="Distribution des Âges des Clients")
    st.plotly_chart(fig_age, use_container_width=True)

with col2:
    gender_counts = df_filtered['Gender'].value_counts().reset_index()
    gender_counts['Percentage'] = (gender_counts['count'] / gender_counts['count'].sum() * 100).round(2)
    fig_gender = px.bar(gender_counts, x='Gender', y='count', text='Percentage', title="Distribution des Genres des Clients")
    fig_gender.update_traces(texttemplate='%{text}%', textposition='auto')
    st.plotly_chart(fig_gender, use_container_width=True)


st.markdown('<div class="stHeader">Tendance des Ventes par Mois-Année</div>', unsafe_allow_html=True)
df_filtered['Mois-Année'] = df_filtered['order_date'].dt.to_period('M').astype(str)
sales_by_month = df_filtered.groupby('Mois-Année')['total'].sum().reset_index()
fig_line = px.line(sales_by_month, x='Mois-Année', y='total', title="Ventes Totales par Mois")
st.plotly_chart(fig_line, use_container_width=True)


st.markdown('<div class="stHeader">Carte des Ventes par État</div>', unsafe_allow_html=True)
sales_by_state = df_filtered.groupby('State Complet').agg({
    'total': 'sum',
    'Latitude': 'first',
    'Longitude': 'first'
}).reset_index()


px.set_mapbox_access_token("your_mapbox_access_token")
fig_map = px.scatter_mapbox(
    sales_by_state,
    lat='Latitude',
    lon='Longitude',
    size='total',
    color='total',
    hover_name='State Complet',
    hover_data=['total'],
    size_max=50,
    zoom=3,
    title="Ventes Totales par État"
)
fig_map.update_layout(mapbox_style="open-street-map")
st.plotly_chart(fig_map, use_container_width=True)