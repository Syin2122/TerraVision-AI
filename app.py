import streamlit as st
import folium
import ee

from streamlit_folium import st_folium
from datetime import date, timedelta


# ==================================================
# 1. PAGE CONFIGURATION
# ==================================================

st.set_page_config(
    page_title="TerraVision AI",
    page_icon="🌿",
    layout="wide"
)


# ==================================================
# 2. EARTH ENGINE CONNECTION
# ==================================================

ee_status = False
ee_error = None

try:
    ee.Initialize(project="amazing-zephyr-472218-j6")
    ee_status = True

except Exception as e:
    ee_error = str(e)


# ==================================================
# 3. WEBSITE DESIGN
# ==================================================

st.markdown("""
<style>

/* Main background */
.stApp {
    background-color: #F4F7F2;
}

/* Page spacing */
.block-container {
    padding-top: 1.5rem;
    padding-bottom: 2rem;
}

/* Main headings */
.stApp h1,
.stApp h2,
.stApp h3 {
    color: #174B32 !important;
}

/* Main paragraph text */
.stApp .main p {
    color: #354B3D !important;
}

/* Website title */
h1 {
    font-size: 2.3rem !important;
    font-weight: 750 !important;
}

/* Sidebar */
[data-testid="stSidebar"] {
    background-color: #123C2B;
}

/* Sidebar text */
[data-testid="stSidebar"] * {
    color: #FFFFFF !important;
}

/* Sidebar dropdown text */
[data-testid="stSidebar"] [data-baseweb="select"] * {
    color: #20352A !important;
}

/* Sidebar title */
.sidebar-brand {
    color: #FFFFFF !important;
    font-size: 22px;
    font-weight: 750;
    white-space: nowrap;
    letter-spacing: -0.6px;
    margin-bottom: 8px;
}

/* Sidebar subtitle */
.sidebar-subtitle {
    color: #D5E6D9 !important;
    font-size: 13px;
    margin-bottom: 18px;
}

/* Sidebar headings */
[data-testid="stSidebar"] h2,
[data-testid="stSidebar"] h3 {
    color: #FFFFFF !important;
}

/* Intro description */
.intro-text {
    color: #526B59 !important;
    font-size: 1.05rem;
    margin-top: -8px;
    margin-bottom: 12px;
}

/* Radio labels */
[data-testid="stRadio"] label,
[data-testid="stRadio"] label p {
    color: #20352A !important;
}

/* Radio spacing */
[data-testid="stRadio"] > div {
    gap: 18px;
}

/* Metric cards */
[data-testid="stMetric"] {
    background-color: #FFFFFF !important;
    padding: 17px !important;
    min-height: 115px;
    border-radius: 12px !important;
    border: 1px solid #DCE8DC !important;
    box-shadow: 0 3px 10px rgba(0,0,0,0.04);
}

/* Metric labels */
[data-testid="stMetricLabel"],
[data-testid="stMetricLabel"] p {
    color: #526B59 !important;
    font-size: 1rem !important;
    font-weight: 600 !important;
}

/* Metric values */
[data-testid="stMetricValue"] {
    color: #174B32 !important;
    font-size: 1.3rem !important;
    line-height: 1.3 !important;
}

/* Prevent metric values from being cut off */
[data-testid="stMetricValue"] div {
    color: #174B32 !important;
    font-size: 1.3rem !important;
    white-space: normal !important;
    overflow: visible !important;
    text-overflow: clip !important;
    word-break: normal !important;
}

/* NDVI information card */
.ndvi-card {
    background-color: #FFFFFF;
    border: 1px solid #DCE8DC;
    border-radius: 12px;
    padding: 22px;
    margin-top: 12px;
    margin-bottom: 15px;
    color: #20352A !important;
}

.ndvi-card p {
    color: #354B3D !important;
    font-size: 1rem;
    line-height: 1.7;
}

.ndvi-formula {
    text-align: center;
    font-size: 1.5rem;
    font-weight: 600;
    color: #174B32 !important;
    margin: 15px 0;
}

/* Footer */
.footer {
    text-align: center;
    color: #526B59 !important;
    padding: 15px;
    line-height: 1.8;
}

/* Remove caret from static text */
.stApp .main h1,
.stApp .main h2,
.stApp .main h3,
.stApp .main p {
    caret-color: transparent;
}

</style>
""", unsafe_allow_html=True)


# ==================================================
# 4. WEBSITE HEADER
# ==================================================

st.title("🌿 TerraVision AI")

st.subheader("Intelligent Forest Monitoring System")

st.markdown("""
<p class="intro-text">
AI-powered satellite monitoring for forest vegetation
and environmental change analysis.
</p>
""", unsafe_allow_html=True)


# ==================================================
# 5. SIDEBAR
# ==================================================

st.sidebar.markdown("""
<div class="sidebar-brand">🌳 TerraVision AI</div>
<div class="sidebar-subtitle">Forest Monitoring Dashboard</div>
""", unsafe_allow_html=True)

st.sidebar.divider()

st.sidebar.subheader("Monitoring Controls")

region = st.sidebar.selectbox(
    "Select Forest Region",
    [
        "Nilgiris",
        "Western Ghats",
        "Anamalai Hills",
        "Mudumalai"
    ]
)

analysis = st.sidebar.selectbox(
    "Select Analysis",
    [
        "Vegetation Monitoring",
        "Forest Change Detection",
        "Forest Health Assessment"
    ]
)

st.sidebar.divider()

st.sidebar.subheader("Satellite Data Period")

end_date = st.sidebar.date_input(
    "Latest Period End Date",
    date.today()
)

start_date = end_date - timedelta(days=90)

comparison_end = end_date - timedelta(days=365)
comparison_start = comparison_end - timedelta(days=90)

st.sidebar.divider()

st.sidebar.caption(
    "Data Source: Sentinel-2 Surface Reflectance"
)


# ==================================================
# 6. FOREST COORDINATES
# ==================================================

locations = {
    "Nilgiris": [11.41, 76.70],
    "Western Ghats": [10.50, 76.50],
    "Anamalai Hills": [10.37, 76.97],
    "Mudumalai": [11.57, 76.54]
}

latitude, longitude = locations[region]


# ==================================================
# 7. STUDY AREA
# ==================================================

study_area = None

if ee_status:

    try:
        point = ee.Geometry.Point(
            [longitude, latitude]
        )

        study_area = point.buffer(10000)

    except Exception as e:
        ee_status = False
        ee_error = str(e)


# ==================================================
# 8. CONNECTION STATUS
# ==================================================

if ee_status:
    st.sidebar.success("Earth Engine Connected")
else:
    st.sidebar.error("Earth Engine Disconnected")
    st.error(f"Earth Engine Error: {ee_error}")


# ==================================================
# 9. NDVI FUNCTION
# ==================================================

def get_ndvi(start, end):

    collection = (
        ee.ImageCollection(
            "COPERNICUS/S2_SR_HARMONIZED"
        )
        .filterBounds(study_area)
        .filterDate(
            start.isoformat(),
            (end + timedelta(days=1)).isoformat()
        )
        .filter(
            ee.Filter.lt(
                "CLOUDY_PIXEL_PERCENTAGE",
                20
            )
        )
    )

    count = collection.size().getInfo()

    if count == 0:
        return None, 0

    def mask_clouds(image):

        scl = image.select("SCL")

        mask = (
            scl.neq(3)
            .And(scl.neq(8))
            .And(scl.neq(9))
            .And(scl.neq(10))
            .And(scl.neq(11))
        )

        return image.updateMask(mask)

    collection = collection.map(mask_clouds)

    composite = collection.median()

    ndvi = composite.normalizedDifference(
        ["B8", "B4"]
    ).rename("NDVI")

    return ndvi, count


# ==================================================
# 10. FOREST MONITORING MAP
# ==================================================

st.markdown("<br>", unsafe_allow_html=True)

st.header("🛰️ Forest Monitoring Map")

map_type = st.radio(
    "Choose Map View",
    [
        "Street Map",
        "Satellite View",
        "NDVI View",
        "Change Detection View"
    ],
    horizontal=True
)


# ==================================================
# 11. BASE MAP
# ==================================================

forest_map = folium.Map(
    location=[latitude, longitude],
    zoom_start=10,
    tiles=None
)

if map_type == "Street Map":

    folium.TileLayer(
        "OpenStreetMap",
        name="Street Map",
        overlay=False
    ).add_to(forest_map)

else:

    folium.TileLayer(
        tiles=(
            "https://server.arcgisonline.com/ArcGIS/rest/services/"
            "World_Imagery/MapServer/tile/{z}/{y}/{x}"
        ),
        attr="Tiles © Esri",
        name="Satellite Imagery",
        overlay=False
    ).add_to(forest_map)


# ==================================================
# 12. VEGETATION MONITORING
# ==================================================

if ee_status and analysis == "Vegetation Monitoring":

    st.subheader("🌱 Vegetation Monitoring")

    with st.spinner("Processing satellite data..."):

        try:

            ndvi, count = get_ndvi(
                start_date,
                end_date
            )

            if ndvi is None:

                st.warning(
                    "No suitable satellite images found."
                )

            else:

                vis = {
                    "min": -0.2,
                    "max": 0.8,
                    "palette": [
                        "brown",
                        "yellow",
                        "lightgreen",
                        "green",
                        "darkgreen"
                    ]
                }

                if map_type == "NDVI View":

                    map_id = ndvi.getMapId(vis)

                    folium.TileLayer(
                        tiles=map_id["tile_fetcher"].url_format,
                        attr="Google Earth Engine",
                        name="NDVI Layer",
                        overlay=True,
                        opacity=0.75
                    ).add_to(forest_map)

                average = ndvi.reduceRegion(
                    reducer=ee.Reducer.mean(),
                    geometry=study_area,
                    scale=20,
                    maxPixels=1e8
                ).get("NDVI").getInfo()

                if average is not None:

                    col1, col2 = st.columns(2)

                    col1.metric(
                        "Average NDVI",
                        f"{average:.3f}"
                    )

                    col2.metric(
                        "Satellite Images",
                        count
                    )

                    if average >= 0.6:
                        st.success(
                            "High vegetation greenness detected."
                        )

                    elif average >= 0.3:
                        st.info(
                            "Moderate vegetation greenness detected."
                        )

                    else:
                        st.warning(
                            "Low vegetation greenness detected."
                        )

        except Exception as e:

            st.error(f"Vegetation Analysis Error: {e}")


# ==================================================
# 13. FOREST CHANGE DETECTION
# ==================================================

if ee_status and analysis == "Forest Change Detection":

    st.subheader("🌍 Forest Change Detection")

    with st.spinner("Comparing satellite observations..."):

        try:

            old_ndvi, old_count = get_ndvi(
                comparison_start,
                comparison_end
            )

            new_ndvi, new_count = get_ndvi(
                start_date,
                end_date
            )

            if old_ndvi is None or new_ndvi is None:

                st.warning(
                    "Insufficient satellite images for both periods."
                )

            else:

                change = (
                    new_ndvi.subtract(old_ndvi)
                    .rename("Change")
                )

                change_vis = {
                    "min": -0.4,
                    "max": 0.4,
                    "palette": [
                        "red",
                        "orange",
                        "white",
                        "lightgreen",
                        "darkgreen"
                    ]
                }

                if map_type == "Change Detection View":

                    change_map = change.getMapId(
                        change_vis
                    )

                    folium.TileLayer(
                        tiles=change_map["tile_fetcher"].url_format,
                        attr="Google Earth Engine",
                        name="Vegetation Change",
                        overlay=True,
                        opacity=0.65
                    ).add_to(forest_map)

                old_mean = old_ndvi.reduceRegion(
                    reducer=ee.Reducer.mean(),
                    geometry=study_area,
                    scale=20,
                    maxPixels=1e8
                ).get("NDVI").getInfo()

                new_mean = new_ndvi.reduceRegion(
                    reducer=ee.Reducer.mean(),
                    geometry=study_area,
                    scale=20,
                    maxPixels=1e8
                ).get("NDVI").getInfo()

                if old_mean is not None and new_mean is not None:

                    difference = new_mean - old_mean

                    col1, col2, col3 = st.columns(3)

                    col1.metric(
                        "Previous NDVI",
                        f"{old_mean:.3f}"
                    )

                    col2.metric(
                        "Current NDVI",
                        f"{new_mean:.3f}"
                    )

                    col3.metric(
                        "NDVI Difference",
                        f"{difference:+.3f}"
                    )

                    if difference > 0.05:

                        st.success(
                            "Vegetation greenness increased."
                        )

                    elif difference < -0.05:

                        st.warning(
                            "Vegetation greenness decreased."
                        )

                    else:

                        st.info(
                            "No major change in average vegetation greenness."
                        )

                st.caption(
                    "NDVI differences indicate vegetation changes "
                    "and do not independently confirm forest loss."
                )

        except Exception as e:

            st.error(f"Change Detection Error: {e}")


# ==================================================
# 14. FOREST HEALTH ASSESSMENT
# ==================================================

if ee_status and analysis == "Forest Health Assessment":

    st.subheader("🌳 Forest Health Assessment")

    with st.spinner("Assessing vegetation conditions..."):

        try:

            ndvi, count = get_ndvi(
                start_date,
                end_date
            )

            if ndvi is None:

                st.warning("Satellite data unavailable.")

            else:

                if map_type == "NDVI View":

                    vis = {
                        "min": -0.2,
                        "max": 0.8,
                        "palette": [
                            "brown",
                            "yellow",
                            "lightgreen",
                            "green",
                            "darkgreen"
                        ]
                    }

                    map_id = ndvi.getMapId(vis)

                    folium.TileLayer(
                        tiles=map_id["tile_fetcher"].url_format,
                        attr="Google Earth Engine",
                        name="NDVI Layer",
                        overlay=True,
                        opacity=0.75
                    ).add_to(forest_map)

                mean = ndvi.reduceRegion(
                    reducer=ee.Reducer.mean(),
                    geometry=study_area,
                    scale=20,
                    maxPixels=1e8
                ).get("NDVI").getInfo()

                if mean is not None:

                    col1, col2 = st.columns(2)

                    col1.metric(
                        "Average Vegetation Index",
                        f"{mean:.3f}"
                    )

                    col2.metric(
                        "Satellite Images Analysed",
                        count
                    )

                    if mean >= 0.6:

                        st.success(
                            "High vegetation greenness detected."
                        )

                    elif mean >= 0.3:

                        st.info(
                            "Moderate vegetation greenness detected."
                        )

                    else:

                        st.warning(
                            "Low vegetation greenness detected."
                        )

                    st.caption(
                        "NDVI is a vegetation indicator, not a complete "
                        "ecological health diagnosis."
                    )

        except Exception as e:

            st.error(f"Health Assessment Error: {e}")


# ==================================================
# 15. FOREST LOCATION MARKER
# ==================================================

folium.Marker(
    [latitude, longitude],
    tooltip=region,
    popup=f"Forest Region: {region}",
    icon=folium.Icon(
        color="green",
        icon="leaf",
        prefix="fa"
    )
).add_to(forest_map)


# ==================================================
# 16. MAP LAYER CONTROL
# ==================================================

folium.LayerControl(
    collapsed=True
).add_to(forest_map)


# ==================================================
# 17. DISPLAY MAP
# ==================================================

st_folium(
    forest_map,
    height=500,
    use_container_width=True
)


# ==================================================
# 18. MONITORING OVERVIEW
# ==================================================

st.divider()

st.header("📊 Monitoring Overview")

col1, col2, col3 = st.columns(3)

col1.metric(
    "Selected Region",
    region
)

col2.metric(
    "Analysis Type",
    analysis
)

col3.metric(
    "System Status",
    "Connected" if ee_status else "Disconnected"
)


# ==================================================
# 19. UNDERSTANDING NDVI
# ==================================================

st.divider()

st.header("🌱 Understanding NDVI")

st.markdown("""
<div class="ndvi-card">

<p><b>What is NDVI?</b></p>

<p>
NDVI (Normalized Difference Vegetation Index) is a satellite-based
indicator used to understand vegetation greenness.
</p>

<div class="ndvi-formula">
NDVI = (NIR − RED) / (NIR + RED)
</div>

<p>
<b>Sentinel-2 Bands:</b><br>
Band 8 (B8) represents Near Infrared (NIR).<br>
Band 4 (B4) represents Red (RED).
</p>

<p>
Higher positive NDVI values generally indicate greener vegetation,
while lower values may indicate sparse vegetation or non-vegetated areas.
</p>

</div>
""", unsafe_allow_html=True)

st.info(
    "Vegetation index changes do not automatically prove deforestation. "
    "Seasonal changes, weather and other factors can also affect NDVI."
)


# ==================================================
# 20. FOOTER
# ==================================================

st.divider()

st.markdown("""
<div class="footer">

🌿 <b>TerraVision AI</b><br>

Intelligent Forest Monitoring System<br>

AI for Nature | Powered by Google Earth Engine

</div>
""", unsafe_allow_html=True)