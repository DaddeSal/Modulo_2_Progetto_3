import pandas as pd
import numpy as np
import seaborn as sns
import matplotlib.pyplot as plt
import json
import plotly.express as px
np.random.seed(42)

n_righe = 1000

categoria = np.random.choice(["Furniture","Office Supplies","technology"], size= n_righe)
sottocategorie = np.random.choice(["Chairs", "Paper", "Phones", "Tables", "Binders"], size=n_righe)
regioni = np.random.choice(["Nord", "Centro", "Sud"], size=n_righe)
State = np.random.choice(["Lombardia", "Toscana", "Campania", "Lazio", "Veneto"], size=n_righe)

vendite = np.random.randint(10,1000, size=n_righe)
quantità = np.random.randint(1,10, size = n_righe)
utili = vendite * np.random.uniform(0.1,0.5, size=n_righe)
utili = np.round(utili,2)

date_ordine = pd.date_range(start="2023-01-01", end="2025-12-31", periods=n_righe)
date_spedizione = pd.date_range(start="2023-01-04", end="2026-01-05", periods=n_righe)

df = pd.DataFrame({
    "Order Date": date_ordine,
    "Ship Date": date_spedizione,
    "Category": categoria,
    "Sub-Category": sottocategorie,
    "Sales": vendite,
    "Profit": utili,
    "Region": regioni,
    "State": State,
    "Quantity": quantità
})

df = pd.concat([df,df.iloc[:2]], ignore_index=True) # aggiungo qualche duplicato e valore nullo
df.loc[5,"Sales"]= np.nan
df.loc[10,"Profit"]= np.nan


#PARTE 1 - PULIZIA DATI

df["Order Date"]=pd.to_datetime(df["Order Date"]) #conversione
df["Ship Date"]=pd.to_datetime(df["Ship Date"]) #conversione

df = df.dropna() #rimozione valore nulli
df = df.drop_duplicates() #rimozione duplicati

df["Year"]= df["Order Date"].dt.year



#PARTE 2 - ANALISI ESPLORATIVA

analisi_annuale = df.groupby("Year")[["Sales","Profit"]].sum().reset_index()

plt.figure(figsize=(8, 5))


plt.plot(analisi_annuale["Year"], analisi_annuale["Sales"], 
         marker='o', linewidth=2, label="Vendite Totali", color="blue")


plt.plot(analisi_annuale["Year"], analisi_annuale["Profit"], 
         marker='o', linewidth=2, label="Profitto Totale", color="green")


plt.title("Andamento Annuale di Vendite e Profitti (€)")
plt.xlabel("Anno")
plt.ylabel("Valore in Euro (€)")

plt.xticks(analisi_annuale["Year"])


plt.legend()
plt.grid(True)


plt.tight_layout()
plt.show()

top_sottocategorie = df.groupby("Sub-Category")["Sales"].sum().sort_values(ascending=False).head(5).reset_index()

plt.figure(figsize=(8,8))

plt.pie(top_sottocategorie["Sales"],
        labels=top_sottocategorie["Sub-Category"],
        autopct='%1.1f%%')
plt.title("Percentuali delle top 5 sottocategorie")
plt.tight_layout()
plt.show()

vendite_regioni = df.groupby("State")["Sales"].sum().reset_index()

with open("mappa.txt", "r", encoding="utf-8") as f:
    geojson_locale = json.load(f)

fig_mappa = px.choropleth(
    vendite_regioni,
    geojson=geojson_locale,
    locations="State",
    featureidkey="properties.reg_name",
    color="Sales",
    color_continuous_scale="Reds",
    labels={"Sales": "Totale Vendite (€)", "State": "Regione"},
    title="Mappa Interattiva della Distribuzione delle Vendite per Regione"
)

fig_mappa.update_geos(fitbounds="locations", visible=False)

fig_mappa.show()