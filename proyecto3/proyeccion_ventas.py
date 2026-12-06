import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from sklearn.linear_model import LinearRegression
import traceback

try:
    df = dataset.copy()
    df['Order Date'] = pd.to_datetime(df['Order Date'])

    # Ventas por mes
    ventas = df.set_index('Order Date')['Sales'].resample('MS').sum().reset_index()
    ventas.columns = ['Mes', 'Ventas']

    # Variables del modelo: tendencia (t) y trimestre del ano (estacionalidad)
    def variables(fechas, t):
        X = pd.DataFrame({'t': t})
        for q in [2, 3, 4]:
            X[f'T{q}'] = (fechas.dt.quarter == q).astype(int)
        return X

    ventas['t'] = range(len(ventas))
    X = variables(ventas['Mes'], ventas['t'])
    modelo = LinearRegression().fit(X, np.log(ventas['Ventas']))

    # Proyeccion de los proximos 6 meses
    futuro = pd.DataFrame({'Mes': pd.date_range(ventas['Mes'].max() + pd.offsets.MonthBegin(1),
                                                periods=6, freq='MS')})
    futuro['t'] = range(len(ventas), len(ventas) + 6)
    Xf = variables(futuro['Mes'], futuro['t'])
    futuro['Ventas'] = np.exp(modelo.predict(Xf))

    # Rango probable (95 %) a partir del error del modelo
    error = np.std(np.log(ventas['Ventas']) - modelo.predict(X))
    futuro['Min'] = futuro['Ventas'] * np.exp(-1.96 * error)
    futuro['Max'] = futuro['Ventas'] * np.exp(1.96 * error)

    plt.figure(figsize=(11, 5))
    plt.plot(ventas['Mes'], ventas['Ventas'] / 1000, marker='o', color='#1f5fa8', label='Ventas reales')
    plt.plot(futuro['Mes'], futuro['Ventas'] / 1000, marker='o', color='#e67e22', label='Proyeccion')
    plt.fill_between(futuro['Mes'], futuro['Min'] / 1000, futuro['Max'] / 1000,
                     color='#e67e22', alpha=0.2, label='Rango probable (95 %)')
    plt.plot([ventas['Mes'].iloc[-1], futuro['Mes'].iloc[0]],
             [ventas['Ventas'].iloc[-1] / 1000, futuro['Ventas'].iloc[0] / 1000],
             color='#e67e22', linestyle=':')
    plt.ylabel('Ventas mensuales (miles de USD)')
    plt.title('Ventas a lo largo del tiempo y proyeccion para los proximos 6 meses', fontsize=12)
    plt.legend(loc='upper left', frameon=False)
    plt.gca().spines[['top', 'right']].set_visible(False)
    plt.tight_layout()
except Exception:
    plt.figure(figsize=(12, 5))
    plt.axis('off')
    plt.text(0, 1, traceback.format_exc()[-1500:], va='top', family='monospace', fontsize=8)

plt.show()
