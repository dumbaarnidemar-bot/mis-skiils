# Plantillas de test A/B

Resumen condensado de las plantillas originales. Copia y rellena una por cada test.

## Plantilla de documento de test

```
## [Nombre del experimento]
**Fecha**: [fecha de inicio]
**Responsable**: [nombre]
**Estado**: [diseño / en curso / analizado / implementado]

### Hipótesis
Porque [observación o dato],
creemos que [cambio]
causará [resultado esperado]
para [público].
Sabremos que es verdad cuando [métricas].

### Variantes
- **Control (A)**: [descripción y captura]
- **Variante (B)**: [descripción y captura]
- **Cambio aislado**: [una sola variable]

### Métricas
- **Principal**: [métrica y cómo se mide]
- **Secundarias**: [lista]
- **De seguridad**: [lista y umbral de parada]

### Muestra y duración
- **Base actual**: [tasa %]
- **MDE**: [mejora mínima a detectar]
- **Muestra por variante**: [n]
- **Tráfico diario**: [visitantes/día]
- **Duración estimada**: [días]
- **Reparto**: [50/50 u otro]

### Resultados
- **Muestra alcanzada**: [n por variante]
- **Métrica principal**: A [x%] vs. B [y%] — cambio [±z%]
- **Intervalo de confianza 95%**: [rango]
- **Valor p**: [valor]
- **Secundarias**: [resumen]
- **Seguridad**: [¿empeoró algo?]

### Decisión
[Implementar variante / mantener control / no concluyente / repetir]
**Aprendizaje**: [qué aprendimos]
**Patrón reutilizable**: [insight aplicable a otras páginas]
```

## Plantilla de entrada al manual de patrones (playbook)

```
## [Nombre del experimento]
**Fecha**: [fecha]
**Hipótesis**: [hipótesis]
**Muestra**: [n por variante]
**Resultado**: [ganador/perdedor/no concluyente] — [métrica principal] cambió [X%] (IC 95%: [rango], p=[valor])
**Seguridad**: [resultados de métricas de seguridad]
**Diferencias por segmento**: [móvil, escritorio, nuevos, recurrentes]
**Por qué funcionó o falló**: [análisis]
**Patrón**: [insight reutilizable — ej.: "la prueba social junto al CTA de precios aumenta la selección de plan"]
**Aplicar a**: [otras páginas o flujos donde probar este patrón]
**Estado**: [implementado / en pausa / necesita seguimiento]
```

## Checklist rápido pre-lanzamiento

- [ ] Hipótesis escrita en el formato "Porque… creemos…"
- [ ] Una sola variable entre control y variante
- [ ] Métrica principal y métricas de seguridad definidas
- [ ] Tamaño de muestra calculado y duración estimada
- [ ] Medición verificada en ambas variantes
- [ ] QA hecho en móvil y escritorio

Adaptado de la skill 'ab-testing' del repo marketingskills de Corey Haines (licencia MIT) — https://github.com/coreyhaines31/marketingskills
