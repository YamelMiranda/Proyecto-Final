import pandas as pd
import matplotlib.pyplot as plt
import plotly.express as px

# =============================
#       DATASET
# =============================

months = ["Enero","Febrero","Marzo","Abril","Mayo","Junio"]
sales = [66000, 51000, 105000, 56000, 87000, 94000]
costs = [37000, 62000, 21000, 21000, 22000, 25000]
profit = [s - c for s, c in zip(sales, costs)]
users = [1450, 780, 1680, 960, 1830, 520]
conversion = [(u / max(users)) * 100 for u in users]

# Construcción del DataFrame
data = pd.DataFrame({
    "Mes": months,
    "Ventas": sales,
    "Costos": costs,
    "Ganancia": profit,
    "Usuarios Nuevos": users,
    "Conversion Rate %": [round(x,2) for x in conversion]
})

print("\n================= DATASET =================")
print(data)
print("===========================================\n")

# =============================
#   VISUALIZACIONES (MATPLOTLIB)
# =============================

# --- GRAFICO 1: Ventas por Mes ---
plt.figure()
plt.plot(data["Mes"], data["Ventas"])
plt.title("Ventas por Mes")
plt.xlabel("Mes")
plt.ylabel("Ventas")
plt.show()

# --- GRAFICO 2: Ganancia por Mes ---
plt.figure()
plt.bar(data["Mes"], data["Ganancia"])
plt.title("Ganancia por Mes")
plt.xlabel("Mes")
plt.ylabel("Ganancia")
plt.show()

# --- GRAFICO 3: Usuarios Nuevos por Mes ---
plt.figure()
plt.plot(data["Mes"], data["Usuarios Nuevos"])
plt.title("Usuarios Nuevos por Mes")
plt.xlabel("Mes")
plt.ylabel("Usuarios")
plt.show()






