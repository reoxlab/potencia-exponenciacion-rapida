# Potencia y exponenciación rápida · v1.0.0

Se verificó en Magi el HEAD de producción `40bd70a8a931470bacdb555239883861122c46a5` de la rama `dev`. El commit siguiente incorpora únicamente este informe. Se obtiene su identificador con `git log -1 --format=%H -- INFORME.md`, dado que incluirlo en el propio archivo modificaría el identificador.

## Medición

Se ejecutó `python3 src/potencia/potencia.py`. Cada función registra una entrada por multiplicación ejecutada. Se compararon los enteros completos con el resultado de `pow` de Python. En la tabla 1 se indican los conteos de las dos funciones.

**Tabla 1. Multiplicaciones medidas en Magi.**

| Potencia | Resultado verificado | Lineal | Rápida |
|---|---:|---:|---:|
| 2¹⁰ | 1.024 | 10 | 6 |
| 2¹⁰⁰ | Coincide con pow | 100 | 10 |
| 2¹⁰⁰⁰ | Coincide con pow | 1.000 | 16 |
| 3¹⁵ | 14.348.907 | 15 | 8 |

En la tercera fila de la tabla 1 se cuentan 10 cuadrados, incluido el de la llamada con exponente 1. Al regresar se ejecutan otros 6 productos, correspondientes a los exponentes impares 1, 3, 7, 15, 31 y 125. Se usaron los conteos medidos en lugar de los valores de referencia del SPEC. La última fila se utilizó como control fuera de pantalla.

## Verificación del archivo

Se generó el vídeo con `python3 -m src.potencia.render`, Pillow, NumPy, Montserrat variable y FFmpeg. Se empleó Pillow para dibujar directamente los cuadros sin ventana. La música original sintetizada en la función `musica` se dedica al dominio público mediante CC0 1.0.

- `pytest -q` dio 19 passed.
- MD5 del MP4 `aee86be96b8e411b0916d73dc813c7c3`.
- Se midió con `ffmpeg -i video/*mp4 -vn -af volumedetect -f null -` un volumen medio de −20,0 dB y un máximo de −5,6 dB, sin recorte.

Se obtuvo la siguiente salida de ffprobe para las pistas y el contenedor.

```text
stream|codec_name=h264|width=1080|height=1920|r_frame_rate=30/1|duration=45.000000|nb_frames=1350
stream|codec_name=aac|sample_rate=48000|r_frame_rate=0/0|duration=45.000000|nb_frames=2111
format|duration=45.000000
```

Se revisaron los cuadros decodificados a los 0, 6, 22, 30, 39 y 43,5 s. Se comprobó que la portada coincide con el cuadro 900. El fragmento fijo de cinco líneas se extrae de la función medida. La tarjeta aparece por primera vez en el cuadro 1.260, al contar desde cero.

## Alcance y publicación

Se representa el avance relativo de cada cálculo. La escala de los dos arcos corresponde al exponente inicial. Para 1.000 productos se agrupan varios incrementos por fotograma, dado que en los 12 s de contraste caben 360 cuadros. El árbol tiene una rama porque se hace una llamada por nivel. Los tiempos de animación carecen de significado como medición de rendimiento.

Los textos quedan sujetos a revisión de Francisco. El enlace público propuesto para YouTube queda pendiente de validación. Solo se dispuso del remoto privado y no se creó un repositorio público. Queda pendiente la programación por el agente principal de publicación. La integración de automatizaciones disponible permite consultar y actualizar tareas existentes, sin opción de crear los tres encargos nuevos. Las fechas previstas corresponden al 19 de febrero de 2027 a las 19:00 para Facebook y YouTube y a las 19:15 para X, y al 19 de marzo a las 19:00 para Instagram y Threads, hora de la Ciudad de México.
