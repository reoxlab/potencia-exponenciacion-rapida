# SPEC — Potencia y exponenciación rápida v1.0.0

## Contexto

Vídeo Reox Lab de la serie «Piensa recursivo» (5 artículos en
reoxlab.com, 2 por semana): cubre 2 problemas, la potencia (Familia
1, Básicos) y la exponenciación rápida (Familia 2, Divide y
vencerás). Un vídeo, dos artículos lo citan: F2 (Divide y vencerás,
mar 23 mar 2027 19:30) y F1 (Básicos / lineales, mié 24 mar 2027
19:30).

Referencia interna (SOLO en SPEC/README internos, NUNCA en el vídeo
ni en el texto de publicación): serie «Piensa recursivo», plan
`~/workspace/reoxlab/plan-videos-recursividad.md` (§4, V3). Sin reel
original: potencia y exponenciación rápida son problemas clásicos
de recursividad; no hay autor a acreditar ni enlace al original.

Repo: Gitea privado `fpena/potencia-exponenciacion-rapida` + GitHub
público `reoxlab/potencia-exponenciacion-rapida`, rama `dev`. **SIN
CREAR todavía: los repos se crean cuando llegue el turno de este
vídeo en la cola; cada repo nuevo necesita el sí expreso de
Francisco DESPUÉS de su aviso de control de riesgo (la aprobación
general de la serie NO sustituye esos síes por repo).**
**Publicación: viernes 19 de marzo de 2027, 19:00 CST, en las
5 redes** (Facebook, Instagram, Threads, YouTube, X).

## Cifras medidas (re-medir en el repo, no imponer)

El equipo RE-MIDE cada cifra dentro de su propio repo antes de
verificar el render. Las cifras de abajo son la referencia de la
corrida de Magi del 8 dic 2026 (`mediciones-recursividad-ext.py`);
el vídeo publica las de su propia corrida de verificación.

- 2^10 = 1.024: lineal 10 multiplicaciones, rápida 8.
- 2^100: lineal 100 multiplicaciones, rápida 15.
- 2^1000: lineal 1.000 multiplicaciones, rápida 24.
- Potencia lineal: 3^15 = 14.348.907.
- Contar las multiplicaciones de verdad (contador en la función),
  no estimarlas. La versión rápida parte el exponente por la
  mitad (e par → (b²)^(e/2)); esa es la idea honesta, no «hacerlo
  más rápido» en abstracto.

## Entrega

- Vídeo: `potencia-exponenciacion-rapida-9x16-v100.mp4`, **45,0 s
  exactos**, 1080×1920, 30 fps, h264, **con pista de audio real**
  (música propia CC0 1.0, sin voz genérica, sin narración).
- Español en pantalla, valores adimensionales,
  **una cifra por plano**. Coma decimal siempre.
- Sin leyenda de crédito al autor original en el vídeo (no hay
  autor: problemas clásicos).
- Toda función lleva comentario/docstring en español (qué hace,
  parámetros, qué devuelve, lo no obvio).
- Tests en verde (pytest del proyecto).
- Commit en `dev` + push a `origin/dev`. Informe con HEAD, tests,
  md5 del vídeo y números medidos.

## Esqueleto maestro (45 s, guía de marca §2.3)

Capas fijas: logo v2 (gráfico, no solo texto) en cabecera desde el
fotograma 0 junto a `REOX LAB`; pastilla «Simulado con Python»
bajo la cabecera (y ≈ 130–200, NUNCA en la franja inferior);
simulación a cuadro completo 9:16; música propia CC0; zonas seguras
libres. Paleta: vino `#80001E`, dorado `#CCA757`, carbón `#131315`;
Montserrat (DejaVu Sans solo para glifos matemáticos).

1. **0–3 s — Gancho:** los dos contadores de multiplicaciones ya
   corriendo desde el fotograma 0, con la pregunta en grande
   encima (1 línea): «¿1.000 multiplicaciones o 24: el mismo
   resultado?». Cero código.
2. **3–10 s — Referencia:** 2^10: el contador lineal sube de 1 en
   1 hasta 10; el rápido parte el exponente por la mitad y llega
   con 8. Una cifra por plano.
3. **10–20 s — Cambio:** mismo exponente, más grande: 2^100
   (100 contra 15) y 2^1000 (1.000 contra 24); mismo encuadre.
4. **20–24 s — Núcleo técnico:** sobre la simulación, fragmento
   FIJO de 1–6 líneas clave del código real, letra grande, sin
   recortar. Usar líneas reales del código (p. ej. el caso par
   `return rapida(b * b, e // 2)`). El archivo completo queda en
   el repo y enlazado en la descripción.
5. **24–36 s — Contraste:** los dos contadores sobre el mismo
   exponente, misma escala: el lineal sube de 1 en 1, el rápido
   parte por la mitad; se muestra el árbol de llamadas de la
   versión rápida.
6. **36–42 s — Veredicto:** se responde la pregunta inicial con
   los números MEDIDOS: 2^1000 necesita 1.000 multiplicaciones
   lineal y 24 rápida; el resultado es el mismo. Partir el
   exponente por la mitad es la idea.
7. **42–45 s — Tarjeta final (3 s, diseño único):** fondo vino
   `#80001E`, «¡Suscríbete!» en dorado, lema «Ciencia y tecnología
   sin humo» en blanco, `@reoxlab` en dorado. Solo al final.

## Límites y honestidad

- La idea honesta es «partir el exponente por la mitad», no
  «hacerlo más rápido» en abstracto; el vídeo muestra el árbol
  de llamadas de la versión rápida.
- Los conteos de multiplicaciones son medidos por el contador
  del repo, no estimados.

## Render

- Estructura sugerida: `src/potencia/` con el cálculo
  (`potencia.py`: versión lineal y versión rápida con contador de
  multiplicaciones) y el render (pygame 2D: dos contadores
  corriendo a la vez sobre el mismo exponente + árbol de llamadas
  de la versión rápida; la simulación llena el cuadro 9:16).
  Música: sintetizar pista propia CC0 1.0 o reutilizar
  `soundtrack()` de `pong-ia/render.py`.
- Modelo de construcción: todo en Skynet (agy en Skynet construye y
  renderiza directo; el piloto a Magi se abandonó el 8 dic 2026).
- Añadir/actualizar tests: 2^10=1.024 (10 vs 8 mult), 2^100
  (100 vs 15), 2^1000 (1.000 vs 24), 3^15=14.348.907; duración
  45,0 s; 1080×1920; 30 fps; pista de audio presente; primer
  fotograma con los dos contadores corriendo; tarjeta final solo
  en los últimos 3 s; sin texto «Inspirado en» en ningún
  fotograma.

## Verificación antes de entregar

- `ffprobe`: 1080×1920, 30 fps, 45,0 s, pista de audio presente.
- Fotogramas leídos: t≈0 (gancho en movimiento), t≈6
  (referencia, 2^10), t≈22 (núcleo técnico), t≈30 (contraste de
  los dos contadores), t≈39 (veredicto), t≈43,5 (tarjeta).
- `md5sum` del vídeo anotado en el informe.
- `git log --oneline -3` y `git status` limpio tras el push;
  HEAD = origin/dev.
- Crons (SOLO tras verificar, los crea el agente principal):
  IG/Threads el 19 mar 19:00; FB/YT programar el 19 feb 19:00;
  X programar el 19 feb 19:15.
