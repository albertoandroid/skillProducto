# Ejemplo breve: consultar el estado de solicitudes internas

Caso ficticio y abreviado: no contiene investigación realizada, resultados,
estimaciones ni aprobaciones reales. Los requisitos y reglas son propuestas
ilustrativas, no valores predeterminados para otros productos.

Esta vista retrospectiva muestra conexiones entre entregables. En uso real se
entrega y revisa una etapa y se espera aprobación explícita antes de la siguiente.

## P1. Visión

**PRO-01, supuesto:** los solicitantes preguntan a soporte por el estado de sus
solicitudes. **OBJ-01:** permitir consultar estado y siguiente paso sin ayuda.
Propuesta de valor: una vista del registro que ya mantiene soporte, para un área
interna. Creación de solicitudes y notificaciones quedan fuera del alcance inicial.

**MET-01:** consultas en las que se identifican correctamente estado y siguiente
paso sin ayuda, divididas entre intentos válidos observados. Línea base, población,
periodo y meta agregada están pendientes; no se afirma impacto real en soporte.

## P2. Descubrimiento

No hay entrevistas ni analítica. Alternativas candidatas: preguntar a soporte o
consultar su registro; no se ha verificado el acceso de los solicitantes.

**NEC-01:** conocer estado y próxima acción. **HIP-01:** una persona puede
identificarlos sin ayuda usando la vista. **RIE-01:** revelar solicitudes ajenas.
**EXP-01:** observar una tarea de consulta y contrastar la respuesta con el registro.

Una respuesta correcta sin ayuda apoya la hipótesis en esa tarea; una interpretación
incorrecta con datos válidos la contradice; fallos de acceso o de datos hacen la
observación inconclusa para evaluar comprensión. La selección de participantes y
la regla agregada deben definirse antes. No se demuestra adopción sostenida.

## P3. PRD

**REC-01:** solicitante identificado → consulta propia → estado y siguiente paso.

| Requisito | Origen | Aceptación resumida |
|---|---|---|
| RF-01: consultar el registro autorizado. | NEC-01, OBJ-01, HIP-01. | Mostrar estado y paso de la solicitud propia; ante fallo, indicar indisponibilidad. |
| RNF-01: acceso solo a solicitudes propias. | RIE-01. | Consultar una solicitud ajena no revela su contenido. |
| RF-02: registrar observaciones de la tarea. | MET-01, EXP-01. | Registrar validez del intento, respuesta y ayuda, sin copiar la solicitud; se propone hacerlo manualmente. |

**DEP-01:** verificar acceso al registro y titularidad antes de construir la
consulta dependiente. **PRE-01:** definir población, línea base, ventana, suficiencia
y regla agregada de evaluación antes de la validación del MVP.

## P4. Backlog candidato

| Trabajo | Origen y aceptación | Preparación |
|---|---|---|
| HU-01: como solicitante, quiero ver estado y siguiente paso para saber cómo continuar sin preguntar. | RF-01/RNF-01. Dada una solicitud propia disponible, cuando se consulta, entonces se muestran sus datos; si es ajena, no se revela contenido; ante fallo, se informa. | Comparable; DEP-01 bloquea construcción dependiente. |
| TEC-01: preparar registro manual de observaciones. | RF-02/MET-01. Ficha con validez, respuesta y ayuda, sin contenido de solicitudes. | Comparable; PRE-01 condiciona validación. |
| EXP-02: verificar acceso y titularidad. | DEP-01/RIE-01. Evidencia de viabilidad o impedimento concreto. | Diseñado; responsable por confirmar. |

Esfuerzo pendiente del equipo; sin features adicionales. EXP-02 resuelve una
incertidumbre: no implementa RF-01 ni certifica RNF-01.

## P5. Priorización

Orden cualitativo: EXP-02 primero, porque puede invalidar la solución; HU-01
entrega valor y TEC-01 permite observarlo. No hay datos para RICE. RNF-01 acompaña
a HU-01 y no compite como mejora opcional. Las notificaciones siguen fuera.
La prioridad todavía no equivale a selección del MVP.

## P6. MVP

Incluye HU-01 y TEC-01 para el área inicial, con RNF-01 y DEP-01 como condiciones
esenciales y EXP-02 como validación previa. Excluye crear solicitudes, notificaciones
y ampliar a otras áreas. EXP-01 evalúa HIP-01 durante el uso.

Las reglas por tarea son las de P2. PRE-01 bloquea iniciar la validación y declarar
éxito agregado: no se confunde una tarea resuelta con éxito del MVP.
Se propone aprobar el alcance para planificación condicionada, sin afirmar
viabilidad confirmada ni autorizar lanzamiento.

## P7. Plan por hitos

Roles propuestos y fechas pendientes de capacidad y estimaciones:

| Hito | Trabajo y condición | Responsable propuesto | Salida |
|---|---|---|---|
| HIT-01: resolver condiciones. | EXP-02 y PRE-01. | Ingeniería y producto. | Evidencia sobre DEP-01 y reglas de evaluación. Si falla la dependencia, revalidar la solución antes de construir. |
| HIT-02: preparar entrega. | HU-01/TEC-01; DEP-01 resuelta. | Ingeniería y producto. | RF-01, RF-02 y RNF-01 comprobados; medición preparada. |
| HIT-03: decidir lanzamiento. | HIT-02, PRE-01 y operación preparados. | Responsable de lanzamiento por confirmar. | Decisión sobre versión, evidencia y condiciones, sin pruebas superadas ficticias. |
| HIT-04: evaluar. | EXP-01, tras autorizar HIT-03. | Producto y responsable de inversión. | MET-01 interpretada con reglas previas; propuesta de continuar, investigar o revisar. |

Aprobar el plan no ejecuta los hitos.

## Comprobación de coherencia

- PRO-01 → OBJ-01/NEC-01 → RF-01/RNF-01 → HU-01 → MVP → HIT-02/HIT-03:
  se conserva el valor y la restricción de acceso.
- HIP-01 → MET-01/EXP-01 → RF-02/TEC-01 → PRE-01 → HIT-04:
  el aprendizaje necesita medición preparada.
- DEP-01 → EXP-02 → HIT-01: una dependencia no verificada condiciona la
  inversión; un resultado adverso exige revisión, no ampliación automática.
