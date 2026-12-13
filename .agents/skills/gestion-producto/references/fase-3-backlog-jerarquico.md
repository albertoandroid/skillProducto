# Backlog candidato — etapa P4

Esta etapa convierte el PRD aprobado en trabajo trazable y comparable antes de
priorizar y seleccionar el MVP. Sigue el [flujo general](../SKILL.md) y los
[controles comunes](controles-comunes.md). No requiere un MVP previo, no asigna
sprints y no compromete fechas.

## Entradas y actividades

Parte del PRD y sus versiones/decisiones, recorridos, requisitos RF/RNF,
aceptación, restricciones, dependencias y preguntas pendientes. Reutiliza el
backlog y las convenciones del equipo cuando existan. Para una petición aislada,
comprueba antecedentes equivalentes sin recrear etapas anteriores.

Recoge el contexto técnico y la capacidad de estimar solo en la medida necesaria.
Si falta el stack, todavía puedes describir valor, comportamiento y aceptación;
no inventes tecnologías para rellenar tareas. Si falta una regla esencial, conserva
el bloqueo del requisito y deriva una aclaración o investigación con salida definida.

1. Agrupa requisitos en capacidades o resultados coherentes. Usa épicas y, cuando
   ayuden a navegar el trabajo, features. Una iniciativa pequeña puede expresarse
   con historias directamente vinculadas al PRD.
2. Divide el trabajo en incrementos de valor de extremo a extremo. Detalla las
   historias candidatas relevantes para comparar alternativas y deja las
   iniciativas lejanas como épicas con resultados y límites.
3. Relaciona historias con RF/RNF y sus criterios; completa casos relevantes sin
   alterar reglas aprobadas. Separa habilitación técnica e investigación cuando
   no representen una capacidad de usuario.
4. Declara dependencias y restricciones de orden. Distingue lo imprescindible
   de una preferencia de implementación y detecta ciclos o condiciones externas.
5. Registra estimaciones preliminares solo con base suficiente y marca qué puede
   compararse y qué falta por refinar. No calcules puntuaciones de prioridad.
6. Revisa cobertura y coherencia frente al PRD; presenta el backlog candidato
   para aprobación antes de P5, priorización.

## 3.1 Épicas

Una épica agrupa trabajo por resultado o capacidad. Su tamaño depende del producto;
no le asignes una duración universal. Evita agrupaciones que solo describan capas
técnicas cuando oculten el resultado que habilitan.

```markdown
## EP-[ID]: [capacidad o resultado]

- **Resultado y motivo:** [qué permite y PRO/OBJ/NEC-ID o restricción justificada].
- **Requisitos de origen:** [RF/RNF-ID y versión del PRD].
- **Límites:** [qué cubre y excluye; no confundir con inclusión en MVP].
- **Aceptación de la capacidad:** [criterios del PRD que debe satisfacer en conjunto].
- **Desglose:** [features opcionales e historias/TEC/EXP-ID conocidos; detalle
  pendiente cuando no sea necesario todavía].
- **Dependencias e incertidumbre:** [DEP/HIP/RIE/PRE-ID y efecto].
- **Preparación y esfuerzo:** [para comparar/por aclarar; estimación con base o
  pendiente de estimar y acción].
```

No uses el nombre de la épica como su objetivo. Si no puedes explicar qué resultado
habilita o qué obligación satisface, revisa su justificación antes de desarrollarla.

## 3.2 Features opcionales

Utiliza una feature cuando reúna historias de una capacidad reconocible y ayude a
entender el alcance. No la impongas por el número de historias ni la elimines por
tener una sola si aporta contexto. Usa FE-ID solo si necesitas referenciarla.

```markdown
### FE-[ID]: [capacidad]

**Épica:** [EP-ID].
**Resultado y límites:** [qué agrupa y por qué; exclusiones].
**Origen y contenido:** [RF/RNF-ID y HU/TEC-ID relacionados].
```

La jerarquía sirve para navegar: EP → FE opcional → HU. Los criterios de aceptación
pertenecen al elemento que verifican; las tareas técnicas lo implementan. No son
niveles obligatorios de producto ni es necesario inventar padres para un ticket aislado.

## 3.3 Historias de usuario

Escribe «Como [rol], quiero [capacidad] para [beneficio]», salvo que el usuario use
otra convención. El rol puede proceder de un segmento o recorrido; no hace falta
crear una persona. El beneficio debe ser concreto y rastreable.

Divide por resultado o variante de uso que pueda comprobarse de extremo a extremo.
Una separación solo por base de datos, API e interfaz suele corresponder a tareas.
Evita una historia tan grande que mezcle decisiones independientes o tan pequeña
que no habilite ningún resultado observable.

```markdown
### HU-[ID]: [título]

**Historia:** Como [rol], quiero [capacidad] para [beneficio].
**Padre:** [EP/FE-ID si aporta valor; o vínculo directo al PRD].
**Origen:** [PRD/versión, RF/RNF-ID y criterios del requisito que concreta].
**Recorrido y motivo:** [REC/NEC/OBJ-ID, o restricción justificada].
**Alcance y límites:** [incremento, reglas y exclusiones de esta historia].
**Aceptación:** [HU-ID-CA1... según 3.4; enlazar criterios compartidos].
**Dependencias:** [DEP-ID u otro elemento; qué debe cumplirse, por qué y qué bloquea].
**Incertidumbres:** [HIP/RIE/PRE-ID, impacto, acción y responsable/rol por asignar].
**Preparación:** [por aclarar / comparable / lista para ejecución; motivo].
**Estimación preliminar:** [valor o rango, unidad y base; o pendiente de estimar].
**Responsabilidad:** [equipo/rol propuesto o responsable confirmado, distinguiéndolos].
**Tareas técnicas:** [referencias si se necesita ese detalle y existe contexto].
```

El formato no autoriza inventar comportamientos. Una regla adicional descubierta
al escribir aceptación puede exigir cambiar el PRD: propón el cambio y sigue su
revalidación antes de adoptar la historia incompatible.

## 3.4 Criterios de aceptación verificables

Concreta los criterios del requisito en condiciones observables para la historia.
Cada criterio debe mostrar qué parte del requisito verifica. Usa Dado/Cuando/
Entonces o Given/When/Then para escenarios; un procedimiento de medición puede
servir mejor para propiedades de calidad.

```markdown
#### HU-[ID]-CA1: [escenario principal]

**Cubre:** [RF/RNF-ID-CA del PRD].

- Dado [actor, permisos, datos y estado inicial relevantes].
- Cuando [acción o evento].
- Entonces [resultado observable y estado final esperado].

#### HU-[ID]-CA2: [error, límite o alternativa relevante]

**Cubre:** [RF/RNF-ID-CA del PRD].

- Dado [condición relevante].
- Cuando [acción o fallo].
- Entonces [resultado, integridad de datos y posibilidad de recuperación].

**Verificación transversal:** [RNF-ID y procedimiento/condiciones aplicables;
indicar evidencia específica de esta historia sin copiar el requisito completo].
```

- Incluye el camino principal y los errores o límites que puedan invalidar el
  resultado; no inventes escenarios para cumplir un número fijo de criterios.
  Considera permisos, entradas inválidas, duplicados, concurrencia o fallos de
  integración solo cuando cambien el comportamiento relevante.
- Evita «funciona correctamente», «el error se gestiona» o «es rápido» sin
  resultado comprobable. Si falta el dato que permitiría comprobarlo, registra
  la pregunta y el bloqueo.
- Separa disparadores independientes. No conviertas un criterio en una secuencia
  de tareas internas que no define el resultado.
- No fijes texto literal, diseño o tecnología si no son parte del requisito.
  Un mensaje puede evaluarse por la información que comunica y la recuperación
  que ofrece; el texto exacto es necesario solo cuando esté justificado.
- No inventes valores o límites de RNF al bajar al backlog. Reutiliza su
  definición; una medición sin entorno/carga pertinente puede no verificarla.
- Una historia puede cubrir solo parte de un requisito; marca esa cobertura
  parcial y comprueba la aceptación conjunta mediante el resto del trabajo.
  No declares el requisito satisfecho solo porque una historia esté terminada.

## 3.5 Trabajo técnico e investigación

Usa TEC para habilitación técnica, operación, migraciones o tareas internas, y
EXP para investigación o pruebas técnicas destinadas a resolver una incertidumbre.
No los disfraces de historias con un usuario ficticio. Un trabajo transversal puede
enlazarse directamente con un RNF, riesgo o restricción justificada.

### Ficha de trabajo técnico

```markdown
### TEC-[ID]: [tarea o capacidad técnica]

- **Origen y motivo:** [HU/EP/RF/RNF/RIE/DEC-ID y resultado que habilita].
- **Salida y límites:** [artefacto/cambio/condición observable; qué no incluye].
- **Aceptación:** [qué evidencia demuestra la terminación y qué criterio cubre].
- **Dependencias y pendientes:** [IDs, condición y efecto; acción para resolver].
- **Responsabilidad y preparación:** [rol confirmado/propuesto; estado y motivo].
- **Esfuerzo:** [estimación fundamentada o pendiente; alcance de la estimación].
```

Para EXP, reutiliza la ficha de experimento de
[descubrimiento](fase-1-vision-descubrimiento.md), con pregunta, método, evidencia
esperada y decisión que desbloquea. Un experimento concluye al producir información
válida para decidir, aunque la hipótesis resulte rechazada; no equivale a completar
la funcionalidad investigada.

Detalla tareas desde la aceptación: lógica, datos, interfaz, integraciones,
instrumentación o pruebas según corresponda. Sin contexto técnico, describe la
salida esperada y deja el diseño concreto pendiente. Para trabajo que todavía no
se seleccionará, no generes una lista exhaustiva de subtareas.

## 3.6 Dependencias, estimaciones y preparación

### Dependencias

Enlaza el DEP-ID del PRD para dependencias existentes. Añade las internas que
aparezcan al desglosar y explica su dirección: «HU-B depende de HU-A porque
[condición]». Diferencia dependencia de inicio, de terminación, de validación o
de lanzamiento. No supongas que toda relación obliga a ejecutar secuencialmente.

Para dependencias nuevas, registra como mínimo: elemento dependiente, condición,
proveedor/elemento requerido, estado, efecto y acción/responsable para resolverla.
Si cambian una decisión aprobada, aplica el protocolo de cambios. Un ciclo puede
indicar trabajo mal dividido o una condición mal formulada; no lo ocultes cambiando
el orden de una lista.

### Estimaciones preliminares

Reutiliza la unidad y calibración del equipo, y conserva fuente, fecha/contexto
disponible, alcance, base e incertidumbre. Una estimación puede apoyarse en trabajo
comparable, desglose conocido o valoración del equipo; identifica quién la propone.
Una estimación del agente con fundamento es una propuesta, no un compromiso del equipo.

No inventes puntos, capacidad o duración. Tampoco conviertas automáticamente puntos
en días ni sumes estimaciones de equipos con escalas incompatibles. Sin base
suficiente, marca «pendiente de estimar», explica qué hace falta y quién podría
resolverlo. Una clasificación relativa también necesita justificación.

Indica si el esfuerzo de una épica ya incluye historias y tareas para evitar
contarlo varias veces. Identifica trabajo compartido entre alternativas y no lo
dupliques sin explicarlo.

### Preparación del trabajo

Estos estados describen preparación, no aprobación del usuario ni progreso real
de desarrollo. Adáptalos a las convenciones existentes conservando la distinción:

| Estado | Condición | Uso permitido |
|---|---|---|
| Por aclarar | Falta una regla, justificación, condición de aceptación o dependencia que impide entender el trabajo. | Aclaración/investigación; no presentar su coste o solución como conocidos. |
| Comparable | Resultado, origen, límites, dependencias e incertidumbre están explícitos y permiten una comparación razonada. | Priorización con los datos disponibles; el esfuerzo puede seguir pendiente si se declara el límite de comparación. |
| Lista para ejecución | Incremento y aceptación suficientemente definidos; RNF aplicables y condiciones necesarias para empezar resueltos; validación prevista y revisión del equipo confirmada cuando corresponda. | Candidata a planificación después de aprobar prioridad y alcance; no implica estar seleccionada para el MVP. |

Una dependencia que solo se necesite para validar o lanzar puede seguir pendiente
con responsable y condición explícitos; no la presentes como resuelta. La etiqueta
de preparación no autoriza ignorarla. Para el trabajo próximo a ejecutar, contrasta
también la capacidad de planificar con la estimación disponible y sus límites.

La definición de terminado es distinta: usa el acuerdo del equipo sobre calidad
y evidencias comunes (pruebas pertinentes, integración, documentación u operación
cuando apliquen), además de la aceptación específica. Si no existe, propone un
mínimo para revisión, sin atribuirle aprobación ni declarar terminado trabajo que
solo se ha documentado.

## Entregable y revisión manual de P4

Presenta el contexto y las versiones de origen, una vista navegable del backlog,
las fichas con el detalle necesario y la cobertura. La vista puede ser jerárquica
o una tabla con padres explícitos; elige la que facilite revisar el trabajo.

```markdown
# Backlog candidato: [iniciativa] — [versión]

**Estado y base:** [PRD/versión, decisiones y convenciones usadas].
**Profundidad elegida:** [qué se detalla y qué se mantiene agregado; motivo].

| ID y tipo | Padre opcional | Resultado y requisitos de origen | Preparación | Dependencias e incertidumbre | Esfuerzo y referencia a su base |
|---|---|---|---|---|---|
| [EP/FE/HU/TEC/EXP-ID] | [ID o no aplica] | [Síntesis y RF/RNF-ID o justificación RIE/DEC-ID] | [Estado y motivo] | [IDs] | [Estimación fundamentada o pendiente] |

## Fichas del trabajo

[Usar 3.1–3.5 según el nivel de detalle necesario. Evitar repetir las fichas en
varias vistas; la tabla es un índice.]

## Cobertura del PRD

| RF/RNF-ID y aceptación de origen | Trabajo que lo cubre | Cobertura prevista | Vacío y acción |
|---|---|---|---|
| [Requisito/criterios] | [HU/TEC/EP-ID] | [Completa/parcial/pendiente en el diseño del backlog] | [Qué falta y cómo resolverlo] |

**Dependencias y estimaciones:** [registros/referencias; ciclos, bloqueos, base
y límites, sin duplicar definiciones].
**Propuestas que requieren cambio del PRD:** [DEC-ID y estado; no adoptarlas aún].
**Prioridad y MVP:** [aún no abordados en el recorrido completo; si ya existen
decisiones aprobadas, referenciar versiones e impactos que requieren revalidación].
**Revisión y aprobación de P4:** [plantilla de cierre de los controles comunes].
```

La cobertura prevista indica qué trabajo atendería el requisito, no que haya sido
implementado o validado. Un experimento por sí solo no cubre la implementación
de un requisito: enlázalo como acción para resolver el vacío.

Antes de entregar:

1. Recorre al menos una cadena real del entregable: objetivo/necesidad → RF/RNF
   y aceptación → historia/trabajo → verificación. Comprueba que no cambia el
   significado y que los IDs y versiones existen.
2. Revisa el recorrido principal y los fallos relevantes del PRD contra el
   backlog. Comprueba calidad transversal, integraciones e instrumentación.
3. Detecta trabajo sin justificación, requisitos sin cobertura, duplicidades,
   ciclos y estimaciones contadas dos veces. Corrige lo que pertenezca al borrador
   y presenta las decisiones que requieren aprobación.
4. Comprueba que el detalle y la preparación se corresponden con lo conocido:
   no confundir comparable con lista para ejecución, ni cobertura con terminación.

Para avanzar, el backlog debe permitir comparar candidatos con fundamento. Los
vacíos restantes necesitan motivo, efecto y acción; si impiden esa comparación,
solicita resolverlos. Pueden permanecer iniciativas por aclarar si están separadas
de los candidatos comparables y no son un bloqueo crítico oculto.

Entrega el backlog y la revisión manual en la web. Solicita aprobación final
de P4 si termina el encargo o aprobación para pasar a P5 si incluye la
priorización. Detente tras la pregunta.
