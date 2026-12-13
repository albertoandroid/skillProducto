# Alcance y requisitos — PRD (P3) y MVP (P6)

Esta referencia contiene dos etapas del [flujo general](../SKILL.md).
En P3 utiliza únicamente 2.1 y su cierre. El bloque 2.2 corresponde a P6:
se utiliza después de aprobar el backlog candidato y la priorización, no al
terminar el PRD. Aplica los [controles comunes](controles-comunes.md) y sus
registros de evidencias, decisiones, pendientes y trazabilidad.

## 2.1 Documento de Requisitos de Producto — P3

### Propósito, entradas y límites

El PRD alinea a negocio, diseño e ingeniería sobre el problema, los resultados,
el comportamiento esperado y las restricciones de una iniciativa. Define alcance
candidato con suficiente precisión para derivar y comparar trabajo; no pretende
especificar todo el futuro del producto ni comprometer el MVP, fechas o arquitectura.

Parte de la visión y el descubrimiento aprobados, o de antecedentes equivalentes
cuando se solicite un PRD aislado. Recupera PRO/OBJ/MET, necesidades, hallazgos,
hipótesis, restricciones y decisiones existentes, conservando IDs y versiones.

Aclara solo lo crítico para la decisión actual:

- ¿Qué problema y resultado cubre esta iniciativa y para qué actores?
- ¿Qué recorridos debe permitir y qué reglas de negocio condicionan su resultado?
- ¿Qué datos, permisos, sistemas o equipos externos intervienen?
- ¿Qué límites y exclusiones están acordados? ¿Qué hipótesis condicionan construir?

Si el descubrimiento dejó una validación bloqueante, conserva esa condición.
No conviertas la aprobación de un PRD en evidencia de factibilidad o demanda.
Una incógnita aislable puede mantenerse con acción y momento límite de resolución;
si impide definir el comportamiento central, detén la parte dependiente.

### Actividades

1. Delimita contexto, objetivos, alcance candidato y exclusiones. Explica cualquier
   tensión entre actores u objetivos y refiere la decisión necesaria.
2. Describe los recorridos de extremo a extremo: actor, disparador, condiciones
   previas, pasos, resultado, errores y recuperación relevantes. Distingue el
   recorrido propuesto del proceso actual documentado en descubrimiento.
3. Deriva requisitos funcionales (RF) y no funcionales (RNF) a partir de necesidades,
   objetivos o restricciones justificadas. Asigna un ID y aceptación verificable
   a cada requisito. Una idea sin vínculo queda como propuesta pendiente de
   justificación, no como requisito aprobado.
4. Evalúa las dimensiones de calidad e integraciones de la tabla siguiente.
   Convierte las necesidades aplicables en RF/RNF verificables, evitando duplicar
   un mismo requisito por aparecer en varias dimensiones.
5. Relaciona métricas de éxito con observaciones y fuentes previstas. Reutiliza su
   definición canónica; identifica instrumentación necesaria como requisito cuando
   haya que construirla, sin incorporar datos personales innecesarios.
6. Registra dependencias, hipótesis, riesgos y preguntas abiertas; comprueba su
   impacto en alcance y aceptación. Revisa manualmente el PRD antes de presentarlo.

### Calidad e integraciones según contexto

Evalúa cada dimensión brevemente como «aplica», «no aplica: motivo» o «por aclarar:
acción e impacto». Amplía solo las aplicables. No asignes estándares, versiones,
obligaciones legales ni umbrales por defecto; confirma lo exigido y verifica las
fuentes pertinentes cuando sea necesario.

| Dimensión | Qué concretar si aplica | Cómo hacer verificable el requisito |
|---|---|---|
| Seguridad | Roles, acceso a datos/acciones, aislamiento entre usuarios o entidades, operaciones sensibles y auditoría necesaria. | Actor y recurso, permiso permitido/denegado, resultado y evidencia observable; incluir intentos sin autorización relevantes. |
| Privacidad y datos | Finalidad, datos mínimos, acceso, conservación, eliminación y terceros receptores; origen de obligaciones o políticas aplicables. | Operación, conjunto de datos, condición/plazo fundamentado, estado esperado y comprobación; distinguir decisión pendiente de obligación confirmada. |
| Accesibilidad | Usuarios y contextos de acceso, tareas críticas, interacción, lectura y tecnología de apoyo pertinente; estándar/nivel solo si está acordado o fundamentado. | Tarea y entorno de evaluación, criterio de éxito y método de comprobación; evitar «ser accesible» como único criterio. |
| Rendimiento y capacidad | Operación medida, población/carga, volumen, entorno y límites relevantes. | Métrica, carga y umbral con base, ventana de medida y procedimiento; si faltan, indicar cómo obtenerlos y qué bloquean. |
| Fiabilidad y operación | Fallos, recuperación, integridad, continuidad, soporte y observabilidad según el servicio. | Escenario de fallo, estado esperado, recuperación y evidencia; objetivos numéricos solo con fundamento. |
| Integraciones y compatibilidad | Sistemas, dirección de intercambio, contratos/versiones conocidos, datos, permisos, errores y disponibilidad externa. | Ejemplos o contratos disponibles, comportamiento ante respuesta normal, rechazo o indisponibilidad; validación con el sistema real o límites explícitos de una simulación. |

La clasificación RF/RNF sirve para organizar, no para perder obligaciones:
el control de acceso puede requerir comportamiento funcional y calidad transversal.
Una integración obligatoria no verificada necesita una dependencia y, si procede,
una validación técnica; no inventes endpoints, proveedores o contratos.

### Plantilla de PRD

En iniciativas pequeñas, reúne fichas breves en tablas; conserva origen, conducta
esperada, aceptación y pendientes. Las secciones sin aplicación llevan motivo.

```markdown
# PRD: [producto/iniciativa] — [versión]

**Estado y base:** [visión y descubrimiento/antecedentes, versiones y decisiones].
**Resumen y contexto:** [problema, usuarios, alternativa actual y por qué ahora].
**Glosario mínimo:** [solo términos cuya ambigüedad cambie el comportamiento].

## Objetivos, métricas y alcance

| OBJ-ID y PRO/NEC-ID | Resultado esperado | MET-ID y fuente de definición | Cómo se observará | Condición o pendiente |
|---|---|---|---|---|
| [Referencias] | [Resultado de usuario/negocio] | [Métrica existente] | [Fuente disponible o instrumentación propuesta] | [Acción y efecto] |

**Alcance candidato:** [capacidades/recorridos de esta iniciativa].
**Exclusiones y motivo:** [qué no cubre; distinguir exclusión acordada de propuesta].
**Restricciones:** [fuente o DEC-ID, carácter obligatorio/preferencia y efecto].
**Incertidumbres heredadas:** [HIP/RIE-ID y condiciones conservadas].

## Recorridos propuestos

### REC-[ID]: [tarea y resultado]

- **Actor, necesidad y objetivo:** [segmento/rol, NEC/PRO/OBJ-ID].
- **Inicio y condiciones previas:** [disparador, datos y permisos necesarios].
- **Flujo principal:** [pasos desde el inicio hasta el resultado].
- **Alternativas, errores y recuperación:** [casos relevantes y resultado esperado].
- **Fin observable:** [qué ha conseguido el actor y estado final de datos/sistema].
- **Requisitos relacionados:** [RF/RNF-ID; incluir los transversales aplicables].
- **Preguntas pendientes:** [qué impiden y cómo resolverlas].

## Requisitos funcionales

[Una ficha por RF; se puede agrupar en tabla si conserva los campos.]

### RF-[ID]: [capacidad]

- **Origen y motivo:** [NEC/PRO/OBJ-ID y EV/HIP-ID, o restricción/RIE/DEC-ID].
- **Recorrido y actor:** [REC-ID/rol, o capacidad transversal justificada].
- **Comportamiento requerido:** [condición, acción del usuario/sistema y resultado].
- **Reglas y límites:** [permisos, datos válidos, excepciones, exclusiones pertinentes].
- **Aceptación:** [criterios identificados como RF-ID-CA1, CA2...; condición,
  resultado observable y método de comprobación].
- **Dependencias y RNF aplicables:** [DEP/RNF-ID].
- **Estado de definición:** [especificado / condicionado / pendiente de aclaración].
- **Pendiente y efecto:** [acción y responsable/rol por asignar; qué no puede
  decidirse o construirse hasta resolverlo].

## Requisitos no funcionales y transversales

**Evaluación de aplicabilidad:** [dimensiones de calidad e integraciones:
aplica con RF/RNF-ID, no aplica con motivo o por aclarar con acción].

### RNF-[ID]: [propiedad o restricción]

- **Origen y motivo:** [OBJ/RIE/DEC-ID, evidencia o política/restricción identificada].
- **Ámbito:** [recorridos, operaciones, datos, usuarios o integraciones afectados].
- **Condición exigida:** [propiedad/medida, entorno y límites; umbral fundamentado
  si procede, o pendiente explícito].
- **Aceptación:** [RNF-ID-CA1...; escenario o procedimiento, resultado y evidencia].
- **Dependencias y estado de definición:** [DEP-ID; especificado/condicionado/
  pendiente; acción, responsable/rol y qué bloquea].

## Integraciones y dependencias

[Por integración aplicable: sistema y propósito; RF/RNF-ID; dirección y datos
intercambiados; contrato/fuente disponible y versión conocida; permisos,
comportamiento ante fallos y método de validación. Marcar lo desconocido.]

| DEP-ID | Necesario para RF/RNF/REC-ID | Condición que debe cumplirse y evidencia esperada | Responsable/proveedor confirmado o rol por asignar | Estado, riesgo y acción |
|---|---|---|---|---|
| [ID] | [Referencias] | [Qué habilita y cuándo debe estar disponible] | [Fuente de responsabilidad] | [Conocido/pendiente; impacto y resolución] |

## Preguntas, riesgos y decisiones

[Enlazar el registro común de HIP/RIE/DEC y pendientes; no duplicar definiciones.]

| Pregunta ID | Elementos afectados | Qué bloquea y momento límite | Acción y responsable/rol | Resolución o estado |
|---|---|---|---|---|
| [PRE-ID] | [IDs] | [Aclaración/estimación/construcción/lanzamiento] | [Cómo resolver] | [Pendiente o DEC-ID] |

## Cobertura y revisión de P3

[Comprobar OBJ/NEC → REC/RF/RNF y justificar vacíos. En el recorrido completo,
el backlog y el MVP aún no se han abordado; si ya existen, referenciar sus
versiones y los impactos propuestos. Aplicar el cierre de los controles comunes.]
```

REC y PRE son IDs locales sugeridos para recorridos y preguntas. Reutiliza los
existentes. El estado «especificado» describe la definición del requisito; no
significa «aprobado», «construido» ni «incluido en MVP».

### Aceptación y coherencia

- Escribe condiciones que permitan decidir si el requisito se cumple. BDD
  (Dado/Cuando/Entonces) sirve para comportamientos; una medición o inspección
  con condiciones explícitas puede ser mejor para un RNF.
- Evita «rápido», «intuitivo» o «seguro» sin criterio observable. Propón cómo
  concretarlos; no inventes umbrales para cerrar el documento.
- Distingue aceptación del requisito, métricas de éxito del producto y condiciones
  para lanzar. Cumplir una funcionalidad no demuestra adopción o éxito de negocio.
- Comprueba el recorrido completo, no solo pantallas: autorización, estado de datos,
  resultados de integraciones y recuperación cuando sean relevantes.
- Si hay dos interpretaciones válidas de una regla, expón la diferencia y su
  consecuencia. Resuelve dentro del borrador lo rutinario; un cambio de una
  decisión aprobada requiere revalidación según los controles comunes.

### Revisión manual y condición de avance de P3

Lee el PRD frente a visión y descubrimiento. Sigue un recorrido principal y
un fallo relevante, revisando qué requisitos definen sus resultados. Comprueba:

- Objetivos, usuarios, alcance y restricciones coinciden con las bases aprobadas;
  cada requisito tiene justificación y los objetivos sin cobertura están explicados.
- Los requisitos definidos tienen aceptación verificable y ámbitos claros.
  Los condicionados no se presentan como trabajo listo para construir.
- Las dimensiones aplicables de calidad y las integraciones tienen RF/RNF,
  condiciones de verificación y dependencias; las omisiones tienen motivo.
- Métricas y fuentes conservan sus definiciones; la instrumentación necesaria
  está identificada. Dependencias y preguntas tienen impacto y acción.
- No se ha decidido un nuevo MVP ni producido un nuevo backlog dentro de P3.
  Si ya existen materiales aprobados, se conservan sus versiones y se explican
  los impactos. Los conflictos siguen el protocolo de cambios.

Si queda un bloqueo que impide derivar el comportamiento central, presenta la
pregunta necesaria antes de avanzar. Se puede proponer un PRD con candidatos
condicionados si el límite está explícito y permite comparar trabajo sin asumir
resuelta la incógnita. Entrega el PRD y su revisión en la web. Si el encargo
termina aquí, pide aprobación final de P3. Si incluye el backlog candidato,
solicita aprobación de P3 para pasar a P4. Detente tras la pregunta.

---

## 2.2 Definición del MVP — P6

### Propósito y entradas

Define el alcance mínimo que entregue un resultado útil a un segmento concreto y
permita evaluar las hipótesis principales. Parte de prioridades aprobadas,
PRD/backlog, recorridos, aceptación, métricas, hipótesis y restricciones conocidas.
Reutiliza sus IDs y versiones; si se pide solo un MVP, comprueba antecedentes
equivalentes y declara las decisiones que faltan.

El MVP no es necesariamente un producto automatizado ni una versión para todos
los usuarios. Puede incluir operación manual si entrega valor real, se sostiene
en el contexto acordado y permite aprender sin invalidar la observación.
Una prueba que solo estudia una hipótesis sin entregar ese valor puede ser un
experimento previo; no la presentes automáticamente como MVP.

Aclara lo crítico para seleccionar:

- ¿Qué usuario, situación y resultado debe atender esta primera entrega?
- ¿Qué hipótesis decide la siguiente inversión y qué señal permite evaluarla?
- ¿Qué recorrido completo y calidad esencial necesita ese resultado?
- ¿Qué capacidad, recursos, restricciones y dependencias condicionan el alcance?

### Actividades

1. Fija segmento, resultado e hipótesis principales a partir de P1–P5. Conserva
   evidencias y condiciones pendientes; no reformules una hipótesis aprobada
   solo para que el alcance parezca suficiente.
2. Recorre el flujo de extremo a extremo y selecciona las capacidades necesarias
   para completarlo, incluidos permisos, errores relevantes, datos e integraciones.
   Usa las prioridades de P5 y explica la función de cada inclusión.
3. Evalúa cada elemento candidato: ¿su ausencia impide entregar valor, aprender,
   cumplir una obligación o completar una dependencia indispensable? Aplica esta
   pregunta como análisis; consulta al usuario cuando la respuesta requiera una
   decisión, sin obligarle a responder una pregunta por cada funcionalidad.
4. Reduce o simplifica donde sea posible, conservando el resultado y la calidad
   esencial. No incluyas toda una épica si basta una parte; especifica sus
   historias/criterios incluidos y las exclusiones para evitar alcance implícito.
5. Comprueba dependencias y factibilidad del conjunto. Incluye trabajo técnico,
   instrumentación, operación y validaciones necesarias. Usa esfuerzo y capacidad
   conocidos sin duplicar tareas compartidas. Si no hay base para afirmar que
   cabe, expresa el límite; no produzcas un compromiso de fechas.
6. Define cómo se evaluará valor y aprendizaje: población, métricas, fuentes,
   reglas de éxito, evidencia contraria, inconclusión y acción consecuente.
   Separa estas reglas de la aceptación funcional y de la autorización de lanzamiento.
7. Revisa la selección, sus exclusiones y tensiones con P5. Si se necesita cambiar
   prioridades, PRD, backlog o hipótesis aprobadas, presenta el impacto y revalida
   antes de adoptar el cambio. No calendarices la ejecución dentro de P6.

### Selección y exclusiones

La decisión de P6 se aplica a un alcance y una versión concretos. Un elemento
«Must» para el mismo objetivo y horizonte no puede desaparecer silenciosamente,
ni uno «Won't» entrar sin revalidar la decisión. Un «Should» o «Could» no entra por
defecto. Si cambia el segmento u objetivo para reducir el alcance, comprueba qué
decisiones anteriores necesitan revisión.

Cierra las dependencias de la selección: si A necesita B, incluye B, demuestra que
ya está disponible o adopta una alternativa aprobada. Una dependencia externa
pendiente no se convierte en capacidad disponible por escribirla en la tabla.

Si al recorrer el MVP aparece instrumentación, operación u otra capacidad
indispensable sin cobertura en el PRD/backlog, registra el vacío y propone su
incorporación mediante revalidación. No inventes IDs de trabajo aprobado ni lo
incorpores silenciosamente al alcance.

Mantén los RF/RNF aplicables, incluida seguridad, privacidad, accesibilidad,
integridad, operación y medición según el contexto. Una entrega limitada puede
necesitar umbrales o volúmenes diferentes, pero el cambio de un requisito aprobado
se propone con fundamento y revalidación; no se rebaja automáticamente por ser MVP.

Si el conjunto mínimo excede recursos conocidos, presenta alternativas concretas:
reducir segmento o recorrido, cambiar una solución candidata, obtener capacidad o
validar antes. No elimines una condición esencial ni declares viable el alcance
solo por llamarlo «mínimo». Si el usuario mantiene una funcionalidad adicional,
registra su decisión y el coste/tensión conocidos, sin fingir que es indispensable.

### Plantilla de alcance del MVP

```markdown
# MVP: [producto/iniciativa] — [versión]

**Estado y base:** [prioridades, PRD, backlog, visión y descubrimiento; versiones].
**Segmento y contexto:** [quién lo utilizará y en qué situación].
**Resultado mínimo de valor:** [qué podrá completar y por qué importa; PRO/OBJ/NEC-ID].
**Hipótesis principales:** [HIP-ID y EXP-ID existente si procede; respaldo actual].
**Límites de la entrega:** [ámbito, usuarios/volumen si se conoce y fundamento].

## Recorrido y alcance seleccionado

**Recorrido completo:** [REC-ID; inicio, resultado y variantes esenciales.
Referenciar el PRD; explicar cualquier recorte propuesto].

| RF/RNF y trabajo del backlog | Decisión | Parte/criterios cubiertos o excluidos | Función en el MVP | Relación con P5 y fundamento |
|---|---|---|---|---|
| [IDs y versión] | [Incluido / excluido / por decidir] | [Alcance concreto] | [Valor/aprendizaje/obligación/dependencia] | [Prioridad, EV/HIP/DEC-ID y motivo] |

**Exclusiones y reconsideración:** [motivo de cada exclusión relevante y señal
que permitiría retomarla; «más adelante» no equivale a un compromiso].
**Decisiones abiertas de alcance:** [efecto y acción; no presentar el alcance
como cerrado si afectan a su núcleo].

## Dependencias, calidad y viabilidad

| Elemento necesario | Cobertura/estado | Evidencia o condición pendiente | Responsable/rol y acción | Qué bloquea |
|---|---|---|---|---|
| [DEP/RNF/TEC/EXP-ID] | [Incluido/disponible con respaldo/alternativa propuesta/pendiente] | [Fuente o condición] | [Confirmado o por asignar] | [Selección/construcción/validación/lanzamiento] |

**Capacidad y esfuerzo:** [base disponible, trabajo compartido y límites de
comparación; viabilidad respaldada o condicionada, sin fechas inventadas].
**Operación mínima:** [quién sostiene el servicio, con qué recursos/condiciones;
confirmado o propuesta pendiente].

## Simplificaciones manuales o simuladas

| Simplificación | Valor que conserva y requisitos afectados | Efecto sobre aprendizaje y límites | Operación/coste con base | Condición para sustituirla |
|---|---|---|---|---|
| [Acción manual/simulación, si aplica] | [RF/RNF/REC-ID] | [Qué permite concluir y qué no] | [Rol, capacidad conocida o pendiente] | [Señal o restricción] |

**Expectativas de participantes:** [qué se comunica sobre el servicio y sus
limitaciones cuando afecte a su participación o a la validez de la observación].

## Evaluación del MVP

[Aplicar la ficha de evaluación siguiente y referenciar métricas/experimentos
existentes sin duplicar sus definiciones.]

## Decisiones y revisión de P6

**Tensiones y cambios necesarios:** [DEC-ID; impacto en fases aprobadas].
**Pendientes:** [qué bloquean, cómo resolverlos y responsable/rol].
**Entrada para P7:** [alcance de esta versión, dependencias, validaciones y
condiciones a incorporar al plan; sin elaborar el plan todavía].
**Revisión y aprobación:** [plantilla de cierre de los controles comunes].
```

La tabla cubre los candidatos relevantes y explicita dónde queda el resto del
backlog; no es necesario listar todas las iniciativas lejanas. Una fila marcada
«incluido» indica selección propuesta hasta aprobar P6, no implementación ni
lanzamiento autorizado. Si una épica entra parcialmente, sus hijos no se incluyen
de forma automática.

### Ficha de evaluación del MVP

```markdown
### Evaluación: [HIP-ID y resultado OBJ-ID]

- **Pregunta y decisión:** [qué se quiere aprender y qué inversión/cambio depende de ello].
- **Población y contexto:** [segmento, selección, volumen/muestra y fundamento si
  se conoce; sesgos de captación o limitaciones de representatividad].
- **Métrica o señal:** [MET-ID, definición y fuente canónicas; indicador de
  valor y señal de validación cuando no sean la misma].
- **Referencia de comparación:** [línea base/alternativa disponible con EV-ID;
  o cómo obtenerla; indicar si no es necesaria y por qué].
- **Obtención y calidad de datos:** [instrumentación RF/TEC-ID o proceso manual,
  fuente, rol responsable y cómo comprobar que la medición funciona].
- **Ventana y suficiencia:** [cuándo se evalúa y qué exposición/datos permiten
  interpretar el resultado; valor fundamentado o acción para determinarlo].
- **Reglas previas y consecuencias:**

| Resultado | Condición observable y fundamento | Decisión o siguiente acción propuesta |
|---|---|---|
| Éxito/apoyo | [Umbral o patrón justificado de valor y aprendizaje] | [Continuar/ampliar u otra propuesta, sujeta a aprobación] |
| Fracaso/evidencia contraria | [Condición que contradice la hipótesis o no entrega el valor esperado] | [Revisar hipótesis/alcance o detener; especificar] |
| Inconcluso | [Datos insuficientes, señales mixtas o medición inválida] | [Repetir, corregir medición o investigar; condición de cierre] |

- **Protección del servicio:** [RNF/RIE o métricas que no deben deteriorarse;
  condición para interrumpir o revisar la prueba y rol que decidiría, si aplica].
- **Estado:** [evaluación diseñada / lista para aplicar / resultados disponibles].
- **Resultados reales:** [pendiente; o EV-ID, periodo, límites e interpretación
  según las reglas previas].
- **Decisión posterior:** [DEC-ID aprobado o propuesta pendiente; no expandir
  alcance automáticamente por observar una métrica favorable].
```

Define las reglas antes de iniciar la medición que decidirá el resultado y
justifica umbrales o patrones. Si necesitas una línea base para fijarlos, obtén esa
referencia en una actividad previa identificada, no ajustando el criterio al
resultado del MVP.
No inventes tasas de conversión, muestras, plazos ni metas para completar la ficha.
Si falta un dato crítico para medir o decidir, marca la evaluación como diseñada
con pendientes y determina qué bloquea; no la declares lista para aplicar.

Una medición de uso no demuestra por sí sola pago o sostenibilidad, y un resultado
en un segmento o con operación manual no demuestra escalabilidad. Explica el
alcance de la conclusión. Si hay varias hipótesis principales, declara cómo se
interpretan resultados mixtos para que un indicador favorable no oculte el fallo
de otra condición esencial.

### Revisión manual y condición de avance de P6

Revisa el alcance frente a prioridades, PRD, backlog y evidencia:

1. Recorre desde el inicio hasta el resultado de valor: verifica trabajo incluido,
   errores relevantes, permisos, dependencias y calidad esencial. Detecta
   exclusiones que rompan el flujo o impidan medirlo.
2. Examina cada inclusión relevante con la prueba de retirada: explica qué valor,
   aprendizaje, obligación o dependencia dejaría de cubrirse. Los añadidos
   discrecionales están reconocidos, con su decisión y efecto.
3. Sigue HIP/OBJ → métrica/señal → instrumentación → regla de decisión. Verifica
   éxito, fracaso e inconclusión, y las condiciones de datos y exposición. No
   confundas aceptación funcional con validación de la hipótesis.
4. Comprueba compatibilidad con P5, recursos conocidos y restricciones; revisa
   trabajo compartido, operación manual, dependencias externas y sus pendientes.
5. Confirma que toda tensión que cambie una decisión aprobada se ha revalidado.
   El plan de ejecución sigue pendiente o, si ya existe, se conserva su versión
   y se identifican cambios propuestos.

Para pasar a P7, el núcleo del alcance debe estar definido y ser coherente con
el valor, la validación y las restricciones. Una incógnita que pueda invalidarlo
y no sea aislable bloquea la selección; solicita resolverla.

Puede aprobarse un alcance para planificación con condiciones explícitas antes
de construir o lanzar, siempre que no invaliden el siguiente paso. Identifica esas
condiciones y sus responsables/roles; por ejemplo, determinar una línea base y
fijar un umbral antes de lanzar la validación del MVP. La aprobación del alcance
no elimina esas condiciones ni convierte una viabilidad desconocida en confirmada.

Entrega el MVP y su revisión manual en la web. Explica las condiciones pendientes.
Solicita aprobación final de P6 si termina el encargo o aprobación para pasar a
P7 si incluye el plan de ejecución. Detente tras la pregunta.
