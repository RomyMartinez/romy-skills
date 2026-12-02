---
name: analizar-reel
description: Analiza un reel de Instagram a partir de su enlace. Recupera la transcripción, examina pistas visuales e investiga los recursos mencionados para resumir qué enseña y cómo aprovecharlo.
---

# Analizar un reel de Instagram

## Recuperar la evidencia

Abre el enlace y comprueba que corresponde al reel solicitado. Conserva la URL, el autor si está visible y la descripción del post como contexto. Trabaja en una carpeta temporal propia de ese reel.

- Si hay subtítulos, descarga la pista del idioma original. Con `yt-dlp --no-playlist --list-subs -- "$url"` puedes ver las pistas disponibles. Para recuperar una pista anunciada usa `yt-dlp --no-playlist --skip-download --write-subs --sub-langs "$idioma" -o 'reel.%(ext)s' -- "$url"`. Para una pista automática usa `--write-auto-subs`. Conserva los tiempos y elimina las repeticiones causadas por subtítulos progresivos.
- Si faltan subtítulos o necesitas comprobar algo en pantalla, descarga el vídeo con `yt-dlp --no-playlist -o 'reel.%(ext)s' -- "$url"`. Usa la ruta real del archivo resultante como `$video`. Si falta la transcripción, puedes generarla localmente con `whisper "$video" --model base --task transcribe --output_format srt --output_dir .`. Whisper requiere FFmpeg y puede necesitar descargar el modelo la primera vez. Si hay música sin voz, describe lo observable y recupera el texto en pantalla.
- Examina fotogramas cuando haya una demostración, nombres, comandos o enlaces visibles. Con FFmpeg, `ffmpeg -i "$video" -vf 'fps=1/2' fotograma-%04d.jpg` toma una muestra cada dos segundos. Abre las imágenes y busca el instante preciso de cualquier detalle fugaz con `ffmpeg -ss "$tiempo" -i "$video" -frames:v 1 detalle.jpg`. Contrasta nombres dudosos con el audio y la fuente oficial.
- Si falla una herramienta, aprovecha el reproductor accesible, subtítulos visibles o archivos adjuntos. Si Instagram bloquea el acceso y solo tienes la descripción, identifica esa limitación y pide el vídeo, el audio o los subtítulos para completar el análisis. Marca los fragmentos inaudibles. Atribuye cada dato a la evidencia que realmente pudiste consultar.

Herramientas y requisitos de instalación en sus fuentes oficiales: [yt-dlp](https://github.com/yt-dlp/yt-dlp), [Whisper](https://github.com/openai/whisper) y [FFmpeg](https://ffmpeg.org/).

## Investigar lo que enseña

Parte de las afirmaciones concretas del reel. Identifica los recursos por su nombre exacto, autor o dominio. Si hay varios candidatos, busca una segunda pista antes de atribuir el recurso. Investiga también el contexto que cambie cómo aplicarlo, como un requisito omitido, un cambio de versión o una limitación demostrada.

Si menciona un repositorio, localiza el original y estudia la documentación, los ejemplos y, cuando haga falta, el código que implementa la función mostrada. Busca usos reales en proyectos que lo integren, configuraciones públicas o experiencias de primera mano. Explica qué hizo cada persona, qué resultado documentó y qué parte puede reproducir el usuario. Distingue los ejemplos del mantenedor, las integraciones de terceros y tus propias ideas. Si no encuentras usos independientes verificables, dilo.

## Entregar el resultado

Abre con un resumen que conecte la idea del reel con el hallazgo de la investigación que más ayude a aprovecharla. Atribuye al autor sus afirmaciones y enlaza cerca de cada hallazgo la fuente que lo respalda. Si una prueba externa matiza lo dicho en el vídeo, explica la diferencia y en qué condiciones aplica.

Entrega también la transcripción en el idioma original, en el chat o como archivo enlazado si es larga. Identifica su origen (subtítulos o reconocimiento de voz), conserva las marcas de tiempo disponibles y etiqueta aparte el texto leído en pantalla. Redacta el resumen en el idioma del usuario.

## Cerrar con acciones recomendadas

Termina el mensaje al usuario con una sección titulada **Acciones recomendadas**, después del resumen, las fuentes y la transcripción o su enlace. Pon primero la acción que mejor aproveche lo aprendido. Para cada propuesta, explica qué detalle del reel o de la investigación la justifica y da un primer paso concreto.

Elige según el contenido. Un flujo repetible puede dar pie a crear una skill con una entrada y un resultado definidos. Una demo puede inspirar un proyecto pequeño con una primera prueba. Si conviene estudiar un tema, identifica el concepto y sugiere un ejercicio. Si merece la pena clonar un repositorio, enlaza el original e indica qué ejemplo probar. Si otro agente de Orca encaja con la tarea, comprueba cómo seleccionarlo y sugiere una tarea inicial. Propón otras acciones cuando sean más útiles. Preséntalas como opciones para que el usuario decida cuáles llevar a cabo.
