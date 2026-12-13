# Controles comunes de gestión de producto

Lee este archivo al iniciar el trabajo con la skill. Mantén los registros dentro
de los entregables o en una sección compartida, según el tamaño del producto; no
crees un documento separado por cada registro si no aporta utilidad.

## 1. Contexto, estado y aprobación

Antes de trabajar, registra el alcance solicitado, la fase actual, las fuentes
disponibles y la profundidad elegida. Conserva un registro mínimo de fases:

| Fase | Entregable y versión | Estado | Entradas utilizadas | Aprobación explícita | Pendientes y efecto |
|---|---|---|---|---|---|
| [P1–P7] | [Título, versión y ubicación] | [Estado] | [Versiones o fuentes] | [Mensaje/acta y fecha disponible, o pendiente] | [Qué impide y qué permite] |

Estados: **en elaboración**, **en revisión**, **aprobada**, **bloqueada** o
**requiere revalidación**. Un entregable revisado por el agente sigue en revisión
hasta la aprobación del usuario. No inventes fechas, actas o responsables.

Un pendiente no bloqueante puede mantenerse si está identificado, tiene una
acción de resolución y no invalida el siguiente paso. Para una fase con bloqueos,
presenta el trabajo realizado y las decisiones necesarias; no solicites pasar a
la siguiente como si estuviera lista. La aprobación de un borrador no elimina un
bloqueo ni constituye validación empírica.

## 2. Evidencia e incertidumbre

Clasifica las afirmaciones que sustentan decisiones:

- **Evidencia:** observación o dato con fuente identificable, fecha o periodo si
  está disponible, contexto y límites. Algo aportado por el usuario se atribuye
  a esa fuente; no se presenta como investigación independiente.
- **Hallazgo respaldado:** interpretación apoyada en evidencias identificadas.
  Expresa su alcance y limitaciones; una entrevista no demuestra prevalencia en
  toda la población. Usa «confirmado» solo dentro del ámbito que el respaldo
  permita y de las reglas de validación acordadas.
- **Supuesto o hipótesis:** afirmación pendiente de comprobar. Identifica su
  impacto, cómo se validará y qué resultado cambiaría la decisión.
- **Propuesta o decisión:** elección de producto. Distingue propuesta del agente
  de decisión aprobada y enlaza su justificación.

No inventes investigación, citas de usuarios, cifras de mercado, resultados de
experimentos, metas aprobadas, estimaciones ni decisiones. Una frase sintética de
una persona debe etiquetarse como ilustración, nunca como testimonio real. No
deduzcas una ventaja competitiva demostrada por la obligación de llenar un campo.

Para información pública variable o incierta, verifica con fuentes actuales y
cítalas. Si no se puede verificar, indícalo. No conviertas datos inexistentes en
evidencia por asignarles un porcentaje de confianza.

| ID | Tipo y afirmación | Fuente o fundamento y límites | Impacto en decisiones | Validación o siguiente acción | Estado |
|---|---|---|---|---|---|
| [EV/HIP/RIE-ID] | [Evidencia, hipótesis o riesgo] | [Fuente/fecha disponible o desconocido] | [IDs afectados] | [Acción, responsable confirmado o por asignar, condición de resolución] | [Pendiente/respaldado/descartado, según tipo] |

Pregunta por información **crítica** cuando su ausencia pueda cambiar el
problema, los usuarios, una restricción obligatoria, el alcance o la viabilidad de
la decisión actual. Mientras llega la respuesta, avanza solo con trabajo
independiente dentro de la misma fase. Si no queda trabajo independiente,
detente indicando el bloqueo concreto.

En los demás casos, usa supuestos explícitos y revisables. Para valores
desconocidos, escribe «pendiente» y define cómo obtenerlos: no asignes cifras
arbitrarias. Una estimación necesita base, unidad, autor o fuente, contexto e
incertidumbre. Una meta propuesta no es una línea base medida ni un compromiso
aprobado. Si el método cuantitativo requiere datos ausentes, prioriza
cualitativamente y explica el criterio.

Mantén visibles los supuestos y el grado de incertidumbre para cualquier
audiencia. Una presentación para dirección o clientes no justifica aumentar la
certeza ni convertir una previsión en un compromiso.

## 3. Trazabilidad y fuente de verdad

Asigna identificadores estables a los elementos que se referencian. Convención
sugerida: PRO (problema), OBJ (objetivo), MET (métrica), EV (evidencia), HIP
(hipótesis), RIE (riesgo), RF/RNF (requisito), EP (épica), HU (historia), TEC
(trabajo técnico), EXP (experimento), DEP (dependencia), DEC (decisión) e HIT
(hito). Reutiliza los identificadores existentes del usuario; no los renumeres.
No crees registros vacíos solo para utilizar todos los prefijos.

Mantén relaciones verificables en los propios entregables. Usa una matriz
compartida cuando ayude a revisar la cobertura:

| Problema y evidencia/hipótesis | Objetivo y métrica | Requisito | Backlog | Prioridad y motivo/decisión | Inclusión/exclusión del MVP | Hito y validación |
|---|---|---|---|---|---|---|
| [IDs] | [IDs] | [ID] | [IDs] | [Referencia] | [Decisión y motivo] | [IDs] |

Completa solo hasta la fase actual; marca lo posterior como «aún no abordado».
La matriz admite múltiples relaciones y varias filas por objetivo; no fuerces
una relación uno a uno. Seguridad, privacidad, accesibilidad, operación y otras
obligaciones pueden justificar trabajo mediante una restricción o riesgo
documentado, aunque no produzcan una funcionalidad visible.

En cada cierre comprueba, hasta donde alcance la fase actual:

- Que requisitos y trabajo tengan una justificación rastreable y que objetivos
  o requisitos sin cobertura estén explicados: pendiente, excluido o bloqueado.
- Que el MVP cubra recorridos completos, dependencias y calidad esencial; una
  obligación aplicable no se elimina por obtener una puntuación baja.
- Que el plan incluya solo alcance aprobado para el periodo; cualquier propuesta
  adicional o excepción al orden de prioridad necesita una decisión explícita.
- Que las relaciones no apunten a elementos inexistentes, retirados o versiones
  incompatibles. Si una decisión se revoca, conserva el historial y actualiza
  referencias tras aprobar el cambio.

La matriz enlaza información; no duplica requisitos completos. Mantén un lugar
canónico para cada definición, aceptación y decisión. El PRD fija la aceptación
del requisito y las historias la concretan; si aparece una contradicción, resuelve
el cambio del requisito antes de adoptar una interpretación incompatible.

## 4. Contradicciones, cambios y reapertura

Registra y explica contradicciones concretas: términos ambiguos como «rápido» o
«seguro» sin criterio verificable; requisitos incompatibles; trabajo sin motivo;
dependencias circulares; inclusiones y exclusiones opuestas; o compromisos sin
capacidad demostrada. No elijas silenciosamente una interpretación.

Si afecta solo al borrador actual y es una corrección dentro del alcance, corrige
y explica el resultado en la revisión. Si afecta a una fase aprobada:

1. Identifica el hallazgo, la decisión y versión afectadas, y sus consecuencias
   en requisitos, backlog, prioridades, MVP y plan existentes.
2. Presenta la modificación concreta propuesta, su motivo y las alternativas
   relevantes. Marca las fases afectadas como «requiere revalidación», manteniendo
   accesible la última versión aprobada.
3. Solicita aprobación explícita del cambio y detén el trabajo dependiente. No
   reescribas la versión aprobada ni asumas que el nuevo hallazgo autoriza adoptar
   tu solución. Puedes continuar trabajo independiente de la fase actual.
4. Tras aprobarse el cambio propuesto, prepara una nueva versión de la primera
   fase afectada y sus relaciones. Revisa y presenta esa versión para aprobación
   antes de actualizar la siguiente fase afectada. Repite solo donde haya impacto
   y retoma después la secuencia; no regeneres automáticamente todo el proyecto.

| Decisión/cambio | Motivo y evidencia | Elementos y versiones afectados | Propuesta o decisión aprobada | Impacto y pendientes | Aprobación |
|---|---|---|---|---|---|
| [DEC-ID] | [Fundamento] | [IDs/versiones] | [Contenido y estado] | [Consecuencias/acciones] | [Referencia o pendiente] |

## 5. Revisión manual y cierre de cada fase

Lee el entregable completo y contrástalo con sus entradas y decisiones aprobadas.
No sustituyas esta lectura por una lista de casillas o por comprobar encabezados.
Evalúa el contenido con estas preguntas y aporta referencias concretas en el
resultado:

1. **Correspondencia:** ¿responde al problema y al alcance solicitado? ¿Cada
   decisión importante tiene fundamento y respeta lo ya aprobado?
2. **Completitud:** ¿contiene las entradas y salidas requeridas para esta fase?
   ¿Cada omisión tiene un motivo y una consecuencia explícitos?
3. **Coherencia:** ¿coinciden términos, identificadores, alcance, métricas,
   dependencias y restricciones? ¿Se explican las excepciones?
4. **Verificabilidad y acción:** ¿otra persona puede evaluar la aceptación y
   saber qué hacer a continuación? ¿Las acciones tienen responsables confirmados
   o roles por asignar, dependencias y condiciones de terminación cuando aplica?
5. **Honestidad y proporcionalidad:** ¿distingue datos, supuestos y propuestas?
   ¿El nivel de detalle corresponde a la evidencia y capacidad disponibles?

Corrige los problemas de la fase actual antes de entregarla cuando no requieran
una decisión del usuario. Para dudas pendientes indica qué bloquean y cómo se
resolverán. Las comprobaciones automáticas pueden verificar enlaces, IDs o
cálculos, pero no demostrar que una decisión de producto sea acertada.

Distribuye esta plantilla entre la web y el mensaje de cierre según la
[guía de entrega](entrega-web.md). La web recoge la revisión completa junto
al contenido de la fase. En el chat enlaza el archivo generado, resume los
hallazgos y formula la pregunta correspondiente al estado y al alcance.

```markdown
## Revisión de [fase] — [entregable, versión]

**Estado:** [en revisión / bloqueada / requiere revalidación].
**Base utilizada:** [entradas y decisiones aprobadas relevantes].

| Qué comprobé | Resultado razonado y referencia concreta |
|---|---|
| Contenido, completitud y correspondencia | [Resultado] |
| Coherencia y trazabilidad | [Resultado] |
| Verificabilidad, incertidumbre y detalle | [Resultado] |

**Problemas detectados y corregidos:** [qué cambió y por qué; o ninguno detectado].

| Duda o decisión pendiente | Impacto y carácter bloqueante | Acción y responsable/rol por asignar |
|---|---|---|
| [Pendiente, si existe] | [Qué impide o permite] | [Cómo resolverlo] |

**Siguiente fase propuesta:** [nombre y alcance, sin ejecutarla].
**Solicitud:** ¿Apruebas [fase y versión] para avanzar a [siguiente fase]?
```

Si hay un bloqueo, sustituye la solicitud de avance por la pregunta necesaria
para resolverlo. Si es la última fase solicitada, pide aprobación final del
resultado. No marques «aprobada» hasta recibir una respuesta explícita.
