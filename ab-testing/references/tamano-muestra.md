# Guía de tamaño de muestra

Resumen condensado de la guía original. Úsala para calcular cuántos visitantes necesita cada variante antes de lanzar un test.

## Datos necesarios

1. **Tasa de conversión base**: tu tasa actual (por ejemplo, 5%).
2. **Mejora mínima detectable (MDE)**: el cambio más pequeño que te importa detectar. Defínelo por impacto de negocio, costo de implementación y expectativas realistas.
3. **Nivel de significancia**: normalmente 95% (α = 0,05).
4. **Potencia estadística**: normalmente 80% (β = 0,20). Si hay un efecto real del tamaño del MDE, tienes 80% de probabilidad de detectarlo.

## Tablas rápidas (por variante, 95% de confianza, 80% de potencia)

### Base 1%

| Mejora a detectar | Muestra por variante | Muestra total |
|----------------|-------------------|--------------|
| 5% (1% → 1,05%) | 1.500.000 | 3.000.000 |
| 10% (1% → 1,1%) | 380.000 | 760.000 |
| 20% (1% → 1,2%) | 97.000 | 194.000 |
| 50% (1% → 1,5%) | 16.000 | 32.000 |
| 100% (1% → 2%) | 4.200 | 8.400 |

### Base 3%

| Mejora a detectar | Muestra por variante | Muestra total |
|----------------|-------------------|--------------|
| 5% (3% → 3,15%) | 480.000 | 960.000 |
| 10% (3% → 3,3%) | 120.000 | 240.000 |
| 20% (3% → 3,6%) | 31.000 | 62.000 |
| 50% (3% → 4,5%) | 5.200 | 10.400 |
| 100% (3% → 6%) | 1.400 | 2.800 |

### Base 5%

| Mejora a detectar | Muestra por variante | Muestra total |
|----------------|-------------------|--------------|
| 5% (5% → 5,25%) | 280.000 | 560.000 |
| 10% (5% → 5,5%) | 72.000 | 144.000 |
| 20% (5% → 6%) | 18.000 | 36.000 |
| 50% (5% → 7,5%) | 3.100 | 6.200 |
| 100% (5% → 10%) | 810 | 1.620 |

### Base 10%

| Mejora a detectar | Muestra por variante | Muestra total |
|----------------|-------------------|--------------|
| 5% (10% → 10,5%) | 130.000 | 260.000 |
| 10% (10% → 11%) | 34.000 | 68.000 |
| 20% (10% → 12%) | 8.700 | 17.400 |
| 50% (10% → 15%) | 1.500 | 3.000 |
| 100% (10% → 20%) | 400 | 800 |

## Duración del test

- Duración estimada = muestra necesaria por variante ÷ visitantes diarios por variante.
- Ejemplo: necesitas 7.000 por variante y recibes 500 visitantes al día repartidos 50/50 (250 por variante) → 28 días.
- **Duración mínima**: al menos 1 semana completa (cubre variación por día de la semana); idealmente 2 semanas.
- **Duración máxima**: evita tests de más de 4-6 semanas; los efectos se diluyen y el costo de oportunidad crece. Si no llega, replantea: cambio más grande, MDE mayor o menos variantes.

## Varias variantes (A/B/n)

- Cada variante extra aumenta la muestra total necesaria. Con 3 variantes, calcula como si cada par necesitara su muestra y suma.
- Regla práctica: prefiere A/B simple; añade variantes solo si el tráfico sobra.

## Calculadoras en línea

- Evan Miller: evanmiller.org/ab-testing/sample-size.html
- Optimizely: optimizely.com/sample-size-calculator
- Verifica el enlace con `browser.open` antes de compartirlo con Odismar.

## Errores habituales

- Mirar resultados y parar antes de llegar a la muestra (falsos positivos).
- Calcular la muestra con la tasa equivocada (usa la base real, no la esperada).
- Ignorar la estacionalidad (fines de semana, quincenas, campañas).
- Probar cambios tan pequeños que ningún tráfico realista los detecta.

## Cuando la muestra es inalcanzable

- Sube el MDE (busca mejoras grandes, no del 5%).
- Reduce variantes (A/B, no A/B/n).
- Prueba cambios cualitativos grandes y mide antes/después con cautela.
- Valida con usuarios reales (5-10 entrevistas valen más que un test sin potencia).

Adaptado de la skill 'ab-testing' del repo marketingskills de Corey Haines (licencia MIT) — https://github.com/coreyhaines31/marketingskills
