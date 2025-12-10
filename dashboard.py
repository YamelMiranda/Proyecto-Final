import pandas as pd
import plotly.graph_objects as go
from plotly.subplots import make_subplots

# =============================
# DATASET
# =============================

months = ["Enero","Febrero","Marzo","Abril","Mayo","Junio"]
sales = [66000, 51000, 105000, 56000, 87000, 94000]
costs = [37000, 62000, 21000, 21000, 22000, 25000]
profit = [s - c for s, c in zip(sales, costs)]
users = [1450, 780, 1680, 960, 1830, 520]

# =============================
# DASHBOARD
# =============================

fig = make_subplots(
    rows=2, cols=2,
    subplot_titles=(
        "Ventas por Mes",
        "Ganancia por Mes",
        "Usuarios Nuevos por Mes",
        "Relación Ventas vs Ganancia"
    )
)

# --- GRAFICO 1 ---
fig.add_trace(
    go.Scatter(x=months, y=sales, mode="lines+markers", name="Ventas"),
    row=1, col=1
)

# --- GRAFICO 2 ---
fig.add_trace(
    go.Bar(x=months, y=profit, name="Ganancia"),
    row=1, col=2
)

# --- GRAFICO 3 ---
fig.add_trace(
    go.Scatter(x=months, y=users, mode="lines+markers", name="Usuarios"),
    row=2, col=1
)

# --- GRAFICO 4 ---
fig.add_trace(
    go.Scatter(x=months, y=sales, mode="lines", name="Ventas"),
    row=2, col=2
)
fig.add_trace(
    go.Bar(x=months, y=profit, name="Ganancia"),
    row=2, col=2
)

fig.update_layout(
    title="Dashboard Interactivo de KPI",
    height=900,
    showlegend=True
)

fig.show()
