import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import traceback

try:
    df = dataset.copy()
    variables = ['Profit', 'Sales', 'Quantity', 'Precio Unitario', 'Dias Envio', 'Devuelto']
    nombres = {'Profit': 'Beneficio', 'Sales': 'Ventas', 'Quantity': 'Cantidad',
               'Precio Unitario': 'Precio unitario', 'Dias Envio': 'Dias de envio',
               'Devuelto': 'Devuelto'}
    corr = df[variables].corr(method='spearman').rename(index=nombres, columns=nombres)

    plt.figure(figsize=(8, 6))
    sns.heatmap(corr, annot=True, fmt='.2f', cmap='RdBu_r', vmin=-1, vmax=1,
                square=True, linewidths=0.5)
    plt.title('Correlacion de las variables con el beneficio total', fontsize=13)
    plt.tight_layout()
except Exception:
    plt.figure(figsize=(12, 5))
    plt.axis('off')
    plt.text(0, 1, traceback.format_exc()[-1500:], va='top', family='monospace', fontsize=8)

plt.show()
