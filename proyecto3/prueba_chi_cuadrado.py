import pandas as pd
import matplotlib.pyplot as plt
from scipy.stats import chi2_contingency
import traceback

try:
    df = dataset.copy()
    pedidos = df.drop_duplicates('Order ID')

    fig, axes = plt.subplots(1, 2, figsize=(12, 5))

    for ax, col, base, nombre in [(axes[0], 'Region', pedidos, 'region'),
                                  (axes[1], 'Category', df, 'categoria')]:
        tasa = base.groupby(col)['Devuelto'].mean().sort_values() * 100
        tabla = pd.crosstab(base[col], base['Devuelto'])
        chi2, p, gl, esperado = chi2_contingency(tabla)

        colores = ['#c0392b' if v == tasa.max() and p < 0.05 else '#95a5a6' for v in tasa]
        ax.barh(tasa.index, tasa.values, color=colores)
        for i, v in enumerate(tasa.values):
            ax.text(v + 0.2, i, f'{v:.1f} %', va='center', fontsize=10)

        resultado = 'Diferencia significativa' if p < 0.05 else 'Sin diferencia significativa'
        texto_p = 'p < 0.001' if p < 0.001 else f'p = {p:.3f}'
        ax.set_title(f'Por {nombre}: chi2 = {chi2:.1f}, {texto_p}\n{resultado}', fontsize=11)
        ax.set_xlabel('Tasa de devolucion (%)')
        ax.set_xlim(0, tasa.max() * 1.25)
        ax.spines[['top', 'right']].set_visible(False)

    plt.tight_layout()
except Exception:
    plt.figure(figsize=(12, 5))
    plt.axis('off')
    plt.text(0, 1, traceback.format_exc()[-1500:], va='top', family='monospace', fontsize=8)

plt.show()
