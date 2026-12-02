---
name: "video-documental-remotion"
description: "Crea vídeos documentales o explicativos cortos (noticias, ciencia, tecnología) con Remotion: motion graphics en SVG, voz TTS en español, subtítulos sincronizados y música sintetizada. Úsala cuando Romy pida un vídeo documental, explicativo o de noticia generado por código."
---

# Vídeo documental con Remotion

Produce un MP4 terminado (por defecto 1920×1080, 30 fps) a partir de un tema o noticia, sin edición manual. Entrega siempre: el MP4, `scripts/narracion.md`, `README.md` y el proyecto comprimido sin `node_modules`.

Romy quiere entender las decisiones: en el README y en el resumen final explica cada concepto técnico usado y por qué se eligió.

## Orden de trabajo

El orden importa: **hechos → audio → frames de prueba → render → verificación**.

### 1. Verificar los hechos
- Si el vídeo trata una noticia o datos reales, búscalos en la web antes de animar nada. No inventes cifras.
- Separa lo confirmado de lo que afirma una empresa o parte interesada. Lo segundo se rotula en pantalla ("según la empresa") y nunca se presenta como demostrado.
- Toda recreación lleva un rótulo tipo "Ilustración estilizada · no a escala".
- Si añades un dato que el usuario no dio, dilo en el resumen final con su fuente.

### 2. Comprobar el entorno
- `node -v`, `ffmpeg`, y un Chrome (`google-chrome` o similar). Remotion intenta descargar su propio navegador; si la red lo bloquea, pasa `--browser-executable=<ruta de Chrome>`.
- `npm i remotion @remotion/cli react react-dom typescript @types/react`.
- Tipografía: usa una fuente instalada (`fc-list`), p. ej. Inter. No dependas de Google Fonts si la red está restringida.

### 3. Guion y audio primero
El audio define los tiempos; el vídeo se adapta a él.

- Guarda el guion en `scripts/narracion.json`: por segmento, `id`, `ventana` [inicio, fin] en segundos, `inicio` de la voz, `tts` (texto para la voz) y `subtitulos` (líneas de ≤ 45 caracteres).
- El texto `tts` puede diferir del subtítulo: escribe fonéticamente los nombres extranjeros ("Impósibol Métals") y los números en letras; el subtítulo muestra la forma correcta.
- **TTS**: Piper funciona sin API. Binario: release `2023.11.14-2` de `github.com/rhasspy/piper` (`piper_linux_x86_64.tar.gz`). Voces en español descargables desde GitHub: release `v0.0.2`, `voice-es-carlfm-x-low.tar.gz` (estable, 16 kHz, dominio público). Las voces `mls_*` dieron duraciones erráticas: evítalas. Si hay acceso a Hugging Face o a un TTS mejor, úsalo.
- Uso: `echo "texto" | piper -m voz.onnx --length_scale 1.12 --sentence_silence 0.45 -f salida.wav`.
- Un script `scripts/build-audio.mjs` debe: sintetizar cada segmento, medir su duración con `ffprobe`, **fallar si no cabe en su ventana**, y escribir `src/subtitulos.json` repartiendo la duración real entre las líneas en proporción a sus caracteres.
- **Música**: sintetízala con FFmpeg (`aevalsrc` con senoidales graves moduladas lentamente + `anoisesrc` marrón filtrado + eco). Es original y no tiene problemas de licencia.
- **Mezcla**: coloca cada voz con `adelay`, y atenúa la música bajo la voz con `sidechaincompress`. Salida `public/audio/mezcla.wav` de la duración exacta del vídeo.
- Si no hay ningún TTS disponible: entrega versión con subtítulos y música, y explica qué falta.
- No puedes escuchar el resultado: dilo en el resumen final y describe la voz con honestidad.

### 4. Estructura del proyecto
```
src/theme.ts          paleta, fuente, tamaño, límites de escenas (ESCENAS) y SOLAPE
src/util.ts           ip() = interpolate con clamp + easing; azar() = random(semilla)
src/components/       piezas reutilizables (personaje/objeto principal, fondo, partículas, Subtitulos, Marco)
src/scenes/           una escena por archivo; recibe su frame local como prop
src/Documental.tsx    <Sequence> por escena + fundido cruzado + Marco + Subtitulos
src/Root.tsx, index.ts
scripts/              narracion.json, build-audio.mjs, render.sh
```

### 5. Reglas de animación
- Todo es **función pura del frame**. Nada de `Math.random()`, `Date`, `setTimeout` ni transiciones CSS: Remotion captura cada frame por separado.
- Dibuja con SVG y CSS. La "cámara" es un `transform: scale/translate` sobre un contenedor.
- Evita `feGaussianBlur` y filtros grandes: ralentizan mucho. Usa gradientes radiales para los brillos.
- En SVG, si usas un objeto de props compartido (`{...linea}`) no pongas ahí `fill`, o pisará el `fill` del elemento.
- Fundido entre escenas: cada `<Sequence>` dura `SOLAPE` (15) frames más; la escena siguiente entra con opacidad 0→1 encima.
- Sincroniza los momentos clave (contadores, palabras que aparecen) con los tiempos reales de `subtitulos.json`, no con estimaciones.
- Nunca dejes un instante vacío en una transición interna: comprueba el frame intermedio.
- Reserva la franja inferior (≈ 150 px) para subtítulos y la superior (≈ 110 px) para el rótulo de capítulo.
- Cada escena debe tener movimiento continuo (deriva de cámara, partículas, oscilación): nada de diapositivas estáticas.

### 6. Frames de prueba antes de renderizar
- `npx remotion still src/index.ts <Id> /tmp/f.jpg --frame=N --image-format=jpeg` en 2–3 momentos por escena, incluidos los de más contenido y las transiciones.
- Júntalos con `ffmpeg ... xstack` en una hoja de contactos y **mírala**. Corrige solapamientos de texto, elementos fuera de cuadro y huecos.
- `npx tsc --noEmit` detecta errores reales (p. ej. props duplicadas).

### 7. Render por escenas
- Un archivo por escena con los mismos ajustes: `npx remotion render src/index.ts <Id> output/tramos/tmp-N.mp4 --frames=A-B --muted --props='{"conAudio":false}' --codec=h264 --crf=18 --pixel-format=yuv420p --concurrency=2`. Renombra a `escena-N.mp4` solo si terminó bien.
- Une con el demuxer concat y `-c copy`; añade el audio con `-map 0:v -map 1:a -c:v copy -c:a aac -t <duración> -movflags +faststart`.
- Si un render puede superar 10 minutos, lanza las escenas en llamadas separadas.
- Para cambiar una escena, vuelve a renderizar solo su tramo.

### 8. Verificar y entregar
- `ffprobe -count_frames`: duración exacta, número de frames, resolución, fps, pista de audio.
- Extrae frames del MP4 final y revísalos.
- `scripts/narracion.md`: guion con los tiempos reales de voz y subtítulos.
- `README.md`: cómo reproducir, por qué cada decisión técnica, tabla "quiero cambiar X → dónde", límites conocidos y fuentes.
- Resumen final breve: qué se entrega, límites reales (calidad de voz, precisión de subtítulos, qué es ilustrativo) y datos añadidos con su fuente.