# Informe — Barras y pastel: reporte para gerencia (Práctica 4a-bis)

**Para:** Gerencia de RetailAndina S.A. · **De:** Equipo de Business Intelligence · **Fecha:** 10/12/2026

## Resumen ejecutivo

En este reporte se comparó la frecuencia de días registrados frente al volumen de 
ventas (en USD) por región y sucursal de RetailAndina S.A. Aunque la Sierra 
concentra el 60% de los registros (168 días) y el mayor volumen total (\$266,792), 
la Costa lidera en eficiencia con una venta media diaria de \$2,212.36 frente a los 
\$1,588.05 de la Sierra. Esta distinción permite a gerencia evitar sesgos por 
cantidad de locales y focalizar inversiones o metas comerciales en las 
sucursales de mayor rendimiento diario como Guayaquil Centro (\$2,337.80/día).

## 1. Tablas de frecuencia

### Por región

| Región    | Frecuencia absoluta | Frecuencia relativa |
|-----------|--------------------:|--------------------:|
| Sierra    |                 168 |                0.60 |
| Costa     |                 112 |                0.40 |
| **Total** |             **280** |            **1.00** |

### Por sucursal

| Sucursal         | Frecuencia absoluta | Frecuencia relativa |
|------------------|--------------------:|--------------------:|
| Cuenca           |                  56 |                0.20 |
| Guayaquil Centro |                  56 |                0.20 |
| Guayaquil Norte  |                  56 |                0.20 |
| Quito Norte      |                  56 |                0.20 |
| Quito Sur        |                  56 |                0.20 |
| **Total**        |             **280** |            **1.00** |

Las frecuencias absolutas suman exactamente 280 registros y las relativas suman 1.0 (100%). 
La frecuencia de días mide únicamente la cantidad de jornadas operativas reportadas 
por cada local (56 días cada uno curiosamente), pero **no** mide el desempeño 
comercial, la facturación ni la rentabilidad de las operaciones.

## 2. Barras de días

![Días registrados por región](figuras/barras_dias_region.png)

* **Días por región:** Se observa de un vistazo que la Sierra cuenta con 168 días registrados frente a los 112 de la Costa (una diferencia de 56 días). Se aplicó un título descriptivo, etiquetas con unidades ("Días registrados") y una escala vertical que inicia estrictamente en cero hasta 200 para no distorsionar la proporción visual.

![Días registrados por sucursal](figuras/barras_dias_sucursal.png)

* **Días por sucursal:** Las cinco sucursales presentan exactamente la misma cantidad de registros (56 días cada una), formando una distribución uniforme. Se utilizaron barras horizontales para facilitar la lectura de los nombres de las sucursales, manteniendo la escala desde cero hasta 60 y etiquetando el eje X con "Días registrados".

## 3. Días vs. volumen

Completa la tabla:

| Región    |    Días |     % días | Ventas (USD) |  % volumen | Venta media por día |
|-----------|--------:|-----------:|-------------:|-----------:|--------------------:|
| Sierra    |     168 |      60.0% |     $266,792 |     51.85% |           $1,588.05 |
| Costa     |     112 |      40.0% |     $247,784 |     48.15% |           $2,212.36 |
| **Total** | **280** | **100.0%** | **$514,576** | **100.0%** |       **$1,837.77** |

Tomando como base los **días registrados**, la Sierra tiene más registros 
(168 frente a 112); sin embargo, al evaluar sobre la base de 
**dólares por jornada**, la Costa vende más por día (\$2,212.36 frente a \$1,588.05). Ambas respuestas no coinciden porque la Sierra tiene tres sucursales operando mientras que la Costa tiene dos, lo que infla el conteo de días y el volumen acumulado de la Sierra pese a tener menor productividad por local.

## 4. Barras de volumen

![Volumen de ventas por región](figuras/barras_volumen_region.png)

* **Volumen por región:** La Sierra alcanza \$266,792 en ventas totales y 
la Costa \$247,784, mostrando una brecha mucho menor ($19,008) que la observada 
en el conteo de días. Se respetó el inicio de escala en cero y se formateó el eje 
Y ("Ventas (USD)") con separadores de miles para agilizar la lectura ejecutiva.

![Volumen de ventas por sucursal](figuras/barras_volumen_sucursal.png)

* **Volumen por sucursal:** Guayaquil Centro lidera la facturación con \$130,917, seguida por Guayaquil Norte (\$116,867) y Quito Norte (\$108,537), mientras que Cuenca cierra con \$72,471. Las barras se dispusieron horizontalmente para evitar el solapamiento de nombres largos y se ordenaron de mayor a menor magnitud para identificar el ranking de ventas de forma inmediata.

## 5. Pasteles

![Proporción de días por región](figuras/pastel_dias_region.png)

- **Pastel por región:** Al tener solo 2 categorías, muestra claramente la división 60.0% vs. 40.0%, aunque no aporta información adicional frente al gráfico de barras y dificulta comparar alturas exactas sin leer las etiquetas numéricas.

![Participación de volumen por sucursal](figuras/pastel_volumen_sucursal.png)

- **Pastel por sucursal:** Al incluir 5 categorías con porcentajes cercanos (como 25.4% en Guayaquil Centro frente a 22.7% en Guayaquil Norte y 21.1% en Quito Norte), el ojo humano no logra distinguir con precisión qué ángulo es mayor sin depender de los números; en su lugar se debe usar siempre un **gráfico de barras horizontales ordenadas**.

## 6. Interpretación para gerencia

La región **Costa** vende más por día (\$2,212.36/día frente a \$1,588.05/día en la Sierra), pero no coincide con la región de mayor cantidad de días (Sierra, con 168 registros) porque la Sierra agrupa tres puntos de venta frente a dos de la Costa. Con esta información, gerencia debería evaluar la apertura de una tercera sucursal en la Costa dado su alto ticket promedio diario, y auditar los procesos comerciales de las tiendas de menor rendimiento en la Sierra (especialmente Cuenca, con $1,294.12/día).

## Checklist antes de entregar

- [x] Las tablas cierran en 280 y 1.0.
- [x] Los títulos dicen qué se muestra.
- [x] Los ejes tienen unidades.
- [x] Las barras arrancan en cero.
- [x] Las barras de sucursal están ordenadas y son horizontales.
- [x] El pastel de región tiene una frase de evaluación.
- [x] El pastel de sucursal tiene un diagnóstico.
- [x] Cada gráfico tiene 2–3 líneas de interpretación con cifras.
- [x] El código corre desde la raíz del repositorio.
- [x] Los gráficos están guardados en `figuras/`.