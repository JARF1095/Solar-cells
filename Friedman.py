import pandas as pd
import numpy as np
from scipy.stats import friedmanchisquare, rankdata
import matplotlib.pyplot as plt
import seaborn as sns

# Cargar datos
df = pd.read_csv('Graphs_2.csv')

# Promediar RMSE por (Problem, Algorithm)
df_mean = df.groupby(['Problem', 'Algorithm'], as_index=False)['RMSE'].mean()

# Obtener problemas y algoritmos únicos
problems = df_mean['Problem'].unique()
algorithms = df_mean['Algorithm'].unique()
k = len(algorithms)
n = len(problems)

# Construir matriz: filas = problemas, columnas = algoritmos
data_matrix = []
for alg in algorithms:
    vals = [df_mean[(df_mean['Problem'] == p) & (df_mean['Algorithm'] == alg)]['RMSE'].values[0] for p in problems]
    data_matrix.append(vals)
data_matrix = np.array(data_matrix).T  # ahora filas = problemas, cols = algoritmos

# Prueba de Friedman
friedman_input = [data_matrix[:, i] for i in range(k)]
stat, p_value = friedmanchisquare(*friedman_input)

# Calcular rangos promedio
ranks = np.zeros((n, k))
for i in range(n):
    ranks[i, :] = rankdata(data_matrix[i, :], method='average')
avg_ranks = np.mean(ranks, axis=0)

# Ordenar de mejor a peor (menor rango = mejor)
sorted_idx = np.argsort(avg_ranks)
sorted_algs = [algorithms[i] for i in sorted_idx]
sorted_ranks = avg_ranks[sorted_idx]

# Gráfico de barras horizontales
plt.figure(figsize=(12, 6))
sns.set_style("whitegrid")
palette = sns.color_palette("viridis", k)
bars = plt.barh(range(k), sorted_ranks, color=palette, edgecolor='black', linewidth=1.2)

# Mostrar valor del rango dentro de cada barra
for i, (bar, rank) in enumerate(zip(bars, sorted_ranks)):
    plt.text(bar.get_width() + 0.05, bar.get_y() + bar.get_height()/2,
             f'{rank:.3f}', va='center', fontsize=12, fontweight='bold')

plt.yticks(range(k), sorted_algs, fontsize=14)
plt.xlabel('Average rank (lower is better)', fontsize=16)

# Añadir el p-valor en la esquina superior derecha
plt.text(0.95, 0.95, f'Friedman p-value = {p_value:.2e}',
         transform=plt.gca().transAxes, fontsize=14,
         verticalalignment='top', horizontalalignment='right',
         bbox=dict(facecolor='white', alpha=0.8, edgecolor='none'))

plt.gca().invert_yaxis()  # Mejor arriba
plt.tight_layout()
plt.savefig('friedman_ranking.png', dpi=150)
plt.show()

print(f"Gráfico guardado como 'friedman_ranking.png'")
print(f"Estadístico de Friedman: {stat:.4f}, p-valor: {p_value:.2e}")