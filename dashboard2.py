import dash
from dash import dcc, html
import plotly.express as px
import pandas as pd

# =============================
# DATASET
# =============================

months = ["Enero","Febrero","Marzo","Abril","Mayo","Junio"]
sales = [66000, 51000, 105000, 56000, 87000, 94000]
costs = [37000, 62000, 21000, 21000, 22000, 25000]
profit = [s - c for s, c in zip(sales, costs)]
users = [1450, 780, 1680, 960, 1830, 520]

df = pd.DataFrame({
    "Mes": months,
    "Ventas": sales,
    "Ganancia": profit,
    "Usuarios Nuevos": users
})

# =============================
# DASH APP
# =============================

app = dash.Dash(__name__)

app.layout = html.Div(children=[
    html.H1("Dashboard Interactivo de KPI", style={"text-align": "center"}),

    # Dropdown
    html.Label("Seleccionar KPI:"),
    dcc.Dropdown(
        id="kpi-selector",
        options=[
            {"label": "Ventas", "value": "Ventas"},
            {"label": "Ganancia", "value": "Ganancia"},
            {"label": "Usuarios Nuevos", "value": "Usuarios Nuevos"}
        ],
        value="Ventas",
        clearable=False,
    ),

    dcc.Graph(id="kpi-graph"),

    html.Br(),
    html.Label("Seleccionar Mes:"),
    dcc.Dropdown(
        id="month-selector",
        options=[{"label": m, "value": m} for m in months],
        value=None,
        multi=True
    ),

    dcc.Graph(id="filtered-graph")
])

# =============================
# CALLBACKS INTERACTIVOS
# =============================

@app.callback(
    dash.Output("kpi-graph", "figure"),
    dash.Input("kpi-selector", "value")
)
def update_main_graph(selected_kpi):
    fig = px.line(df, x="Mes", y=selected_kpi, title=f"{selected_kpi} por Mes")
    return fig

@app.callback(
    dash.Output("filtered-graph", "figure"),
    dash.Input("month-selector", "value")
)
def update_filtered_graph(selected_months):
    if not selected_months:
        dff = df
    else:
        dff = df[df["Mes"].isin(selected_months)]
    fig = px.bar(dff, x="Mes", y="Ventas", title="Ventas Filtradas")
    return fig

# =============================
# MAIN
# =============================

if __name__ == "__main__":
    app.run(debug=True)
