# Entrega web por fase

El usuario trabaja en el chat y recibe una web local. Tú gestionas las fuentes,
la revisión y la generación. Conserva el idioma y los identificadores del producto.

## Preparar o retomar un producto

En el espacio de trabajo usa `productos/<nombre-corto>/` o la ruta indicada por
el usuario. Elige un nombre de carpeta estable. Comprueba si ya existe y a qué
producto corresponde antes de escribir. Usa carpetas distintas para iniciativas
distintas. Guarda la información del producto fuera de la carpeta de la skill.

Crea `producto.json` en UTF-8. Ejemplo de inicio ficticio:

```json
{
  "nombre": "Mis solicitudes",
  "descripcion": "Consulta del estado y del siguiente paso de una solicitud interna.",
  "actual": "P1"
}
```

`actual` identifica la fase que debe abrirse, incluida una fase aislada o reabierta.
Al retomar, lee este archivo, la versión numérica más alta de cada fase trabajada
y las decisiones pertinentes. Contrasta el estado con la última aprobación del
chat o acta aportada. Si solo tienes un documento previo o una web antigua, úsalo
como antecedente y registra lo que se conoce de su versión y aceptación.

## Redactar la fase

Crea `P1-v1.md`, `P2-v1.md`, etc., únicamente para la fase en curso.
El nombre determina fase y versión. El título, estado, versión, resumen, base y
aprobación se muestran automáticamente. Vuelca el contenido de la plantilla de
la fase desde el primer apartado relevante. Evita repetir esos metadatos.

Encabezado de texto plano con **una línea por campo**, una línea vacía y el cuerpo.
Ejemplo abreviado de una fase bloqueada:

```markdown
Estado: bloqueada
Resumen: Falta concretar quién necesita consultar el estado de una solicitud.
Base: Petición inicial de consulta interna. Sin datos de uso.

## Problema y usuarios

**PRO-01 · Supuesto.** Las consultas de estado generan esperas. Falta saber si la dificultad está en quien solicita o en quien atiende.

## Revisión

- **Cobertura.** Se ha identificado la tarea. Falta delimitar el rol para redactar la propuesta de valor.
- **Coherencia.** PRO-01 se mantiene como supuesto. Se ha retirado una atribución del problema al solicitante sin respaldo.
- **Verificación.** Producto debe confirmar el rol y aportar un caso de consulta para definir la métrica. Bloquea el paso a descubrimiento.
```

- `Estado` admite `en elaboración`, `en revisión`, `bloqueada`, `requiere revalidación`
  o `aprobada`. Escribe `Resumen` con la conclusión o decisión principal y `Base`
  con entradas, fuentes y versiones concretas.
- Solo al recibir aprobación explícita para la versión presentada, cambia el
  estado a `aprobada` y añade una línea `Aprobación: <referencia breve al mensaje
  o acta, con fecha si consta>` antes de la línea vacía. Mantén el cuerpo intacto.
- Admite títulos `##`, `###` y `####`, párrafos, listas de un nivel (`-` o `1.`),
  tablas con barras exteriores y separador `|---|---|`, `**negrita**`, código
  entre acentos graves y enlaces `[fuente](https://...)` o `[RF-01](#p3)` a fases
  existentes. Separa los bloques con una línea vacía. Usa una línea por fila
  y evita barras verticales dentro de las celdas. El HTML se muestra como texto.
- El último apartado debe llamarse exactamente `## Revisión`. Adapta el cierre
  de los [controles comunes](controles-comunes.md). Incluye las comprobaciones
  razonadas, correcciones, pendientes, sus efectos, acciones y responsables.
  Formula la pregunta de aprobación en el chat para que la web siga siendo
  válida al registrar la respuesta.

## Generar, verificar y entregar

Desde la raíz del proyecto, sustituye la ruta de ejemplo por la del producto.
Si la skill reside en otra ubicación, resuelve el script respecto a `SKILL.md`.

```sh
python3 .agents/skills/gestion-producto/scripts/generar_web.py productos/mis-solicitudes
```

El [generador](../scripts/generar_web.py) usa Python 3.8 o posterior y la
[plantilla local](../assets/plantilla.html). Escribe `index.html` en la carpeta
del producto con el contenido y los estilos integrados. Las fases sin documento
quedan inactivas. Los enlaces `#p1` a `#p7` abren las fases disponibles.

1. Ejecuta el comando tras cada presentación, corrección, bloqueo, revalidación
   o aprobación, incluida la final. Edita las fuentes y vuelve a generar.
2. Comprueba que la fase activa, versión, estado, tablas, referencias y revisión
   coinciden con las fuentes. Revisa también que las fases anteriores sigan
   disponibles. Si falla la generación, corrige el diagnóstico y repite.
   Si el entorno impide crear la web, identifica el bloqueo y qué versión queda
   disponible antes de solicitar una decisión sobre el contenido.
3. Enlaza el archivo generado y resume el cierre en el chat. La navegación,
   la búsqueda y la impresión son de lectura. Las aprobaciones se registran
   desde la respuesta del usuario.

## Corregir y reabrir

- Para cambiar el contenido ya presentado crea la versión siguiente, por ejemplo
  `P3-v2.md`. Conserva las versiones anteriores. Retira del nuevo documento la
  aprobación anterior y revisa sus enlaces y decisiones. La web muestra la
  última versión de cada fase y permite desplegar las anteriores aprobadas.
- Ante un hallazgo que afecte a decisiones aprobadas, aplica el protocolo de
  cambios de los controles comunes. Añade a `producto.json` el campo opcional
  `"revalidar": {"P3": "DEC-02 · Cambia la regla de acceso", "P4": "HU-01 depende de RF-01"}`.
  Incluye solo las fases realmente afectadas y explica el impacto concreto.
  Así se ve el aviso sin editar la versión aprobada. Regenera la web.
- Aprobado el cambio propuesto, prepara una nueva versión de la primera fase
  afectada, actualiza `actual` y retira solo su aviso de `revalidar` cuando la
  nueva versión esté en revisión. Las demás conservan su aviso hasta su turno.
  Solicita la aprobación de cada nueva versión antes de retomar el trabajo dependiente.
