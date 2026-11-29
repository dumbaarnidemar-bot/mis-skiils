# Plantilla de loop de marketing

Copia esta plantilla y rellena las nueve partes. Un loop sin **estado/idempotencia**, **autoverificación** o **parada** no es un sistema: es una forma de hacer lo incorrecto en un horario fijo.

## Plantilla en blanco

```markdown
### El loop de <nombre>
- **Cadencia de revisión**: <cada cuánto mira — según la velocidad real de la señal, no la frecuencia con la que te gustaría recibir novedades>
- **Actúa cuando**: <la condición para HACER algo frente a solo revisar y saltar. La mayoría de las ejecuciones deben saltar.>
- **Propósito**: <el ÚNICO resultado que el loop debe mover>
- **Skills usadas**: <qué skills de marketing orquesta en cada ejecución>
- **Cuerpo del loop**:
  1. <paso — normalmente: extraer datos y comparar con la última ejecución>
  2. <paso — identificar qué, si algo, cruzó la condición de actuación>
  3. <paso — preparar o redactar la respuesta>
- **Autoverificación**: <la verificación ANTES de actuar — ¿la señal es real o ruido, estacionalidad o error de seguimiento? ¿La muestra es suficientemente grande?>
- **Estado / idempotencia**: <qué recuerda entre ejecuciones — marcador de última ejecución, clave de deduplicación, ventana de enfriamiento, conjunto de "ya atendidos" — para no actuar dos veces ni volver a molestar a las mismas personas>
- **Parada / salida**: <cuándo salta, se detiene, escala a un humano o se desactiva, y qué hace ante un error. Incluye un checkpoint humano antes de gastar dinero o publicar.>
- **Salida**: <dónde van los resultados — un archivo, un borrador, una notificación, un informe>
```

## Preguntas para rellenar (en orden)

1. ¿Qué resultado protege o hace crecer? → *Propósito*.
2. ¿A qué velocidad cambia esa señal? (horas / días / semanas / meses) → *Cadencia de revisión*.
3. ¿Qué debe ser verdad para que valga la pena actuar? (umbral cruzado, elemento nuevo, regresión frente a la línea base) → *Actúa cuando*.
4. ¿Qué datos lee y qué produce en cada ejecución? → *Cuerpo del loop* + *Salida*.
5. ¿Qué haría que actuara por una señal falsa? (ruido, estacionalidad, seguimiento roto, muestra pequeña) → *Autoverificación*.
6. ¿Qué debe recordar para no repetirse? (clave de deduplicación, enfriamiento, marcador de última ejecución) → *Estado / idempotencia*.
7. ¿Cuándo debe parar, saltar o pasar a un humano? (nada que hacer, error, decisión de gasto o publicación, N intentos fallidos) → *Parada / salida*.

Si no puedes responder 5, 6 y 7 de forma concreta, el loop no está listo para ejecutarse.

## Ejemplo trabajado

```markdown
### El loop de primera activación
- **Cadencia de revisión**: Diaria
- **Actúa cuando**: Un usuario que se registró hace 48 h sigue sin haber hecho su primera acción clave y no está ya en esta secuencia de empujones.
- **Propósito**: Aumentar el porcentaje de registros nuevos que llegan al primer valor.
- **Skills usadas**: onboarding, emails, analytics
- **Cuerpo del loop**:
  1. Extrae los registros de hace ~48 h y su estado de primera acción.
  2. Filtra a los que tienen cero acciones y ningún empujón activo.
  3. Redacta un correo dirigido ("cómo lograr tu primera acción": enlace a la guía, bloqueo común, oferta de ayuda).
- **Autoverificación**: ¿"sin acción" es una brecha real de activación o de seguimiento (acciones que ocurren pero no se registran)? Confirma con los registros del servidor antes de escribir.
- **Estado / idempotencia**: Registra qué usuarios entraron en la secuencia; excluye a quien ya hizo la acción; un empujón por usuario y etapa.
- **Parada / salida**: Tras 2 empujones sin acción, para y deriva al loop de reenganche general; no sigas escribiendo. Omite la ejecución si los datos parecen desactualizados.
- **Salida**: Un correo preparado por usuario que califica + conteo diario de activaciones nuevas.
```

## Checklist de lanzamiento de un loop

- [ ] Las nueve partes están rellenadas con valores concretos.
- [ ] El archivo de estado existe y tiene una primera versión (`~/workspace/loops/<nombre>/state.md`).
- [ ] El checkpoint humano está definido para publicar, gastar o enviar.
- [ ] La tarea programada (cron) está creada con las instrucciones del loop.
- [ ] Se probó una ejecución manual antes de programarla.
- [ ] Hay un interruptor de apagado: cómo desactivar el loop (borrar o pausar la tarea programada).
