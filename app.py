import streamlit as st
import pandas as pd
import numpy as np
import folium
from streamlit_folium import st_folium
import plotly.express as px
from pathlib import Path
import datetime

# --- Configuration ---
st.set_page_config(page_title="Liverpool Air Quality Dashboard", layout="wide")
st.title("🌍 Liverpool Environmental Sensor Dashboard")

METRIC_COLS = ['Temperature', 'Humidity', 'PM1.0', 'PM2.5', 'PM10']
METRIC_LABELS = {
    'Temperature': 'Temperature (°C)',
    'Humidity': 'Humidity (%)',
    'PM1.0': 'PM1.0 (µg/m³)',
    'PM2.5': 'PM2.5 (µg/m³)',
    'PM10': 'PM10 (µg/m³)',
}

# --- Data Loading (Cached for performance) ---
@st.cache_data
def load_data():
    # 1. Load POI Data
    poi_data = {
        'Name': [
            'Strand Albert Dock', 'Strand Chavasse Park', 'LJMU Henry Cotton', 'Old Haymarket', 'Williamson Sq.', 
            'UoL Maths Building', 'Queens Square', 'Roxby Building', 'Regenerus', 'Liverpool Central station', 
            'St Michaels station', 'Brunswick station', 'Garston', 'Wavertree RELOVED', 'St Nicholas Catholic Primary School', 
            'Everton Valley', 'Winchfield Road', 'Anfield', 'Life Sciences Building', 'Kirkdale station', 'All Saints Primary', 
            'Liverpool Tate', 'Speke DEFRA', 'Aigburth station', 'Old Swan', 'Belvedere Academy', 'Dingle Rd', 
            'Bootle Shopping Centre', 'Bootle Bus Station', 'Liverpool Tate', 'Alexandra Dock', 'The Climbing Hangar Sandhills', 
            'Invisible Wind Factory', 'St Annes St (Kingsway tunnel)', 'Belmont Rd', 'St Francis Academy', 'Picton Rd', 
            'Croxteth Rd', 'Smithdown Ln', 'Queens Dock', 'Heyworth Street (Everton)', 'Regent Rd (Bankfield St)', 
            'Spellow Ln (Goodison Park)', 'West Derby Road', 'Childwall Valley Rd', 'County Rd', '10A Prescot Road (Dovecot)', 
            '10A Prescot Road (Newsham Park)', '10A Kensington (Grantham St)', '10A St Johns Ln', '10A James Street', 
            '10A Liverpool One Bus Station', '10A Prescot Road (Alder Hey)', '10A Prescot Road (Green Ln)', 
            '10A Prescot St (Royal Hospital)', '10A London Rd (Fraser St)', 'LCC001-Meadway', 'LCC002-Christ the King School', 
            'LCC003-Fieldway', 'LCC004-Church St (North)', 'LCC005-St Cuthberts School', 'LCC006-Church Street (South)', 
            '25/07/24 A', '25/07/24 B', '25/07/24 C', '25/07/24 D', '29/07/24 E', 'LCC012-Gilmour Primary'
        ],
        'Latitude': [
            53.402174, 53.402436, 53.41065, 53.40878, 53.4073, 53.4053, 53.40777, 53.40144, 53.45355, 53.40413, 
            53.37622, 53.38313, 53.3515, 53.39918, 53.40541, 53.43118, 53.39054, 53.43275, 53.40692, 53.4397, 
            53.45565, 53.40089, 53.34634, 53.36409, 53.4075, 53.38522, 53.37875, 53.451742, 53.452963, 53.40089, 
            53.443335, 53.431961, 53.418303, 53.417186, 53.424609, 53.417581, 53.403073, 53.388903, 53.398794, 
            53.393916, 53.421717, 53.435262, 53.438863, 53.423815, 53.402923, 53.443516, 53.419539, 53.414016, 
            53.412163, 53.408228, 53.405169, 53.401788, 53.416574, 53.415442, 53.410622, 53.409377, 53.400349, 
            53.40065, 53.401002, 53.41461, 53.413763, 53.412478, 53.427781, 53.429905, 53.429224, 53.388553, 
            53.376923, 53.360144
        ],
        'Longitude': [
            -2.989634, -2.989633, -2.9847, -2.98398, -2.98228, -2.96438, -2.98273, -2.96502, -2.99147, -2.97904, 
            -2.95428, -2.97618, -2.88686, -2.9223, -2.97141, -2.97279, -2.9208, -2.95459, -2.96291, -2.98279, 
            -2.99796, -2.99453, -2.84434, -2.92558, -2.9089, -2.95712, -2.96377, -2.993371, -2.993633, -2.99453, 
            -3.001618, -2.990768, -2.999864, -2.978210, -2.954248, -2.944300, -2.939459, -2.943460, -2.950976, 
            -2.982654, -2.966588, -3.000704, -2.968802, -2.946697, -2.872979, -2.967286, -2.882259, -2.935050, 
            -2.949289, -2.981438, -2.990387, -2.989033, -2.901362, -2.920189, -2.965493, -2.976576, -2.90233, 
            -2.900857, -2.901165, -2.923826, -2.923823, -2.924017, -2.953177, -2.903029, -2.902758, -2.837671, 
            -2.862866, -2.904816
        ],
        'sensor_id': [
            '70b3d549927b8c65', '70b3d54994bcb5c3', 'f008d1cb8d70', 'f008d1cb9af0', 'f008d1cbc690', 'f008d1cbc6b8', 
            'f008d1cbc8f8', 'f008d1cbce64', 'f008d1cbcec8', 'f008d1cbcecc', 'f008d1cbcfd4', 'f008d1cbd028', 
            'f008d1cbd07c', 'f008d1cbd13c', 'f008d1cbdea4', 'f008d1cbdef0', 'f008d1cbec8c', 'f008d1cbfef4', 
            'f008d1cc02a4', 'f008d1cc04ec', 'f008d1cc1110', 'f008d1cc11c4', 'f008d1ccc974', 'f008d1ccdf18', 
            'f008d1ccdf20', 'f008d1cbc6cc', 'f008d1ccc0c4', 'f008d1cc6928', 'f008d1ccc208', 'f008d1cc0c20', 
            'f008d1cccde4', 'f008d1cc6f1c', 'f008d1cbd4d8', 'f008d1cbc694', 'f008d1cbc5dc', 'f008d1ccc158', 
            'f008d1ccc1d8', 'f008d1cbdc04', 'f008d1ccc15c', 'f008d1ccc1f0', 'f008d1cbc62c', 'f008d1cbc66c', 
            'f008d1cccd9c', 'f008d1cccd88', 'f008d1cc40dc', 'f008d1cbc5a0', '3933383534373238', '3933383535393439', 
            '3933383535393536', '3933383534313831', '3933383534373130', '3933383536303533', '3933383534323732', 
            '3933383535313437', '3933383535323935', '3933383534343437', '3933383535333934', '3933383536353930', 
            '3933383534343534', '3933383535363931', '3933383535323436', '3933383534383237', '3933383535333033', 
            '3933383536313532', '3933383535353031', '3933383536353832', '3933383535313339', '3933383536333834'
        ]
    }
    df_pois = pd.DataFrame(poi_data)
    SENSORS_WITHOUT_CSV = {'70b3d549927b8c65', '70b3d54994bcb5c3'}
    df_pois['has_csv_data'] = ~df_pois['sensor_id'].isin(SENSORS_WITHOUT_CSV)

    # 2. Load Sensor CSVs
    SENSOR_DATA_DIR = Path('Sensor_data') if Path('Sensor_data').exists() else Path('sensor_data')
    frames = []
    if SENSOR_DATA_DIR.exists():
        for csv_path in SENSOR_DATA_DIR.rglob('*.csv'):
            chunk = pd.read_csv(csv_path)
            chunk['sensor_id'] = csv_path.stem
            frames.append(chunk)
    
    if frames:
        sensor_data = pd.concat(frames, ignore_index=True)
        sensor_data['Date & Time'] = pd.to_datetime(sensor_data['Date & Time'], errors='coerce')
        
        # 3. Clean and Compute Daily Averages
        for col in METRIC_COLS:
            sensor_data[col] = pd.to_numeric(sensor_data[col], errors='coerce')
            sensor_data.loc[(sensor_data[col] < -1e3) | (sensor_data[col].abs() > 1e4), col] = np.nan
        sensor_data.loc[sensor_data['Humidity'] > 100, 'Humidity'] = np.nan
        
        sensor_data['date'] = sensor_data['Date & Time'].dt.normalize()
        daily_avg = sensor_data.dropna(subset=['date']).groupby(['sensor_id', 'date'], as_index=False)[METRIC_COLS].mean()
        
        # Merge with names for easy plotting
        daily_avg = daily_avg.merge(df_pois[['sensor_id', 'Name']], on='sensor_id', how='left')
    else:
        daily_avg = pd.DataFrame(columns=['sensor_id', 'date', 'Name'] + METRIC_COLS)

    return df_pois, daily_avg

df_pois, daily_avg = load_data()

# --- Sidebar Controls ---
st.sidebar.header("Map Controls")
if not daily_avg.empty:
    min_date = daily_avg['date'].min().date()
    max_date = daily_avg['date'].max().date()
else:
    min_date, max_date = datetime.date(2024, 1, 1), datetime.date(2024, 12, 31)

selected_date = st.sidebar.date_input("Select Date for Map", value=min_date, min_value=min_date, max_value=max_date)

st.sidebar.header("Chart Controls")
selected_locations = st.sidebar.multiselect(
    "Select Locations to Compare", 
    options=df_pois[df_pois['has_csv_data']]['Name'].sort_values().unique(),
    default=df_pois[df_pois['has_csv_data']]['Name'].iloc[:2].tolist() if not df_pois.empty else []
)
selected_metric = st.sidebar.selectbox("Select Metric for Chart", options=METRIC_COLS, index=2)

# --- Layout ---
col1, col2 = st.columns([1, 1])

# --- Map Generation ---
with col1:
    st.subheader(f"Air Quality Map - {selected_date}")
    
    # Filter daily avg for selected date
    selected_date_ts = pd.to_datetime(selected_date)
    day_data = daily_avg[daily_avg['date'] == selected_date_ts] if not daily_avg.empty else pd.DataFrame()
    day_dict = day_data.set_index('sensor_id').to_dict('index')

    m = folium.Map(location=[53.4084, -2.9916], zoom_start=12, tiles='CartoDB positron')

    for _, row in df_pois.iterrows():
        sid = row['sensor_id']
        has_data = row['has_csv_data']
        readings = day_dict.get(sid, None)

        if readings:
            color = '#1a73e8' # Blue = Has Data Today
            popup_html = f"<b>{row['Name']}</b><br><hr style='margin:4px 0;'>"
            for m_col in METRIC_COLS:
                val = readings.get(m_col)
                if pd.notna(val):
                    popup_html += f"<b>{m_col}:</b> {val:.2f}<br>"
        elif has_data:
            color = '#e8710a' # Orange = No Data Today
            popup_html = f"<b>{row['Name']}</b><br>No readings on this day."
        else:
            color = '#888888' # Grey = No Sensor File
            popup_html = f"<b>{row['Name']}</b><br>No CSV file for this location."

        folium.CircleMarker(
            location=[row['Latitude'], row['Longitude']],
            radius=8,
            color=color,
            weight=2,
            fill=True,
            fillColor=color,
            fillOpacity=0.85,
            popup=folium.Popup(popup_html, max_width=250),
            tooltip=row['Name']
        ).add_to(m)

    # Render Map in Streamlit
    st_folium(m, width=600, height=500, returned_objects=[])

    st.markdown("""
    **Legend:**
    🔵 Has data | 🟠 No data that day | ⚪ No sensor file
    """)

# --- Time Series Charts ---
with col2:
    st.subheader("Time Series Trends")
    
    if not daily_avg.empty and selected_locations:
        chart_data = daily_avg[daily_avg['Name'].isin(selected_locations)]
        
        if not chart_data.empty:
            fig = px.line(
                chart_data, 
                x='date', 
                y=selected_metric, 
                color='Name',
                title=f"{METRIC_LABELS[selected_metric]} Over Time",
                labels={'date': 'Date', selected_metric: METRIC_LABELS[selected_metric]}
            )
            fig.update_layout(legend_title="Location", hovermode="x unified")
            st.plotly_chart(fig, use_container_width=True)
        else:
            st.info("No data available for the selected locations.")
    else:
        st.info("Select at least one location from the sidebar to view trends.")