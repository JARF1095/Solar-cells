import numpy as np
import matplotlib.pyplot as plt


DD_BEDA = np.load(r"D:\Desktop\Proyectos\Solar cells\Curvas Convergencia\DD_BayEDA_cc.npy", allow_pickle=True)
DD_chaotic_BEDA = np.load(r"D:\Desktop\Proyectos\Solar cells\Curvas Convergencia\DD_chaoticBayEDA_cc.npy", allow_pickle=True)
DD_chaotic_GA = np.load(r"D:\Desktop\Proyectos\Solar cells\Curvas Convergencia\DD_chaoticGA_cc.npy", allow_pickle=True)
DD_copula_EDA = np.load(r"D:\Desktop\Proyectos\Solar cells\Curvas Convergencia\DD_copula_EDA_cc.npy", allow_pickle=True)
DD_DE = np.load(r"D:\Desktop\Proyectos\Solar cells\Curvas Convergencia\DD_DE_cc.npy", allow_pickle=True)
DD_EDA = np.load(r"D:\Desktop\Proyectos\Solar cells\Curvas Convergencia\DD_EDA_cc.npy", allow_pickle=True)
DD_GA = np.load(r"D:\Desktop\Proyectos\Solar cells\Curvas Convergencia\DD_Genetic_cc.npy", allow_pickle=True)
DD_GANEDA = np.load(r"D:\Desktop\Proyectos\Solar cells\Curvas Convergencia\DD_GANEDA_cc.npy", allow_pickle=True)
DD_GNNEDA = np.load(r"D:\Desktop\Proyectos\Solar cells\Curvas Convergencia\DD_GNNEDA_cc.npy", allow_pickle=True)
DD_PSO = np.load(r"D:\Desktop\Proyectos\Solar cells\Curvas Convergencia\DD_PSO_cc.npy", allow_pickle=True)

DD_BEDA = np.mean(DD_BEDA, axis=0)
DD_chaotic_BEDA = np.mean(DD_chaotic_BEDA, axis=0)
DD_chaotic_GA = np.mean(DD_chaotic_GA, axis=0)
DD_copula_EDA = np.mean(DD_copula_EDA, axis=0)
DD_DE = np.mean(DD_DE, axis=0)
DD_EDA = np.mean(DD_EDA, axis=0)
DD_GA = np.mean(DD_GA, axis=0)
DD_GANEDA = np.mean(DD_GANEDA, axis=0)
DD_GNNEDA = np.mean(DD_GNNEDA, axis=0)
DD_PSO = np.mean(DD_PSO, axis=0)

# Diccionario con todos los algoritmos
algorithms = {
    'BEDA': DD_BEDA,
    'chaotic-BEDA': DD_chaotic_BEDA,
    'chaotic-GA': DD_chaotic_GA,
    'copula-EDA': DD_copula_EDA,
    'DE': DD_DE,
    'EDA': DD_EDA,
    'GA': DD_GA,
    'GANEDA': DD_GANEDA,
    'GNNEDA': DD_GNNEDA,
    'PSO': DD_PSO
}

# Crear figura con tamaño personalizado
fig, ax = plt.subplots(figsize=(8, 5))

# Colores llamativos
colors = plt.cm.tab10(np.linspace(0, 1, len(algorithms)))

# Graficar cada algoritmo
for (name, data), color in zip(algorithms.items(), colors):
    iterations = np.arange(len(data))
    # Verificar si es BEDA para usar línea más gruesa
    if name == 'chaotic-BEDA':
        ax.plot(iterations, data, label=name, color=color, linewidth=3, marker='o', markevery=50, markersize=3)
    else:
        ax.plot(iterations, data, label=name, color=color, linewidth=1.5)

# Personalizar gráfico
ax.set_xlabel('Iterations', fontsize=14, fontweight='bold')
ax.set_ylabel('RSME', fontsize=14, fontweight='bold')
ax.legend(loc='best', framealpha=0.9, fontsize=12)
ax.grid(True, alpha=0.3, linestyle='--')

# Escala semilog si es necesario
ax.set_yscale('log')

# Ajustar layout
plt.tight_layout()

plt.savefig('Double diode Convergence Curves.png', dpi=300)
plt.show()

# Single diode
SD_BEDA = np.load(r"D:\Desktop\Proyectos\Solar cells\Curvas Convergencia\SD_BayEDA_cc.npy", allow_pickle=True)
SD_chaotic_BEDA = np.load(r"D:\Desktop\Proyectos\Solar cells\Curvas Convergencia\SD_chaoticBayEDA_cc.npy", allow_pickle=True)
SD_chaotic_GA = np.load(r"D:\Desktop\Proyectos\Solar cells\Curvas Convergencia\SD_chaoticGA_cc.npy", allow_pickle=True)
SD_copula_EDA = np.load(r"D:\Desktop\Proyectos\Solar cells\Curvas Convergencia\SD_copula_EDA_cc.npy", allow_pickle=True)
SD_DE = np.load(r"D:\Desktop\Proyectos\Solar cells\Curvas Convergencia\SD_DE_cc.npy", allow_pickle=True)
SD_EDA = np.load(r"D:\Desktop\Proyectos\Solar cells\Curvas Convergencia\SD_EDA_cc.npy", allow_pickle=True)
SD_GA = np.load(r"D:\Desktop\Proyectos\Solar cells\Curvas Convergencia\SD_Genetic_cc.npy", allow_pickle=True)
SD_GANEDA = np.load(r"D:\Desktop\Proyectos\Solar cells\Curvas Convergencia\SD_GANEDA_cc.npy", allow_pickle=True)
SD_GNNEDA = np.load(r"D:\Desktop\Proyectos\Solar cells\Curvas Convergencia\SD_GNNEDA_cc.npy", allow_pickle=True)
SD_PSO = np.load(r"D:\Desktop\Proyectos\Solar cells\Curvas Convergencia\SD_PSO_cc.npy", allow_pickle=True)

SD_BEDA = np.mean(SD_BEDA, axis=0)
SD_chaotic_BEDA = np.mean(SD_chaotic_BEDA, axis=0)
SD_chaotic_GA = np.mean(SD_chaotic_GA, axis=0)
SD_copula_EDA = np.mean(SD_copula_EDA, axis=0)
SD_DE = np.mean(SD_DE, axis=0)
SD_EDA = np.mean(SD_EDA, axis=0)
SD_GA = np.mean(SD_GA, axis=0)
SD_GANEDA = np.mean(SD_GANEDA, axis=0)
SD_GNNEDA = np.mean(SD_GNNEDA, axis=0)
SD_PSO = np.mean(SD_PSO, axis=0)

# Diccionario con todos los algoritmos
algorithms = {
    'BEDA': SD_BEDA,
    'chaotic-BEDA': SD_chaotic_BEDA,
    'chaotic-GA': SD_chaotic_GA,
    'copula-EDA': SD_copula_EDA,
    'DE': SD_DE,
    'EDA': SD_EDA,
    'GA': SD_GA,
    'GANEDA': SD_GANEDA,
    'GNNEDA': SD_GNNEDA,
    'PSO': SD_PSO
}

# Crear figura con tamaño personalizado
fig, ax = plt.subplots(figsize=(8, 5))

# Colores llamativos
colors = plt.cm.tab10(np.linspace(0, 1, len(algorithms)))

# Graficar cada algoritmo
for (name, data), color in zip(algorithms.items(), colors):
    iterations = np.arange(len(data))
    # Verificar si es BEDA para usar línea más gruesa
    if name == 'chaotic-BEDA':
        ax.plot(iterations, data, label=name, color=color, linewidth=3, marker='o', markevery=50, markersize=3)
    else:
        ax.plot(iterations, data, label=name, color=color, linewidth=1.5)

# Personalizar gráfico
ax.set_xlabel('Iterations', fontsize=14, fontweight='bold')
ax.set_ylabel('RSME', fontsize=14, fontweight='bold')
ax.legend(loc='best', framealpha=0.9, fontsize=12)
ax.grid(True, alpha=0.3, linestyle='--')

# Escala semilog si es necesario
ax.set_yscale('log')

# Ajustar layout
plt.tight_layout()

plt.savefig('Single diode Convergence Curves.png', dpi=300)
plt.show()

# Triple diode
TD_BEDA = np.load(r"D:\Desktop\Proyectos\Solar cells\Curvas Convergencia\TD_BayEDA_cc.npy", allow_pickle=True)
TD_chaotic_BEDA = np.load(r"D:\Desktop\Proyectos\Solar cells\Curvas Convergencia\TD_chaoticBayEDA_cc.npy", allow_pickle=True)
TD_chaotic_GA = np.load(r"D:\Desktop\Proyectos\Solar cells\Curvas Convergencia\TD_chaoticGA_cc.npy", allow_pickle=True)
TD_copula_EDA = np.load(r"D:\Desktop\Proyectos\Solar cells\Curvas Convergencia\TD_copula_EDA_cc.npy", allow_pickle=True)
TD_DE = np.load(r"D:\Desktop\Proyectos\Solar cells\Curvas Convergencia\TD_DE_cc.npy", allow_pickle=True)
TD_EDA = np.load(r"D:\Desktop\Proyectos\Solar cells\Curvas Convergencia\TD_EDA_cc.npy", allow_pickle=True)
TD_GA = np.load(r"D:\Desktop\Proyectos\Solar cells\Curvas Convergencia\TD_Genetic_cc.npy", allow_pickle=True)
TD_GANEDA = np.load(r"D:\Desktop\Proyectos\Solar cells\Curvas Convergencia\TD_GANEDA_cc.npy", allow_pickle=True)
TD_GNNEDA = np.load(r"D:\Desktop\Proyectos\Solar cells\Curvas Convergencia\TD_GNNEDA_cc.npy", allow_pickle=True)
TD_PSO = np.load(r"D:\Desktop\Proyectos\Solar cells\Curvas Convergencia\TD_PSO_cc.npy", allow_pickle=True)

TD_BEDA = np.mean(TD_BEDA, axis=0)
TD_chaotic_BEDA = np.mean(TD_chaotic_BEDA, axis=0)
TD_chaotic_GA = np.mean(TD_chaotic_GA, axis=0)
TD_copula_EDA = np.mean(TD_copula_EDA, axis=0)
TD_DE = np.mean(TD_DE, axis=0)
TD_EDA = np.mean(TD_EDA, axis=0)
TD_GA = np.mean(TD_GA, axis=0)
TD_GANEDA = np.mean(TD_GANEDA, axis=0)
TD_GNNEDA = np.mean(TD_GNNEDA, axis=0)
TD_PSO = np.mean(TD_PSO, axis=0)

# Diccionario con todos los algoritmos
algorithms = {
    'BEDA': TD_BEDA,
    'chaotic-BEDA': TD_chaotic_BEDA,
    'chaotic-GA': TD_chaotic_GA,
    'copula-EDA': TD_copula_EDA,
    'DE': TD_DE,
    'EDA': TD_EDA,
    'GA': TD_GA,
    'GANEDA': TD_GANEDA,
    'GNNEDA': TD_GNNEDA,
    'PSO': TD_PSO
}

# Crear figura con tamaño personalizado
fig, ax = plt.subplots(figsize=(8, 5))

# Colores llamativos
colors = plt.cm.tab10(np.linspace(0, 1, len(algorithms)))

# Graficar cada algoritmo
for (name, data), color in zip(algorithms.items(), colors):
    iterations = np.arange(len(data))
    # Verificar si es BEDA para usar línea más gruesa
    if name == 'chaotic-BEDA':
        ax.plot(iterations, data, label=name, color=color, linewidth=3, marker='o', markevery=50, markersize=3)
    else:
        ax.plot(iterations, data, label=name, color=color, linewidth=1.5)

# Personalizar gráfico
ax.set_xlabel('Iterations', fontsize=14, fontweight='bold')
ax.set_ylabel('RSME', fontsize=14, fontweight='bold')
ax.legend(loc='best', framealpha=0.9, fontsize=12)
ax.grid(True, alpha=0.3, linestyle='--')

# Escala semilog si es necesario
ax.set_yscale('log')

# Ajustar layout
plt.tight_layout()

plt.savefig('Triple diode Convergence Curves.png', dpi=300)
plt.show()

# Opposite double diode

ODD_BEDA = np.load(r"D:\Desktop\Proyectos\Solar cells\Curvas Convergencia\OTD_BayEDA_cc.npy", allow_pickle=True)
ODD_chaotic_BEDA = np.load(r"D:\Desktop\Proyectos\Solar cells\Curvas Convergencia\OTD_chaoticBayEDA_cc.npy", allow_pickle=True)
ODD_chaotic_GA = np.load(r"D:\Desktop\Proyectos\Solar cells\Curvas Convergencia\OTD_chaoticGA_cc.npy", allow_pickle=True)
ODD_copula_EDA = np.load(r"D:\Desktop\Proyectos\Solar cells\Curvas Convergencia\OTD_copula_EDA_cc.npy", allow_pickle=True)
ODD_DE = np.load(r"D:\Desktop\Proyectos\Solar cells\Curvas Convergencia\OTD_DE_cc.npy", allow_pickle=True)
ODD_EDA = np.load(r"D:\Desktop\Proyectos\Solar cells\Curvas Convergencia\OTD_EDA_cc.npy", allow_pickle=True)
ODD_GA = np.load(r"D:\Desktop\Proyectos\Solar cells\Curvas Convergencia\OTD_GA_cc.npy", allow_pickle=True)
ODD_GANEDA = np.load(r"D:\Desktop\Proyectos\Solar cells\Curvas Convergencia\OTD_GANEDA_cc.npy", allow_pickle=True)
ODD_GNNEDA = np.load(r"D:\Desktop\Proyectos\Solar cells\Curvas Convergencia\OTD_GNNEDA_cc.npy", allow_pickle=True)
ODD_PSO = np.load(r"D:\Desktop\Proyectos\Solar cells\Curvas Convergencia\OTD_PSO_cc.npy", allow_pickle=True)

ODD_BEDA = np.mean(ODD_BEDA, axis=0)
ODD_chaotic_BEDA = np.mean(ODD_chaotic_BEDA, axis=0)
ODD_chaotic_GA = np.mean(ODD_chaotic_GA, axis=0)
ODD_copula_EDA = np.mean(ODD_copula_EDA, axis=0)
ODD_DE = np.mean(ODD_DE, axis=0)
ODD_EDA = np.mean(ODD_EDA, axis=0)
ODD_GA = np.mean(ODD_GA, axis=0)
ODD_GANEDA = np.mean(ODD_GANEDA, axis=0)
ODD_GNNEDA = np.mean(ODD_GNNEDA, axis=0)
ODD_PSO = np.mean(ODD_PSO, axis=0)

# Diccionario con todos los algoritmos
algorithms = {
    'BEDA': ODD_BEDA,
    'chaotic-BEDA': ODD_chaotic_BEDA,
    'chaotic-GA': ODD_chaotic_GA,
    'copula-EDA': ODD_copula_EDA,
    'DE': ODD_DE,
    'EDA': ODD_EDA,
    'GA': ODD_GA,
    'GANEDA': ODD_GANEDA,
    'GNNEDA': ODD_GNNEDA,
    'PSO': ODD_PSO
}

# Crear figura con tamaño personalizado
fig, ax = plt.subplots(figsize=(8, 5))

# Colores llamativos
colors = plt.cm.tab10(np.linspace(0, 1, len(algorithms)))

# Graficar cada algoritmo
for (name, data), color in zip(algorithms.items(), colors):
    iterations = np.arange(len(data))
    # Verificar si es BEDA para usar línea más gruesa
    if name == 'chaotic-BEDA':
        ax.plot(iterations, data, label=name, color=color, linewidth=3, marker='o', markevery=50, markersize=3)
    else:
        ax.plot(iterations, data, label=name, color=color, linewidth=1.5)

# Personalizar gráfico
ax.set_xlabel('Iterations', fontsize=14, fontweight='bold')
ax.set_ylabel('RSME', fontsize=14, fontweight='bold')
ax.legend(loc='best', framealpha=0.9, fontsize=12)
ax.grid(True, alpha=0.3, linestyle='--')

# Escala semilog si es necesario
ax.set_yscale('log')

# Ajustar layout
plt.tight_layout()

plt.savefig('Opposite double diode Convergence Curves.png', dpi=300)
plt.show()