
import streamlit as st
import pandas as pd
import plotly.express as px
import sqlite3

from pathlib import Path
from contextlib import closing


# 1. Page configuration
st.set_page_config(
    page_title="BankOps Analytics",
    page_icon="Prototype",
    layout="wide"
)

BASE_DIR = Path(__file__).resolve().parent.parent
DATABASE_PATH = BASE_DIR / "database" / "bankops.db"


# 2. Load data from SQLite
def load_data():
    with closing(sqlite3.connect(DATABASE_PATH)) as connection:

        query = """
        SELECT *,
            CASE
                WHEN LOWER(CAST(sla_breached AS TEXT))
                    IN ('true', '1', '1.0') THEN 1
                WHEN LOWER(CAST(sla_breached AS TEXT))
                    IN ('false', '0', '0.0') THEN 0
                ELSE NULL
            END AS sla_flag
        FROM incidents
        """

        return pd.read_sql_query(query, connection)


if not DATABASE_PATH.exists():
    st.error("Database not found. Run database/load.py first.")
    st.stop()

df = load_data()


# 3. Dashboard title
st.title("🏦 BankOps Analytics")

st.caption(
    "Monitorización de incidencias bancarias | Datos sintéticos"
)


# 4. Interactive filters
st.sidebar.header("Filtros")

channels = sorted(df["channel"].dropna().unique())
products = sorted(df["product"].dropna().unique())
priorities = sorted(df["priority"].dropna().unique())

selected_channels = st.sidebar.multiselect(
    "Canal",
    channels,
    default=channels
)

selected_products = st.sidebar.multiselect(
    "Producto",
    products,
    default=products
)

selected_priorities = st.sidebar.multiselect(
    "Prioridad",
    priorities,
    default=priorities
)

filtered_df = df[
    df["channel"].isin(selected_channels)
    & df["product"].isin(selected_products)
    & df["priority"].isin(selected_priorities)
].copy()

if filtered_df.empty:
    st.info("No hay incidencias para los filtros seleccionados.")
    st.stop()


# 5. KPI calculations

total = len(filtered_df)

resolved_df = filtered_df[
    filtered_df["status"] == "Resolved"
]

resolved = len(resolved_df)
open_incidents = total - resolved

breaches = int(
    (resolved_df["sla_flag"] == 1).sum()
)

evaluated = int(
    resolved_df["sla_flag"].notna().sum()
)

avg_resolution = resolved_df["resolution_hours"].mean()

breach_rate = (
    breaches / evaluated * 100
    if evaluated > 0 else None
)


# 6. KPI cards
st.subheader("Indicadores operativos")

col1, col2, col3, col4, col5 = st.columns(5)

col1.metric("Total incidencias", total)

col2.metric("Resueltas", resolved)

col3.metric("Abiertas", open_incidents)

col4.metric(
    "Tiempo medio de resolución",
    f"{avg_resolution:.2f} h"
    if pd.notna(avg_resolution) else "N/D"
)

col5.metric(
    "Incumplimiento SLA",
    f"{breach_rate:.1f}%"
    if breach_rate is not None else "N/D"
)

st.caption(
    f"Incumplimientos: {breaches} de "
    f"{evaluated} incidencias resueltas evaluables."
)

st.divider()


# 7. Charts
st.subheader("Distribución de incidencias")

left, right = st.columns(2)

channel_counts = (
    filtered_df.groupby("channel")
    .size()
    .reset_index(name="incidents")
)

fig_channel = px.bar(
    channel_counts,
    x="channel",
    y="incidents",
    color="channel",
    title="Incidencias por canal",
    labels={
        "channel": "Canal",
        "incidents": "Incidencias"
    }
)

fig_channel.update_layout(showlegend=False)

left.plotly_chart(fig_channel)


product_counts = (
    filtered_df.groupby("product")
    .size()
    .reset_index(name="incidents")
)

fig_product = px.bar(
    product_counts,
    x="product",
    y="incidents",
    color="product",
    title="Incidencias por producto",
    labels={
        "product": "Producto",
        "incidents": "Incidencias"
    }
)

fig_product.update_layout(showlegend=False)

right.plotly_chart(fig_product)


# 8. Status and priority analysis
left2, right2 = st.columns(2)

status_counts = (
    filtered_df.groupby("status")
    .size()
    .reset_index(name="incidents")
)

fig_status = px.pie(
    status_counts,
    names="status",
    values="incidents",
    hole=0.5,
    title="Estado de las incidencias",
    color="status",
    color_discrete_map={
        "Resolved": "#16A34A",
        "Pending": "#F59E0B",
        "In Progress": "#3B82F6"
    }
)

left2.plotly_chart(fig_status)


priority_counts = (
    filtered_df.groupby("priority")
    .size()
    .reset_index(name="incidents")
)

fig_priority = px.bar(
    priority_counts,
    x="priority",
    y="incidents",
    color="priority",
    title="Incidencias por prioridad",
    color_discrete_map={
        "High": "#DC2626",
        "Medium": "#F59E0B",
        "Low": "#16A34A"
    }
)

fig_priority.update_layout(showlegend=False)

right2.plotly_chart(fig_priority)

st.divider()


# 9. Detailed incident table
st.subheader("Detalle de incidencias")

display_columns = [
    "incident_id",
    "created_at",
    "channel",
    "product",
    "priority",
    "status",
    "sla_hours",
    "resolution_hours",
    "sla_breached"
]

st.dataframe(
    filtered_df[display_columns],
    hide_index=True
)
