# Priorización y planificación — etapas P5 y P7

Esta referencia contiene dos etapas del [flujo general](../SKILL.md).
En P5 utiliza únicamente 4.1 y su cierre. Después de aprobar la priorización,
se define el MVP en P6 mediante 2.2 de
[alcance y requisitos](fase-2-alcance-requisitos.md). Los bloques 4.2 y 4.3
corresponden a P7, con MVP y prioridades aprobados. Aplica los
[controles comunes](controles-comunes.md); no ejecutes estas etapas juntas.

## 4.1 Priorización del backlog candidato — P5

### Entradas y decisión a tomar

Parte del backlog candidato aprobado, su PRD, objetivos y métricas, evidencias,
restricciones, dependencias y estimaciones disponibles. Para una petición parcial,
usa antecedentes equivalentes, registra sus límites y no rehagas el backlog entero.

Aclara el objetivo de la comparación, su horizonte y los límites conocidos de
capacidad o inversión. Compara elementos de granularidad y alcance compatibles:
no pongas una épica a competir con sus propias historias ni sumes beneficios
superpuestos como si fueran independientes.

Si solo hay ideas, se puede proponer una prioridad preliminar según el problema
y el valor conocidos; identifica qué necesita definición antes de seleccionar
alcance. Si ni siquiera se entiende su resultado o justificación, pide aclaración
del candidato y continúa únicamente con las comparaciones independientes.

### Actividades

1. Define qué decisión informa esta priorización: qué capacidades abordar primero,
   qué hipótesis resolver o qué alternativas considerar para un alcance concreto.
   Distingue valor de producto de aprendizaje necesario para decidir construir.
2. Identifica obligaciones, calidad esencial, dependencias y fechas externas
   confirmadas. Explica su origen y consecuencia; «obligatorio» no es una etiqueta
   para evitar justificar una preferencia.
3. Elige un método con los datos disponibles y explica su adecuación. Conserva
   el método del usuario si es utilizable; si requiere datos ausentes, presenta
   los campos pendientes y una comparación cualitativa provisional, sin fingir
   que has calculado su puntuación.
4. Compara valor esperado, respaldo, esfuerzo, riesgo y dependencias. Registra
   los motivos de inclusión en cada categoría u orden, los empates y lo que
   permanece sin comparar. Separa hipótesis de resultados demostrados.
5. Comprueba la robustez de las decisiones: si una variación plausible y
   fundamentada del esfuerzo o impacto cambia el orden, muestra esa sensibilidad.
   Si faltan rangos, describe qué dato podría cambiarlo, sin inventar escenarios
   numéricos. Explica cualquier excepción al resultado del método.
6. Presenta prioridades y condiciones para la selección del MVP. No selecciones
   todavía su alcance ni calendarices trabajo. Si una conclusión altera una
   decisión aprobada, aplica su revalidación antes de adoptarla.

### Elegir el método

| Contexto y datos | Método adecuado | Límite que hay que declarar |
|---|---|---|
| Acotar una entrega u objetivo concreto con necesidades identificadas. | MoSCoW: categorías según necesidad para ese objetivo. | Las categorías no resuelven por sí solas el orden dentro de cada grupo ni demuestran que todo quepa. |
| Comparar iniciativas con alcance, impacto, confianza y esfuerzo fundamentados y comparables. | RICE. | Es un apoyo a la decisión, no una medida exacta de valor ni un sustituto de obligaciones y dependencias. |
| Comparar alternativas con una base suficiente para distinguir impacto y esfuerzo relativos. | Matriz esfuerzo/impacto. | Las categorías también requieren evidencia o razonamiento; no se puede inferir esfuerzo bajo por una descripción corta. |
| Datos insuficientes para esos métodos o pocos candidatos. | Orden cualitativo razonado, grupos o comparación por pares. | Puede haber empates o elementos incomparables; explica qué información permitiría resolverlos. |

No apliques varios métodos por defecto ni promedies sus resultados. Si combinarlos
responde a una decisión concreta, explica qué resuelve cada uno, por ejemplo
identificar obligaciones y comparar después opciones discrecionales.

El riesgo no siempre reduce una prioridad: puede justificar validar primero una
hipótesis que condiciona trabajo valioso. Explica si se adelanta investigación o
construcción y qué decisión desbloquea. No presentes una apuesta incierta como
confirmada ni descartes una obligación solo por su coste.

### MoSCoW

Fija el objetivo y horizonte antes de clasificar:

- **Must:** sin ello el alcance considerado no entrega su valor esencial, no
  permite la validación central o incumple una obligación aplicable. Indica la
  consecuencia concreta de retirarlo y las dependencias que necesita.
- **Should:** aporta valor importante, pero existe una alternativa aceptable
  para alcanzar el objetivo; explica esa alternativa y su coste o limitación.
- **Could:** mejora opcional cuya ausencia permite cumplir el objetivo. No se
  incorpora automáticamente porque parezca sobrar capacidad.
- **Won't en este horizonte:** queda fuera de la entrega considerada; no significa
  descartado para siempre. Indica motivo y condición para reconsiderarlo.

Si todo resulta Must, revisa el objetivo, el corte o las alternativas. Si el
conjunto indispensable no cabe en la capacidad conocida, presenta el conflicto;
no lo resuelvas recategorizando una obligación o comprometiendo fechas inventadas.
En P5 las categorías informan la selección de P6; no equivalen a un MVP aprobado.

### RICE con fundamento

Calcula únicamente cuando cada factor esté definido y respaldado:

- **Reach (R):** usuarios, cuentas o eventos alcanzados en un mismo periodo.
  Define la unidad, la población y el tratamiento de solapamientos.
- **Impact (I):** contribución esperada por unidad alcanzada al resultado objetivo,
  según una escala explícita y consistente, con motivo para cada valor.
- **Confidence (C):** factor entre 0 y 1 según una convención explicada y el respaldo
  de las estimaciones. Un porcentaje se convierte a fracción para calcular.
  No equivale a una probabilidad medida de éxito.
- **Effort (E):** esfuerzo positivo para entregar el alcance comparado, con unidad
  común, fuente y límites; incluir la habilitación necesaria sin contarla dos veces.

**Puntuación = R × I × C / E.** Un dato desconocido no es cero. Un esfuerzo nulo
o negativo impide el cálculo. Si falta un factor, deja la puntuación sin calcular;
no rellenes una confianza «estándar» para producir un número.

```markdown
### Cálculo RICE — [decisión y horizonte]

**Convenciones:** [unidad/población y periodo de R, escala de I, criterio de C,
unidad y alcance de E; OBJ/MET-ID al que se refiere el impacto].

| Candidato ID | R y fuente | I y motivo | C y respaldo | E y base | Puntuación o dato faltante | Incertidumbre que podría cambiar el orden |
|---|---|---|---|---|---|---|
| [ID] | [Valor y EV/HIP-ID] | [Valor y justificación] | [Fracción y evidencia] | [Valor positivo/unidad y estimación] | [Resultado o no calculable] | [Dato/condición] |
```

Evita comparar puntuaciones de periodos, unidades o escalas incompatibles. No
uses decimales que sugieran mayor precisión que los datos. Un orden ajustado por
dependencias, riesgo u obligación se explica aparte; no cambies los factores para
hacer que la fórmula produzca la decisión preferida.

### Matriz esfuerzo/impacto y comparación cualitativa

Define qué significa alto/bajo con relación a los candidatos y al objetivo. Para
cada elemento registra fundamento y duda principal:

- Impacto alto, esfuerzo bajo: candidato a considerar pronto, sujeto a dependencias.
- Impacto alto, esfuerzo alto: evaluar la apuesta y si puede dividirse conservando valor.
- Impacto bajo, esfuerzo bajo: no desplaza trabajo de mayor valor por ser fácil.
- Impacto bajo, esfuerzo alto: normalmente se difiere; una obligación necesita
  resolución propia y no desaparece por caer en este grupo.

Si una dimensión es desconocida, déjala fuera del cuadrante y explica cómo
aclararla. En una comparación cualitativa basta justificar por qué A precede a B
y qué podría invertir la decisión; no conviertas palabras como «alto» en
puntuaciones ocultas sin base.

### Entregable de priorización

Utiliza la tabla común y añade solo el bloque del método elegido. Si hay pocas
alternativas, usa párrafos o una tabla breve conservando motivos y condiciones.

```markdown
# Priorización: [iniciativa] — [versión]

**Estado y base:** [backlog/PRD y decisiones aprobadas, versiones].
**Decisión y objetivo:** [qué se compara y OBJ/MET-ID].
**Horizonte y restricciones:** [periodo/alcance, capacidad disponible y límites
confirmados; lo desconocido].
**Método y motivo:** [elección, convenciones y límites de precisión].

## Comparación

| Candidato ID | Valor/resultado y objetivo | Evidencia o hipótesis | Esfuerzo y base | Riesgo, obligación y dependencias | Categoría/orden y justificación |
|---|---|---|---|---|---|
| [ID y alcance comparable] | [OBJ/NEC-ID] | [EV/HIP-ID y límites] | [Estimación o pendiente] | [RIE/DEP/DEC-ID y efecto] | [Motivo; o comparación pendiente] |

[Si se usa RICE, incorporar su tabla y enlazar los factores sin duplicar su base.
En MoSCoW, justificar las categorías; en esfuerzo/impacto, sus dimensiones.]

## Decisiones y condiciones para el MVP

- **Orden o grupos propuestos:** [IDs, empates e incomparables].
- **Indispensables y motivo:** [obligación, recorrido esencial o validación central].
- **Dependencias y trabajo compartido:** [condiciones de selección, sin calendarizar].
- **Excepciones al método:** [qué cambia, por qué y DEC-ID propuesto/aprobado].
- **Alternativas diferidas:** [motivo y condición para reconsiderar].
- **Sensibilidad:** [qué nueva evidencia/cambio de esfuerzo alteraría la decisión].
- **Pendientes:** [acción, responsable confirmado o rol por asignar y qué bloquean].

## Revisión y aprobación de P5

[Aplicar el cierre de los controles comunes. El MVP y el plan se abordan después;
si existen decisiones previas, conservar sus versiones y proponer cambios.]
```

### Revisión manual y condición de avance de P5

Revisa el resultado frente al objetivo, el backlog y sus fuentes:

1. Las unidades comparadas y el horizonte son compatibles. Los motivos permiten
   explicar por qué algo va antes o por qué no puede compararse.
2. Los datos cuantitativos tienen fundamento; comprueba la fórmula cuando aplique
   y distingue ausencia de dato de valor cero. No se oculta incertidumbre cambiando
   el método o la audiencia.
3. No hay obligaciones degradadas por una puntuación, dependencias ignoradas ni
   esfuerzo o valor contados dos veces. La prioridad de valor y las restricciones
   de orden están diferenciadas.
4. El resultado permite discutir un alcance mínimo sin convertir categorías o
   puntuaciones en una selección ya aprobada. Los empates tienen efecto conocido
   y acción si impiden esa selección.
5. Las excepciones y cambios respecto de decisiones previas están explicados.
   No se ha producido el MVP ni el plan dentro de P5.

Para avanzar, debe existir una base defendible para seleccionar el alcance, aunque
no haya un orden total ni puntuaciones. Un dato pendiente bloquea si puede cambiar
una decisión indispensable y no se puede aislar; presenta la aclaración necesaria.
Si se cumplen las condiciones, entrega la priorización y su revisión en la web.
Solicita aprobación final de P5 si termina el encargo o aprobación para pasar a
P6 si incluye el MVP. Detente tras la pregunta.

---

## 4.2 Roadmap y plan de hitos — parte de P7

### Propósito y entradas

Convierte prioridades y MVP aprobados en un plan que explique qué resultado se
entregará, quién lo hará, de qué depende y cómo se comprobará. P7 comprende 4.2,
4.3 y su cierre; el trabajo aquí es planificar, no ejecutar desarrollos o lanzamientos.

Recupera el alcance exacto y las exclusiones de P6, las prioridades de P5 y las
versiones del PRD/backlog. Conserva aceptación, RNF, dependencias, riesgos,
experimentos, instrumentación y condiciones pendientes de fases anteriores.
Para un plan aislado usa antecedentes equivalentes y declara sus límites.

Recoge del usuario o de fuentes disponibles lo necesario para planificar:

- Equipo, roles, disponibilidad por periodo, capacidades necesarias y compromisos
  concurrentes; distingue personas nominales de capacidad realmente disponible.
- Estimaciones y preparación del trabajo; método del equipo y datos históricos
  pertinentes si existen.
- Fechas externas confirmadas, ventanas operativas, recursos y dependencias de
  terceros; distingue una fecha deseada de un plazo obligatorio con fuente.
- Responsables de validar entregables, decidir el lanzamiento, operar el servicio
  y revisar resultados. Un rol propuesto todavía no es una asignación confirmada.

La falta de capacidad, estimaciones o responsables confirmados puede permitir un
plan condicionado. Identifica qué falta para comprometerlo, quién lo resolverá y
qué trabajo no debe comenzar mientras tanto. Si la incógnita invalida la secuencia
o el núcleo del alcance, plantea el bloqueo y su posible efecto sobre P6.

### Actividades

1. Define el resultado del plan y su horizonte. Para un producto pequeño puede
   bastar una tabla de hitos; usa una vista de roadmap si aporta orientación
   adicional y detalle cercano para la ejecución.
2. Agrupa trabajo aprobado en incrementos con salida observable. Incluye
   validaciones que desbloqueen construcción, entrega funcional y técnica,
   preparación de operación, lanzamiento y evaluación de resultados según
   corresponda. No impongas un proyecto en cascada: varias validaciones pueden
   repetirse por incremento.
3. Ordena por dependencias reales y prioridades. Distingue condiciones de inicio,
   terminación, validación y lanzamiento; identifica la cadena que condiciona
   los hitos. Planifica en paralelo solo si dependencias y recursos lo permiten.
4. Contrasta esfuerzo con capacidad disponible por equipo/rol y periodo, incluyendo
   integración, validación, operación manual y trabajo compartido. Mantén visibles
   esperas externas y cuellos de botella; no supongas que aumentar personas reduce
   proporcionalmente la duración.
5. Asigna responsabilidades, criterios de entrada/salida y evidencia esperada
   a cada hito. Relaciona cada paquete con el trabajo del backlog y el MVP.
6. Detalla la entrega próxima según 4.3, sus criterios de lanzamiento y la revisión
   de métricas de P6. Describe qué hallazgos obligarían a replantear el plan.

Si para hacer viable el plan necesitas recortar alcance, alterar prioridades,
cambiar aceptación o añadir trabajo no contemplado, presenta el impacto y revalida
las fases afectadas antes de adoptarlo. No escondas estas decisiones en una fecha,
un sprint o una tarea nueva.

### Horizonte, fechas y capacidad

Usa fechas, intervalos o etiquetas «ahora / siguiente / después» según el respaldo.
Un horizonte temporal no implica que el alcance de todos sus periodos esté aprobado.
La parte cercana contiene trabajo seleccionado; las iniciativas futuras se rotulan
como dirección o hipótesis y no se incluyen en el compromiso de la entrega actual.

Para cada fecha o duración indica su naturaleza y fundamento:

| Naturaleza | Significado y condición |
|---|---|
| Restricción externa | Fecha límite confirmada y fuente; no demuestra que el equipo pueda cumplirla. |
| Previsión | Estimación de calendario con base, dependencias, supuestos e incertidumbre explícitos. |
| Compromiso | Fecha y alcance aceptados explícitamente por quienes pueden comprometer los recursos; conserva la referencia. |
| Pendiente | No hay base suficiente; indica el dato y la acción necesarios para concretar. |

No conviertas puntos en días, mezcles escalas de equipos ni sumes esfuerzo como
si fuera tiempo de calendario. Si usas intervalos, explica su base; no atribuyas una
probabilidad a un rango sin datos que la sostengan. Los márgenes para incertidumbre
necesitan justificación, no un porcentaje estándar añadido a cualquier proyecto.

Cuando no quepa el trabajo seleccionado o una fecha fija resulte inviable,
presenta el conflicto con datos conocidos y opciones para decidir. Hasta resolverlo,
mantén la previsión condicionada; no ajustes estimaciones para encajar el calendario.
La incertidumbre se muestra también en la versión dirigida a negocio o clientes.

### Plantilla de plan de ejecución

Usa una fuente de verdad por hito, dependencia y decisión. Las vistas de roadmap y
entrega próxima enlazan esos elementos; no mantienen calendarios independientes.

```markdown
# Plan de ejecución: [iniciativa] — [versión]

**Estado y base:** [MVP, prioridades, PRD y backlog; versiones aprobadas].
**Resultado y alcance comprometible:** [OBJ/REC-ID, trabajo incluido y exclusiones
según P6; distinguir propuesta de compromiso confirmado].
**Horizonte y detalle elegido:** [hitos solamente / roadmap y detalle cercano;
método del equipo y motivo].
**Condiciones heredadas:** [DEP/RIE/EXP/PRE-ID; qué impiden y cuándo deben resolverse].

## Capacidad y restricciones

| Equipo/rol | Periodo o disponibilidad conocida | Capacidad y unidad/base | Compromisos concurrentes y límites | Confirmado o pendiente de validar |
|---|---|---|---|---|
| [Equipo/rol] | [Fuente o pendiente] | [Dato con fundamento o por determinar] | [Trabajo compartido/otras obligaciones] | [Referencia y acción] |

**Fechas externas:** [fecha, fuente, consecuencia y evaluación de viabilidad].
**Base de estimaciones:** [referencias, unidad, incertidumbre y alcance del esfuerzo].
**Conflictos de recursos:** [qué impiden y opciones pendientes de decisión].

## Roadmap y hitos

| Etapa/incremento e HIT-ID | Resultado y trabajo incluido | Dependencias y entrada | Entregable y criterio de salida | Responsable / validador | Calendario y fundamento |
|---|---|---|---|---|---|
| [Nombre e ID] | [OBJ-ID y HU/TEC/EXP-ID o subconjunto exacto] | [DEP/HIT-ID y condición] | [Salida observable, RF/RNF-CA o evidencia requerida] | [Rol confirmado/propuesto] | [Restricción/previsión/compromiso/pendiente; base] |

**Trabajo paralelo y límites:** [qué puede coincidir y qué recurso/condición lo limita].
**Más adelante, si aplica:** [dirección e hipótesis; sin incluirlas en el alcance actual].

## Responsabilidades y decisiones

| Entregable o decisión | Responsable de realizar/preparar | Quién valida o decide | Estado de asignación | Dependencia/acción pendiente |
|---|---|---|---|---|
| [HIT-ID o decisión de lanzamiento/evaluación] | [Rol propuesto o persona/rol confirmado] | [Rol y autoridad conocida/propuesta] | [Confirmada/por asignar] | [Qué falta y qué bloquea] |

[Un mismo rol puede cubrir varias funciones en un equipo pequeño. Ampliar a una
matriz de responsabilidades solo si ayuda a resolver coordinación real.]

## Entrega próxima y lanzamiento

[Aplicar 4.3: seleccionar la variante pertinente, criterios de lanzamiento,
condiciones para detener/recuperar cuando apliquen y revisión de resultados.]

## Riesgos, seguimiento y cambios

| RIE/DEP/PRE-ID | Señal o condición que exige actuar | Efecto sobre hito/alcance | Acción y responsable/rol | Próxima revisión o condición de resolución |
|---|---|---|---|---|
| [ID] | [Hecho observable] | [HIT-ID y efecto] | [Acción concreta] | [Fecha con base o evento] |

**Reglas de actualización:** [cuándo revisar el plan: nueva evidencia, cambio de
capacidad, dependencia incumplida o validación fallida; DEC-ID y revalidación
cuando afecte a decisiones aprobadas].
**Revisión y aprobación de P7:** [plantilla de cierre de los controles comunes].
```

Un hito como «desarrollo terminado» necesita definir qué se entrega y cómo se
comprueba. Conserva el detalle de aceptación en el PRD/backlog y enlázalo. No
marques un hito cumplido por tener su documentación redactada.

## 4.3 Entrega próxima, validación y lanzamiento — parte de P7

### Preparar la entrega próxima

Incluye únicamente trabajo del alcance aprobado. Refina el incremento próximo
hasta que tenga resultado, aceptación, RNF aplicables y dependencias suficientes
para ejecutarse; conserva el estado de preparación definido en el backlog.
No declares listo trabajo con una condición de inicio pendiente.

Completar detalles compatibles con lo aprobado es refinamiento. Cambiar
comportamientos, restricciones o alcance requiere revalidación; preserva las
versiones y no uses el planning como aprobación implícita del cambio.

Elige la variante que use el equipo. No impongas Scrum, Kanban o sprints por
defecto. En todos los casos deben quedar claros objetivo, alcance, capacidad,
dependencias y validación; no hace falta duplicarlos si ya figuran en el plan.

### Variante por hitos, sin calendario suficiente

Cuando no haya base para sprints o fechas, describe el siguiente incremento:

```markdown
### Entrega próxima: [HIT-ID y resultado]

**Alcance:** [HU/TEC/EXP-ID y límites incluidos].
**Condiciones para iniciar:** [preparación, recursos y DEP-ID; estado real].
**Orden y trabajo que puede coincidir:** [dependencias y límites conocidos].
**Validación y salida:** [criterios RF/RNF, EXP o HIT-ID y evidencia esperada].
**Responsables:** [realización y validación; confirmados o roles por asignar].
**Calendario:** pendiente de [datos concretos y acción para obtenerlos].
```

### Variante Scrum

Usa el horizonte cercano y la duración del sprint del equipo si se conocen.
La selección es una propuesta basada en capacidad disponible, preparación y
objetivo; no prometas fechas o alcance en nombre del equipo.

```markdown
### Sprint propuesto: [identificador] — [periodo fundamentado o pendiente]

**Objetivo:** [resultado y HIT-ID que contribuye a alcanzar].
**Capacidad:** [dato del equipo, unidad/base y disponibilidad; o pendiente].
**Acuerdo de terminado:** [referencia vigente; propuesta si no está acordado].

| Trabajo incluido | Contribución al objetivo | Preparación y dependencias | Estimación y base | Validación |
|---|---|---|---|---|
| [HU/TEC/EXP-ID] | [Resultado] | [Estado y condiciones] | [Unidad y referencia] | [Aceptación/evidencia] |

**Ajuste a capacidad:** [resultado del contraste, incertidumbre y conflicto si existe].
**Estado de la selección:** [propuesta / aceptada con referencia; nunca aceptación inventada].
```

No rellenes todos los sprints futuros con el mismo detalle. Si falta capacidad
o estimación necesaria para evaluar el ajuste, presenta el incremento condicionado
y la acción para concretarlo; no cierres una carga ficticia de sprint.

### Variante Kanban

Usa el flujo y las políticas del equipo. Conserva las dependencias de entrada y
la capacidad para revisar, validar y operar, no solo para desarrollar.

```markdown
### Cola de la entrega: [resultado e HIT-ID]

**Flujo y límites de trabajo en curso (WIP):** [política y fuente; o propuesta
pendiente, sin inventar un límite].
**Condición de entrada/salida:** [preparación y acuerdo de terminado aplicables].

| Orden de entrada propuesto | Trabajo | Dependencias y condición de entrada | Resultado y validación |
|---|---|---|---|
| [Orden o grupo permitido por dependencias] | [HU/TEC/EXP-ID] | [Condición y estado] | [Criterios y evidencia] |

**Previsión de entrega:** [base histórica pertinente, hipótesis y límites; o
sin fecha estimable y datos necesarios].
```

Si hay datos de flujo, explica periodo, comparabilidad y efecto del trabajo en
curso antes de inferir una previsión. Sin histórico pertinente, no asignes
throughput, tiempos de ciclo ni porcentajes de confianza por defecto.

### Criterios de lanzamiento y operación

Planifica cómo se decidirá lanzar la versión al segmento de P6. Define los
criterios antes de esa decisión, usando aceptación, RNF, dependencias y evaluación
del MVP ya acordados. No añadas una certificación o un umbral genérico por plantilla.

```markdown
## Preparación y decisión de lanzamiento — [versión/alcance]

**Ámbito:** [entrega, segmento, entorno y condiciones de exposición].
**Quién prepara / quién decide:** [roles y autoridad confirmada o por aclarar].

| Condición y origen | Evidencia requerida y método | Responsable de comprobar | Estado/evidencia disponible | Si no se cumple |
|---|---|---|---|---|
| Aceptación del alcance [RF/HU-CA] | [Recorridos y casos relevantes comprobados; resultado] | [Rol] | [No evaluada/cumple/no cumple; evidencia real] | [Bloqueo/acción] |
| Calidad esencial [RNF/RIE-ID] | [Verificación aplicable de seguridad, privacidad, accesibilidad, rendimiento, integridad u operación] | [Rol] | [Estado o no aplica con motivo] | [Consecuencia] |
| Integraciones, datos y dependencias [DEP-ID] | [Condición satisfecha en el entorno pertinente; límites de pruebas simuladas] | [Rol] | [Estado y referencia] | [Consecuencia] |
| Medición del MVP [MET/TEC/EXP-ID] | [Reglas previas definidas, captura y calidad de datos comprobadas] | [Rol] | [Estado y referencia] | [Qué impide evaluar] |
| Operación y recuperación [TEC/RNF-ID] | [Soporte y operación preparados; mecanismo de detención/recuperación cuando aplique] | [Rol] | [Estado y referencia] | [Consecuencia] |

**Incidencias y condiciones pendientes:** [impacto, responsable y decisión
necesaria; no rotular una obligación incumplida como satisfecha].
**Decisión de lanzamiento:** [pendiente; o DEC-ID con alcance, versión y evidencia
de la decisión real, si ya existe].
```

Al crear el plan, la evidencia de ejecución normalmente está pendiente: describe
cómo obtenerla sin inventar pruebas superadas. La aprobación de P7 acepta el plan,
no certifica que esas condiciones se hayan cumplido ni autoriza desplegar.

Si una condición esencial no se cumple, el plan debe indicar que bloquea el
lanzamiento de ese alcance. Las desviaciones no esenciales requieren la decisión
y justificación aplicables; no uses «riesgo aceptado» como sustituto de una
obligación. Si resolverlas cambia lo aprobado, activa la revalidación.

Cuando proceda, concreta en el plan:

- Despliegue o exposición inicial: segmento, entorno y paso a la siguiente
  exposición, con criterios; sin inventar porcentajes o volumen.
- Datos e integraciones: cambios, migraciones y comprobaciones necesarias.
- Operación: rol de soporte, atención de incidencias y capacidad para el trabajo
  manual de P6; documentación o formación necesaria según el contexto.
- Detención y recuperación: señal que exige actuar, quién decide y qué mecanismo
  restaura el servicio o contiene el impacto. Identifica límites si hay cambios
  irreversibles en datos; no prometas que revertir código recupera todo.
- Coordinación necesaria: quién debe preparar comunicaciones y cuándo, si aplica;
  el plan no envía mensajes ni contacta terceros.

### Evaluación tras la entrega

Incluye un hito para revisar el resultado de P6, aunque el horizonte del plan sea
corto. Define quién recoge los datos, quién interpreta y decide, la ventana o
condición de revisión y las reglas de éxito, fracaso e inconclusión por referencia.

Si falta la línea base o una regla crítica de evaluación, sitúa su resolución
antes de la medición decisoria y del lanzamiento de esa validación, según P6.
Un fallo de instrumentación o datos insuficientes no se convierten en éxito por
haber completado el alcance funcional.

Planifica las acciones propuestas ante cada resultado: mantener, investigar,
revisar alcance o plantear una ampliación. El resultado observado no autoriza
automáticamente nuevo trabajo ni altera decisiones aprobadas.

## Revisión manual y cierre de P7

Lee el plan completo junto a las versiones aprobadas. Comprueba con contenido
concreto, no solo con la presencia de tablas:

1. **Alcance y trazabilidad:** cada hito enlaza trabajo seleccionado o validaciones
   justificadas, y cada elemento necesario del MVP tiene ubicación o pendiente
   explicado. Lo excluido no reaparece como tarea o compromiso futuro.
2. **Secuencia:** recorre las dependencias hasta el resultado de valor; no hay
   ciclos ocultos ni paralelismo incompatible con recursos. Las condiciones de
   inicio pendientes están visibles y bloquean el trabajo correspondiente; no se
   presenta ese trabajo como listo. El orden respeta P5 o una excepción revalidada.
3. **Viabilidad:** contrasta al menos el incremento próximo con capacidad y
   esfuerzo fundamentados. Distingue restricciones, previsiones, compromisos y
   datos pendientes; considera esperas, operación y validación. Sin base suficiente,
   comprueba que el plan indique cómo obtenerla y qué compromisos quedan pendientes.
4. **Responsabilidad y comprobación:** cada salida, bloqueo y decisión tiene rol
   responsable y confirmación o acción de asignación. Los criterios permiten
   verificar hitos y decidir el lanzamiento con evidencia.
5. **Aprendizaje y cambios:** las condiciones heredadas de P6 permanecen, la
   medición precede a la decisión sobre resultados y las señales de revisión
   tienen una acción. Los cambios que afecten fases aprobadas se han revalidado.

Presenta el plan y el resultado de la revisión, con problemas corregidos, decisiones
pendientes y límites. Puede aprobarse un plan condicionado si permite coordinar
el siguiente trabajo sin asumir resueltos sus bloqueos; explica qué no puede
iniciarse, comprometerse o lanzarse todavía. Si no es posible proponer una secuencia
coherente, solicita la información o decisión que lo impide.

Entrega la web acumulativa e indica los próximos pasos descritos en el plan.
Solicita aprobación final de P7 y detente. Cuando la recibas, registra la
aprobación, regenera la web y comparte el enlace final. El encargo termina
con la entrega del plan.
