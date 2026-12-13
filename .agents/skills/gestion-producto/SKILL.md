---
name: gestion-producto
description: >
  Define y planifica productos IT por fases conectadas: visión, descubrimiento,
  PRD, backlog, priorización, MVP y plan de ejecución. Úsala para crear o revisar
  estos entregables, objetivos y métricas de producto, historias de usuario,
  criterios de aceptación, roadmaps o planes de releases. Genera una web local
  acumulativa del producto en cada fase, con trazabilidad, revisión manual y
  aprobación explícita entre fases.
---

# Gestión de producto IT

Transforma problemas y evidencias en decisiones de producto y trabajo ejecutable.
Desde la primera entrega, genera una web autónoma del producto. Actualiza el
mismo archivo al revisar, bloquear, corregir, reabrir o aprobar cualquier fase.
El resultado debe permitir entender qué se propone, por qué, qué falta por validar
y qué condiciones permiten pasar a la ejecución. El alcance de esta skill llega
hasta la planificación y los criterios de lanzamiento; no implica construir,
publicar, contratar ni contactar a terceros.

## Reglas de trabajo

1. **Presenta la secuencia antes de comenzar.** Identifica la petición, el contexto
   disponible, los entregables existentes y la fase de entrada. Indica qué fases
   se abordarán y en qué orden. Si el usuario exige aprobación previa del plan,
   espérala antes de ejecutar la primera fase.
2. **Trabaja una fase a la vez.** Produce, revisa y presenta solo los entregables
   de la fase actual. No ejecutes anticipadamente fases posteriores. Compartir un
   archivo de referencia no convierte varias etapas en una sola fase.
3. **Prepara la entrega.** Lee los [controles comunes](references/controles-comunes.md)
   y la [guía de la web](references/entrega-web.md). Al retomar, lee las fuentes
   del producto y comprueba la última decisión. Usa solo el bloque de referencia
   de la fase actual.
4. **Revisa manualmente antes de entregar.** Contrasta contenido, completitud,
   coherencia y decisiones aprobadas. Presenta qué comprobaste, qué corregiste y
   qué sigue pendiente. Las comprobaciones automáticas son complementarias.
5. **Entrega la web y espera la decisión.** Genera y comprueba la web antes de
   pedir aprobación explícita. Si hay bloqueo, entrega lo disponible y pide la
   decisión que lo resuelve. La aprobación de una fase permite
   iniciar únicamente la siguiente fase acordada. Silencio, paso del tiempo,
   aprobación del plan general o aprobación de otra versión no la sustituyen.
   Si se piden cambios, aplícalos dentro de la fase y vuelve a revisar y solicitar
   aprobación. Si una respuesta es ambigua respecto de la aprobación, aclárala.
6. **Protege las decisiones aprobadas.** Ante un hallazgo que las afecte, explica
   el impacto y propone la modificación. Espera su aprobación antes de adoptarla
   o continuar trabajo que dependa de ella. Sigue el protocolo de cambios de los
   controles comunes.

## Secuencia y condiciones de avance

El orden es: visión → descubrimiento → PRD → backlog candidato → priorización →
MVP → plan de ejecución. El alcance inicial es candidato; la priorización informa
el alcance del MVP y ambos informan el plan. La aprobación conserva los supuestos
como supuestos: no convierte una hipótesis en un hecho confirmado.

Todas las etapas requieren revisión manual, ausencia de bloqueos para la
siguiente y aprobación explícita de la versión presentada. Las condiciones de la
tabla son adicionales a ese control común. La tabla describe el recorrido
completo; para entradas parciales aplica la adaptación descrita más abajo.

| Etapa | Entradas necesarias | Actividades y entregables | Condición específica para avanzar |
|---|---|---|---|
| P1. Visión | Problema inicial, usuarios y contexto de negocio; restricciones conocidas. | Delimitar problema, usuarios, propuesta de valor, objetivos, métricas, restricciones y alcance inicial. | Problema y valor comprensibles; objetivos observables; límites y supuestos visibles. |
| P2. Descubrimiento | Visión aprobada y evidencias disponibles, aunque sean insuficientes. | Analizar necesidades y alternativas; registrar hallazgos, hipótesis y riesgos; diseñar experimentos y sus reglas de decisión. | Distinguir lo respaldado de lo supuesto; definir qué debe validarse antes de comprometer construcción y cómo resolverlo. |
| P3. PRD | Visión y descubrimiento aprobados, incluidas sus incertidumbres. | Definir contexto, objetivos, exclusiones, recorridos, requisitos funcionales y no funcionales, aceptación, métricas, dependencias y preguntas abiertas. Evaluar seguridad, privacidad, accesibilidad e integraciones cuando corresponda. | Requisitos identificados y verificables, relacionados con objetivos o restricciones justificadas; incertidumbres críticas resueltas o aisladas del compromiso de construcción. |
| P4. Backlog candidato | PRD aprobado y contexto técnico disponible. | Derivar épicas e historias con requisitos de origen, aceptación y dependencias. Añadir features cuando ayuden y estimaciones preliminares solo con base suficiente. | Trabajo trazable y con suficiente detalle para comparar alternativas; distinguir candidatos, investigación pendiente y trabajo preparado para ejecución. |
| P5. Priorización | Backlog candidato, objetivos, evidencias, restricciones e información disponible sobre esfuerzo. | Elegir un método adecuado; justificar orden y compensaciones según valor, evidencia, esfuerzo, riesgo y dependencias. | Orden defendible; datos ausentes visibles; obligaciones y dependencias compatibles con la selección posterior. |
| P6. MVP | Prioridades aprobadas, hipótesis principales, recorridos y restricciones de capacidad conocidas. | Seleccionar el alcance mínimo que entregue valor y permita aprender; explicitar inclusiones, exclusiones, métricas y decisiones según resultados. | Recorrido completo, dependencias y calidad esencial cubiertos; éxito, fracaso y resultado inconcluso definidos o pendientes bloqueantes antes de lanzar. |
| P7. Plan de ejecución | MVP y prioridades aprobados; capacidad, responsables y dependencias disponibles. | Definir fases, hitos, entregables, roles, validaciones, criterios de lanzamiento y revisión de resultados; refinar el trabajo próximo. | Plan coherente y viable al nivel de certeza disponible; diferenciar previsiones y compromisos, con pendientes que impiden comprometer fechas o lanzar. |

## Referencias y precedencia

La secuencia P1–P7 gobierna el proceso. Los archivos agrupan temas y conservan
sus nombres para mantener los enlaces; sus números no indican el orden de
ejecución. Las referencias desarrollan las etapas y aplican las reglas centrales
y los controles comunes.

| Etapa actual | Referencia que se debe leer | Bloque que se debe aplicar |
|---|---|---|
| P1. Visión | [Visión y descubrimiento](references/fase-1-vision-descubrimiento.md) | 1.1, visión y propósito. |
| P2. Descubrimiento | [Visión y descubrimiento](references/fase-1-vision-descubrimiento.md) | 1.2 y 1.3, evidencias, necesidades, alternativas y validación. |
| P3. PRD | [Alcance y requisitos](references/fase-2-alcance-requisitos.md) | 2.1, PRD. |
| P4. Backlog candidato | [Backlog](references/fase-3-backlog-jerarquico.md) | Desglose proporcional al contexto. |
| P5. Priorización | [Priorización y planificación](references/fase-4-priorizacion-planificacion.md) | 4.1, selección y aplicación del método. |
| P6. MVP | [Alcance y requisitos](references/fase-2-alcance-requisitos.md) | 2.2, alcance y validación del MVP. |
| P7. Plan de ejecución | [Priorización y planificación](references/fase-4-priorizacion-planificacion.md) | 4.2 y 4.3, hitos, entrega próxima, validación y lanzamiento. |

Para comprobar cómo se conectan las etapas, consulta el
[ejemplo breve](references/ejemplo-conectado.md) solo cuando sea útil o se solicite.
Es una ilustración ficticia: no es evidencia del producto del usuario ni sustituye
sus decisiones o las aprobaciones entre fases.

## Adaptación del alcance y del detalle

- Si se pide un entregable aislado o existe trabajo previo, entra en esa etapa:
  comprueba sus entradas y registra qué materiales aportados se toman como base.
  Esos materiales pueden servir como antecedentes equivalentes sin crear ni
  aprobar retrospectivamente todas las fases anteriores. Explicita sus carencias.
  No rehagas automáticamente las etapas anteriores ni declares aprobados
  documentos cuya aceptación no conste. Pregunta si su estado resulta crítico.
- Para una mejora pequeña, utiliza secciones breves y tablas compartidas. Para
  varios perfiles, integraciones, equipos o riesgos relevantes, amplía el detalle
  necesario. Explica brevemente la profundidad elegida. No omitas controles por
  reducir documentación; usa «no aplica» con motivo cuando corresponda.
- Desglosa el backlog lo suficiente para priorizar; detalla aceptación y tareas
  del trabajo próximo a ejecutarse. Las iniciativas lejanas pueden permanecer
  como épicas. No impongas features, personas, mapas de empatía, trimestres o
  sprints cuando no aporten información útil.
- Si faltan datos, aplica el tratamiento de incertidumbre de los controles
  comunes. Sin capacidad o estimaciones fundamentadas, entrega secuencia e hitos
  condicionados; no conviertas esa previsión en un compromiso de fechas.

## Formato y cierre

1. Guarda el contenido completo de la fase y su revisión manual según la
   [guía de la web](references/entrega-web.md). Las plantillas Markdown orientan
   el contenido. Mantén una única fuente por versión y deriva de ella cada formato.
2. Ejecuta [generar_web.py](scripts/generar_web.py) y verifica el resultado.
   La entrega es el `index.html` acumulativo, también para una fase aislada.
   Comparte el archivo local. La publicación externa requiere petición expresa.
3. En el chat enlaza la web, identifica fase, versión y estado, resume la
   revisión y señala la decisión pendiente. Sigue el cierre de los controles
   comunes. Pide aprobación de la versión para pasar a la fase acordada o
   aprobación final si termina el encargo. Detente tras la pregunta.
4. Al recibir aprobación explícita, registra su referencia y regenera la web
   antes de avanzar. Tras la última aprobación, entrega el enlace actualizado
   y cierra el encargo.
