import pandas as pd
import numpy as np
import random

def simular_trafico(num_paquetes=1000):
    tipos = ['voz', 'video', 'datos']
    algoritmos = ['FIFO', 'PQ', 'WFQ']

    data = []

    for algoritmo in algoritmos:
        for tipo in tipos:
            for i in range(num_paquetes):
                timestamp = i  # en milisegundos

                # Tamaño típico de paquete por tipo de tráfico
                if tipo == 'voz':
                    tamaño = random.randint(60, 200)  # bytes
                elif tipo == 'video':
                    tamaño = random.randint(500, 1500)
                else:  # datos
                    tamaño = random.randint(300, 1200)

                # Latencia y jitter simulados según algoritmo y tipo
                base_latencia = {'voz': 20, 'video': 40, 'datos': 60}[tipo]

                if algoritmo == 'FIFO':
                    latencia = np.random.normal(base_latencia * 1.2, 5)
                    jitter = np.random.normal(4, 1)
                elif algoritmo == 'PQ':
                    if tipo == 'voz':
                        latencia = np.random.normal(base_latencia * 0.8, 3)
                    elif tipo == 'video':
                        latencia = np.random.normal(base_latencia, 4)
                    else:
                        latencia = np.random.normal(base_latencia * 1.5, 8)
                    jitter = np.random.normal(2, 1)
                else:  # WFQ
                    latencia = np.random.normal(base_latencia, 6)
                    jitter = np.random.normal(3, 1.5)

                # Pérdida simulada según congestión
                if algoritmo == 'FIFO':
                    perdida = np.random.choice([0, 1], p=[0.9, 0.1])
                elif algoritmo == 'PQ':
                    if tipo == 'voz':
                        perdida = np.random.choice([0, 1], p=[0.98, 0.02])
                    elif tipo == 'video':
                        perdida = np.random.choice([0, 1], p=[0.95, 0.05])
                    else:
                        perdida = np.random.choice([0, 1], p=[0.8, 0.2])
                else:  # WFQ
                    perdida = np.random.choice([0, 1], p=[0.9, 0.1])

                data.append([timestamp, tipo, tamaño, latencia, jitter, perdida, algoritmo])

    df = pd.DataFrame(data, columns=[
        'timestamp_ms', 'tipo_trafico', 'tamaño_paquete_bytes',
        'latencia_ms', 'jitter_ms', 'perdida', 'algoritmo'
    ])
    return df


def analizar_trafico(df):
    resultados = []
    grupos = df.groupby(['tipo_trafico', 'algoritmo'])

    for (tipo, alg), grupo in grupos:
        lat_prom = grupo['latencia_ms'].mean()
        jitter_prom = grupo['jitter_ms'].mean()
        perdidos = grupo['perdida'].sum()
        pct_perdida = (perdidos / len(grupo)) * 100
        uso_banda = (grupo['tamaño_paquete_bytes'].sum() * 8) / (len(grupo) * 0.001) / 1e6

        resultados.append([tipo, alg, lat_prom, jitter_prom, pct_perdida, uso_banda])

    resumen = pd.DataFrame(resultados, columns=[
        'Tipo', 'Algoritmo', 'Latencia(ms)', 'Jitter(ms)',
        'Pérdida(%)', 'AnchoBanda(Mbps)'
    ])
    return resumen


# === Simulación principal ===
df = simular_trafico(num_paquetes=500)
resumen = analizar_trafico(df)

print("\n=== RESULTADOS DE LA SIMULACIÓN ===")
print(resumen)
