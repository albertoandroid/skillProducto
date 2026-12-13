# Visión y descubrimiento — etapas P1 y P2

Esta referencia desarrolla dos etapas del [flujo general](../SKILL.md).
Comparte archivo para reutilizar contexto, pero cada etapa tiene su propio
entregable, revisión y aprobación. Aplica los [controles comunes](controles-comunes.md);
sus registros son la fuente compartida de evidencias, hipótesis y decisiones.

- **P1. Visión:** utiliza 1.1. Presenta su revisión y espera aprobación antes de P2.
- **P2. Descubrimiento:** utiliza 1.2 e integra el análisis de alternativas de 1.3
  en el orden indicado en las actividades. Cierra P2 antes de comenzar el PRD.
- Para una petición parcial, utiliza antecedentes equivalentes y declara sus
  límites según el flujo general. No produzcas entregables no solicitados.

## 1.1 Visión y propósito — P1

### Entradas y preguntas críticas

Necesitas un problema inicial, quién lo experimenta y el contexto del negocio o
servicio. Recupera lo ya aportado antes de preguntar. Si la petición solo nombra
una solución, averigua qué resultado pretende conseguir y para quién.

Recoge también, si existen: estrategia y objetivos de negocio, alternativa actual,
datos de uso, ámbito organizativo o geográfico, límites de plazo y presupuesto,
equipo disponible y restricciones obligatorias. Su ausencia no obliga a
inventarlos: distingue lo necesario para decidir ahora de lo que puede investigarse
en P2. No exijas conocer todo el mercado o tener una solución definida para empezar.

Aclara cuando sea crítico:

- ¿En qué situación aparece el problema y qué consecuencias tiene?
- ¿Quién usa, quién decide o paga y quién opera el servicio? ¿Coinciden?
- ¿Qué resultado de usuario y de negocio justificaría invertir en resolverlo?
- ¿Qué límites son obligatorios y cuáles son preferencias o propuestas?

### Actividades

1. Formula el problema sin dar por elegida una funcionalidad. Separa síntomas,
   posibles causas y solución propuesta; las causas sin respaldo son hipótesis.
2. Delimita el segmento inicial por necesidad y contexto de uso. Describe otros
   actores solo si afectan a adopción, compra, operación o acceso.
3. Formula una propuesta de valor concreta frente a la alternativa actual.
   Comprueba si explica un beneficio reconocible; una frase genérica como
   «mejorar la experiencia» necesita concretarse. La diferenciación puede ser una
   hipótesis: no exijas que sea única o difícil de copiar sin evidencia.
4. Relaciona los objetivos de negocio con resultados para el usuario. Selecciona
   pocas métricas que permitan observar ese vínculo; evita confundir actividad
   (visitas, entregas) con valor (resolución del problema, adopción sostenida).
5. Describe alcance inicial y exclusiones al nivel de problemas, usuarios y
   capacidades candidatas. Registra restricciones y las hipótesis más relevantes
   para P2; todavía no selecciones el MVP ni construyas un backlog.

### Plantilla de visión

Completa los campos con contenido específico o con un pendiente explicado.
Reutiliza IDs y registros existentes. Las tablas pueden convertirse en párrafos
en iniciativas pequeñas, conservando la información necesaria.

```markdown
# Visión: [producto o iniciativa] — [versión]

**Estado y base:** [estado; fuentes y decisiones utilizadas].
**Contexto y horizonte:** [negocio/servicio, situación actual y horizonte propuesto
o acordado; sin fecha inventada].

## Problema y usuarios

| Problema ID | Situación y consecuencia | Segmento/rol y contexto de uso | Alternativa actual | Respaldo y límites |
|---|---|---|---|---|
| [PRO-ID] | [Qué ocurre y por qué importa] | [Quién lo vive y cuándo] | [Cómo lo resuelve hoy] | [EV-ID o HIP-ID] |

**Otros actores relevantes:** [comprador/decisor/operador y diferencias de
necesidades, si aplican].
**Foco inicial y motivo:** [segmento y problema que se propone atender primero].

## Propuesta de valor y visión

Para [segmento] que necesita [resultado], proponemos [capacidad o enfoque] que
permita [beneficio] frente a [alternativa]. Su respaldo es [EV-ID/HIP-ID].

**Visión:** [cambio esperado para usuarios y negocio en el horizonte indicado].
**Por qué ahora:** [motivación y respaldo; o supuesto pendiente].

## Objetivos y métricas

| Objetivo ID | Resultado de negocio/servicio | Resultado de usuario y PRO-ID | Métrica ID | Estado de la propuesta |
|---|---|---|---|---|
| [OBJ-ID] | [Resultado] | [Beneficio observable] | [MET-ID] | [Propuesto/aprobado con referencia] |

### Ficha de métrica — [MET-ID]

- **Definición:** [qué mide, unidad, población y periodo; fórmula y denominador
  si es una tasa].
- **Línea base:** [valor, periodo y EV-ID; o desconocida y cómo obtenerla].
- **Dirección y meta:** [mejora esperada; valor/plazo solo si tienen fundamento;
  distinguir propuesta de meta aprobada].
- **Obtención:** [fuente o método de medición propuesto y rol responsable
  confirmado o por asignar].
- **Límites y contrapesos:** [sesgos y resultado que no debe empeorar al optimizar
  esta métrica; métrica de protección si aporta valor].

## Restricciones y alcance inicial

| Restricción | Origen y carácter | Consecuencia para el producto | Duda o decisión pendiente |
|---|---|---|---|
| [Plazo, presupuesto, entorno técnico, integración, datos u otra aplicable] | [Fuente; obligatoria/preferencia/propuesta] | [Qué condiciona] | [Acción o ninguna] |

**Dentro del alcance candidato:** [problemas, segmentos y capacidades].
**Fuera del alcance inicial y motivo:** [exclusiones explícitas].
**Límites por aclarar:** [impacto y condición para resolverlos].

## Incertidumbres que pasan a descubrimiento

[Referencias a HIP-ID/RIE-ID del registro común: afirmación, fundamento,
impacto y siguiente acción. No duplicar el registro completo.]

## Revisión y aprobación de P1

[Aplicar la plantilla de cierre de los controles comunes.]
```

### Revisión manual y condición de avance de P1

Contrasta la visión con las entradas, no solo con la presencia de secciones:

- El problema, el segmento y la alternativa actual se entienden; cada afirmación
  relevante tiene fuente o está marcada como supuesto.
- El valor propuesto responde al problema y los objetivos explican por qué
  interesa al negocio o servicio. Las tensiones entre actores son visibles.
- Cada objetivo tiene una métrica definida y una forma de obtenerla. Una línea
  base o meta aún desconocida incluye acción para resolverla y no se presenta
  como dato medido; no se necesita fijar un número arbitrario para avanzar.
- Alcance y exclusiones son compatibles con las restricciones conocidas.
  El alcance candidato no se presenta como MVP comprometido.
- Las incógnitas críticas para orientar la investigación están resueltas; las
  demás tienen impacto y siguiente acción identificados.

Si falta saber qué problema investigar o con qué usuarios, presenta el bloqueo.
Si está lista, entrega la visión y su revisión en la web. Solicita aprobación
final de P1 si termina el encargo o aprobación para pasar a P2 si incluye el
descubrimiento. La aprobación acepta una dirección de investigación. La eficacia
de la solución sigue pendiente de validación.

## 1.2 Investigación de usuarios y validación — P2

### Entradas y alcance del descubrimiento

Parte de la visión aprobada o antecedentes equivalentes para una petición parcial,
sus hipótesis y las fuentes accesibles: entrevistas, observaciones, encuestas,
analítica, incidencias, documentación operativa y estudios pertinentes.

Pregunta qué existe y qué se puede consultar. Si no hay investigación, entrega
una síntesis de lo conocido y un plan de validación, identificando ese estado.
Diseñar entrevistas o experimentos no significa haberlos realizado. La aprobación
de un diseño no autoriza por sí sola contactar participantes, gastar o publicar.

### Actividades y orden

1. **Inventariar y evaluar evidencias.** Utiliza el registro común. Recoge
   procedencia, fecha/periodo disponible, método, muestra o cobertura y límites.
   Contrasta vigencia y pertinencia para el segmento de P1. Identifica sesgos,
   fuentes contradictorias y ausencia de información; no promedies opiniones
   incompatibles ni conviertas frecuencias cualitativas en porcentajes de mercado.
2. **Sintetizar necesidades y contexto.** Describe la tarea que intenta completar
   cada segmento, su recorrido actual, obstáculos, alternativas y resultado
   deseado. Distingue usuario, comprador y operador cuando sus necesidades
   difieran. Relaciona cada necesidad con PRO-ID y EV-ID/HIP-ID.
3. **Comparar alternativas.** Aplica 1.3 antes de formular conclusiones sobre
   oportunidades o diferenciación. Incluye el proceso actual o no actuar cuando
   sean alternativas reales.
4. **Conectar hallazgos, hipótesis y riesgos.** Revisa deseabilidad (¿lo necesitan
   y usarían?), viabilidad de negocio (¿se sostiene?), factibilidad técnica y
   capacidad operativa. Considera acceso a datos, integraciones, privacidad,
   seguridad y accesibilidad cuando condicionen el producto. No declares
   cumplimiento legal o técnico sin evaluación suficiente.
5. **Diseñar la validación.** Ordena las incertidumbres por consecuencia de estar
   equivocados, respaldo disponible y coste de aprender. Explica el motivo sin
   puntuaciones ficticias; esto ordena investigación, no el backlog de P5.
   Elige el experimento mínimo adecuado para cada decisión crítica.
6. **Sintetizar la decisión de salida.** Explica qué se ha aprendido, qué sigue
   sin saberse y qué puede pasar al PRD como candidato o queda condicionado.
   Si un hallazgo cambia P1, activa su revalidación antes de adoptar ese cambio.

### Entregable de descubrimiento

Usa un único dossier con referencias a los registros comunes y las fichas
necesarias. Incluye la tabla de alternativas de 1.3 dentro del dossier, no como
una segunda copia independiente.

```markdown
# Descubrimiento: [producto o iniciativa] — [versión]

**Estado y base:** [visión/antecedentes utilizados y versión].
**Alcance de esta revisión:** [segmentos, problema y preguntas de investigación].
**Trabajo realmente realizado:** [fuentes analizadas y actividades realizadas].
**Trabajo solo propuesto:** [investigación y experimentos pendientes].

## Evidencia y necesidades

**Inventario:** [referencia al registro común de EV-ID; cobertura y vacíos].
**Síntesis:** [hallazgos respaldados dentro de su ámbito, hipótesis y
contradicciones; identificar con HAL-ID los hallazgos que necesiten referenciarse].

| Necesidad ID | Segmento y situación | Tarea/recorrido actual y obstáculo | Resultado deseado | PRO-ID y EV-ID/HIP-ID |
|---|---|---|---|---|
| [NEC-ID] | [Quién y cuándo] | [Qué intenta hacer y qué lo impide] | [Resultado observable] | [Respaldo y límites] |

## Alternativas y oportunidad

[Incorporar la plantilla de 1.3.]

## Hipótesis y riesgos que condicionan decisiones

[Referencias al registro común: HIP-ID/RIE-ID, afirmación o evento de riesgo,
fundamento, impacto, estado y acción. Incluir evidencia contraria cuando exista.]

| HIP-ID/RIE-ID | Decisión afectada y consecuencia | Por qué investigar ahora o después | EXP-ID u otra acción | Qué queda condicionado |
|---|---|---|---|---|
| [ID] | [Qué cambiaría] | [Respaldo, impacto y coste de aprender conocido] | [Referencia] | [Antes del PRD/construcción/lanzamiento, según corresponda] |

## Plan de validación y resultados disponibles

[Incluir una ficha EXP-ID por experimento necesario. Registrar resultados
únicamente cuando existan datos de ejecución.]

## Síntesis para decidir el avance

| Conclusión y respaldo | Implicación candidata para el PRD | Incertidumbre o condición | Decisión propuesta/aprobada |
|---|---|---|---|
| [HAL/EV/HIP-ID] | [Necesidad, recorrido o restricción; sin redactar requisitos aún] | [Acción y momento límite] | [DEC-ID y estado] |

**Resultado propuesto:** [continuar al PRD / continuar condicionado /
validar antes de avanzar / revisar visión / detener iniciativa].
**Pendientes:** [qué impiden, acción y responsable confirmado o rol por asignar].
**Impacto en P1:** [ninguno o cambio concreto que requiere revalidación].

## Revisión y aprobación de P2

[Aplicar la plantilla de cierre de los controles comunes.]
```

NEC, HAL y ALT son identificadores locales sugeridos para necesidades, hallazgos
y alternativas cuando deban referenciarse. Respeta los IDs que ya utilice el usuario.

### Ficha de experimento

```markdown
### EXP-[ID]: [pregunta a resolver]

- **Hipótesis/riesgo y decisión:** [HIP-ID/RIE-ID; NEC/PRO/OBJ-ID relacionado;
  decisión que depende del resultado].
- **Hipótesis falsable:** creemos que [segmento o sistema, situación/entorno y
  comportamiento o resultado observable]; la pondría en duda [observación contraria].
- **Método y motivo:** [entrevista, observación, prueba de prototipo, análisis de
  datos, prueba técnica u otro; por qué responde a la pregunta].
- **Participantes/datos y contexto:** [criterios de selección, acceso disponible,
  tamaño y fundamento si se conoce; o cómo determinarlo; sesgos y exclusiones].
- **Procedimiento:** [pasos, alternativa de comparación si procede y qué se
  observará; distinguir lo real, simulado o manual].
- **Medición:** [MET-ID existente o señal específica de validación, definición,
  fuente y forma de recogida].
- **Reglas previas de decisión:**
  - Apoyo a la hipótesis: [patrón o umbral justificado y acción consecuente].
  - Evidencia contraria: [patrón o umbral justificado y acción consecuente].
  - Resultado inconcluso: [datos insuficientes, señales mixtas, fallo de medición
    u otra condición; siguiente acción].
- **Operación:** [duración/condición de cierre, coste o esfuerzo con fundamento
  si se conoce, dependencias y responsable confirmado o rol por asignar].
- **Condiciones para ejecutar:** [acceso, participación informada, tratamiento
  mínimo de datos u otras aplicables; permisos pendientes y motivo].
- **Estado:** [diseñado / listo para ejecutar / en ejecución / ejecutado / cancelado].
- **Resultado:** [pendiente si no se ejecutó; si se ejecutó, EV-ID, contexto,
  comparación con las reglas previas y limitaciones; identificar resultados
  parciales si la ejecución no ha terminado].
- **Decisión posterior:** [propuesta o DEC-ID aprobado; cambios de producto
  que requerirían revalidación].
```

No fijes muestras, umbrales, duración ni costes por rellenar campos. Explica cómo
determinarlos si faltan. Un experimento con criterios o acceso críticos pendientes
está diseñado, pero no listo para ejecutar. No cambies reglas después de conocer
el resultado para declarar éxito; documenta la limitación y propone otra validación.

Selecciona el método según la pregunta: una entrevista puede explorar necesidades,
pero una intención declarada no demuestra compra o uso sostenido; una prueba de
prototipo puede aportar evidencia de comprensión y uso, pero no demuestra
factibilidad en producción. Para una prueba técnica, define la condición observable
que reduciría el riesgo y los límites del entorno probado.

### Personas y mapas de empatía, solo cuando aporten valor

La tabla de necesidades suele bastar en un producto pequeño. Añade personas cuando
sinteticen diferencias que cambien decisiones de producto; su cantidad depende de
esas diferencias. Evita biografías y demografía sin relación con el uso.

```markdown
### Persona/segmento: [rol o identificador]

- **Base y límites:** [EV-ID o «hipotética», con HIP-ID y validación pendiente].
- **Contexto y papel:** [usuario/comprador/operador; herramientas y condiciones].
- **Objetivo y necesidades:** [NEC-ID y resultado buscado].
- **Obstáculos y alternativa actual:** [respaldo o supuesto explícito].
- **Condiciones de adopción, confianza y acceso:** [necesidad y evidencia].
- **Testimonio, si existe:** [cita real atribuida a fuente anonimizada].
  Si se usa una frase sintética, rotular «ilustración, no testimonio».
```

Si un mapa de empatía ayuda a interpretar observaciones, usa:

| Dice / Hace / Piensa / Siente | Contenido | Fuente o inferencia | Implicación e incertidumbre |
|---|---|---|---|
| [Dimensión] | [Síntesis] | [EV-ID o HIP-ID; distinguir lo observado de lo inferido] | [NEC-ID o pregunta pendiente] |

No atribuyas pensamientos o emociones como hechos observados. Identifica
inferencias y evita incluir datos personales innecesarios.

### Revisión manual y condición de avance de P2

Comprueba el dossier junto a P1 y las fuentes disponibles:

- Las necesidades y conclusiones tienen respaldo identificable o etiqueta de
  supuesto. Se reconocen contradicciones y límites de muestra, método y contexto.
- La comparación de alternativas utiliza criterios relevantes para el usuario,
  distingue dato desconocido de carencia demostrada y no fuerza diferenciación.
- Las hipótesis y riesgos críticos tienen impacto, acción de validación,
  responsable o rol por asignar y condición que impide avanzar o comprometer
  construcción. El plan de aprendizaje aborda lo que podría cambiar la decisión.
- Cada experimento propuesto conecta pregunta, método, observación y decisión,
  separa apoyo, evidencia contraria e inconclusión, y declara su preparación real.
- La síntesis conecta problemas, objetivos, necesidades y evidencias, sin producir
  todavía el PRD, backlog o MVP. Los cambios necesarios de P1 siguen el protocolo
  de revalidación.

Se puede proponer pasar al PRD con hipótesis pendientes si sus efectos están
delimitados y no obligan a tratar como cierta una premisa crítica. Por ejemplo,
una integración no verificada puede quedar condicionada a una prueba técnica antes
de comprometer su construcción. Si su inviabilidad elimina la propuesta de valor
y no hay una alternativa sustentada, bloquea la decisión dependiente.

Entrega en la web el descubrimiento con la revisión manual y las dudas pendientes.
Si cumple las condiciones, pide aprobación final de P2 si termina el encargo o
aprobación para pasar a P3 si incluye el PRD. Si solo se diseñó investigación,
decláralo en esa solicitud. Si hay un bloqueo o un cambio pendiente de P1, solicita
resolverlo antes del avance. No asumas que aprobar el dossier confirma hipótesis.

## 1.3 Análisis de alternativas y mercado — parte de P2

### Entradas y actividades

Usa el problema, segmentos y necesidades identificados en 1.2, junto con las
alternativas aportadas o verificables. En una herramienta interna puede bastar
comparar el proceso actual, una herramienta existente y el desarrollo propuesto;
no fuerces un estudio de tamaño de mercado si no cambia la decisión.

1. Elige alternativas directas, indirectas y procesos manuales o no actuar según
   su relevancia para el problema. No selecciones competidores solo por pertenecer
   a la misma categoría comercial.
2. Compara la tarea que permiten resolver, cobertura de necesidades, fricciones,
   adopción/cambio y restricciones pertinentes. Incluye precio o coste total
   cuando importe a la decisión y haya datos.
3. Verifica información pública variable con fuentes actuales; registra fuente,
   fecha de consulta y versión/mercado/plan cuando afecten al dato. Si no hay
   acceso a fuentes, declara el análisis preliminar y los campos no verificados.
4. Formula una oportunidad como inferencia respaldada o hipótesis. No encontrar
   una función en una web no demuestra que el competidor carezca de ella.
   Distingue diferencia observable de ventaja valorada y sostenible.

### Plantilla de alternativas

```markdown
## Alternativas actuales y oportunidad

**Criterios de comparación:** [NEC/PRO-ID y por qué importan al segmento].
**Cobertura del análisis:** [alternativas consideradas, fuentes y limitaciones].

| ALT-ID y alternativa | Tipo y contexto | Necesidades cubiertas y límites | Adopción, coste y restricciones relevantes | Fuente, fecha y certeza |
|---|---|---|---|---|
| [ID/nombre] | [Directa/indirecta/manual/no actuar] | [NEC-ID; distinguir desconocido de ausencia comprobada] | [Dato con base o pendiente] | [EV-ID/HIP-ID; dato verificado/inferencia/hipótesis] |

**Oportunidad propuesta:** [necesidad insuficientemente atendida, segmento y
respaldo; o «no hay evidencia suficiente de una oportunidad diferencial»].
**Ventaja potencial y límites:** [por qué importaría al usuario y qué la
sostendría, si existe respaldo; en otro caso HIP-ID y cómo validarlo].
**Implicación para el descubrimiento:** [hipótesis/riesgo a validar o cambio
propuesto de P1; sin adoptarlo antes de aprobación].
```

La completitud depende de que la comparación informe una decisión, no de llenar
todas las celdas con afirmaciones. Integra este análisis en el dossier y aplica
el cierre de P2 de 1.2; este bloque no salta directamente a priorización o roadmap.
