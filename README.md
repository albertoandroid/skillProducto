# Skill Gestión de producto

`$gestion-producto` convierte una idea en un plan de ejecución. Desde la primera
fase recibes **una web del producto** con las decisiones, sus motivos y las
preguntas abiertas. Cada revisión actualiza el mismo archivo.

[Ver la web de ejemplo · Mis solicitudes](ejemplo-producto.html)

## Empieza en el chat

1. Abre esta carpeta como proyecto en Codex. Para usar la skill en otro proyecto,
   copia la carpeta completa [gestion-producto](.agents/skills/gestion-producto/)
   en `.agents/skills/` dentro de ese proyecto. El generador usa Python 3.8 o
   posterior y su biblioteca estándar.
2. Escribe `$gestion-producto` y describe la iniciativa. Puedes copiar este mensaje
   y adaptarlo.

   > Usa $gestion-producto para definir y planificar un portal de reservas de salas de reunión.
   > El equipo de recepción gestiona las reservas por correo y recibe peticiones
   > para la misma sala a la misma hora. Queremos que cada empleado pueda comprobar
   > la disponibilidad antes de reservar. Queremos crear una Web de Reservas de salas de reunión con su backend.
   > Empieza por la visión y entrégame la web al cerrar cada fase. 

3. Abre el enlace que te devuelva Codex y revisa la fase. Puedes responder
   «Apruebo P1 v1, continúa con el descubrimiento» o «En P1 incluye al equipo de
   recepción como usuario y enséñame la nueva versión».
4. Si falta una decisión crítica, responde a la pregunta de desbloqueo. Cada
   aprobación permite pasar a la siguiente fase acordada. Al aprobar la última,
   recibirás la web con el estado final actualizado.

## Qué encontrarás en la web

| Fase | Pregunta que ayuda a resolver |
|---|---|
| P1 · Visión | ¿Para quién resolvemos qué problema y cómo mediremos la mejora? |
| P2 · Descubrimiento | ¿Qué sabemos, qué suponemos y cómo lo comprobaremos? |
| P3 · PRD | ¿Qué requisitos debe cumplir el producto y cómo se verifican? |
| P4 · Backlog candidato | ¿Qué historias, tareas e investigaciones hacen falta? |
| P5 · Priorización | ¿Qué conviene abordar primero y por qué? |
| P6 · MVP | ¿Cuál es la versión mínima que aporta valor y permite aprender? |
| P7 · Plan de ejecución | ¿Qué hitos, responsables y condiciones de lanzamiento se proponen? |

El menú activa las fases a medida que se documentan. Cada una muestra su versión,
estado, fuentes y revisión. Pulsa `/` o **Buscar en el producto** para localizar
una palabra o un identificador como `HU-01`. **Imprimir** reúne las versiones
vigentes de todas las fases disponibles.

## Otros puntos de partida

**Preparar solo un PRD** con documentación existente

> Usa $gestion-producto únicamente para P3. Toma como base la visión y las
> entrevistas que adjunto. Señala las dudas que afecten a los requisitos
> y entrégame el PRD en la web.

**Continuar en otro chat** a partir de las fuentes guardadas

> Usa $gestion-producto y retoma productos/reservas-de-salas/. Comprueba la última
> versión, las aprobaciones y los pendientes antes de continuar.

**Revisar una decisión anterior**

> Usa $gestion-producto. Ahora también podrán reservar proveedores externos.
> Identifica las decisiones afectadas y muéstrame el cambio propuesto en la web.

## Dónde se guarda el producto

Por defecto, cada iniciativa tiene su carpeta en `productos/`. Para el ejemplo
de reservas, la primera entrega tendría esta estructura.

```text
productos/reservas-de-salas/
├── index.html
├── producto.json
└── P1-v1.md
```

- **Para leer o compartir**, abre `index.html` en un navegador. Funciona sin
  conexión ni servidor. El archivo incluye también las versiones aprobadas
  anteriores que puedes desplegar al final de cada fase.
- **Para seguir trabajando**, conserva la carpeta completa. `producto.json`
  identifica el producto y la fase activa. Los archivos como `P1-v1.md` y
  `P1-v2.md` guardan el contenido y la revisión de cada versión.

Codex regenera la web durante el flujo. Si editas las fuentes a mano, ejecuta
este comando desde la raíz del proyecto con la ruta de tu iniciativa.

```sh
python3 .agents/skills/gestion-producto/scripts/generar_web.py productos/reservas-de-salas
```

El [formato de las fuentes](.agents/skills/gestion-producto/references/entrega-web.md)
describe los campos, los enlaces entre fases y el historial de aprobaciones. La
[definición de la skill](.agents/skills/gestion-producto/SKILL.md) contiene los
criterios para avanzar en cada fase.
