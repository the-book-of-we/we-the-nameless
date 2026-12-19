# We The Nameless · Génesis

La edición en español vive aquí. Desde este directorio, con las mismas herramientas que usa [el libro en inglés](../PUBLISH.md), corre los comandos que necesites.

| Comando | Resultado |
| --- | --- |
| `make check` | Coteja los bloques del libro sin compilarlo. |
| `make` o `make genesis` | Genera `01-genesis.pdf` con texto seleccionable. El primero también deja `mistress.pdf` en el modo predeterminado. |
| `make genesis-ebook-release` | Genera `ebook/genesis.epub`, revisa los enlaces y ejecuta EPUBCheck. |
| `make genesis-ebook-check` | Revisa el EPUB existente. |
| `make genesis-kdp` | Genera los dos interiores y sus cubiertas, originales y vectorizados, en `pub/kdp/`. |
| `make genesis-kdp-paperback` o `make genesis-kdp-hardcover` | Genera un solo par. |
| `make genesis-kdp-vectorize` | Retoma la conversión a curvas si ya están los cuatro originales. |
| `make check-release` | Revisa el EPUB y los tres PDF con texto, y coteja el frente de pasta dura con la portada de Kindle. |
| `make desktop` | Comprueba y copia los siete archivos de la edición y una ficha local para KDP al escritorio. Usa `DESKTOP=/otra/ruta` para cambiar el destino. |
| `make cover` | Genera `ebook/genesis-es.jpg` a 300 ppp con el frente de la cubierta de pasta dura. |
| `make illustrations` | Redibuja los mapas, las historietas y los esquemas de Génesis 48. Requiere también Inkscape, ImageMagick, Pillow, pdfcrop, Kalam y Comic Neue. |

Para rehacer el libro completo, `make all genesis-ebook-release genesis-kdp`. El árbol de trabajo en `build/libro/` reúne el manuscrito y las herramientas del original. Los cambios van en los archivos de aquí. El ensamblado solo genera archivos locales.

Edita el texto en `01-genesis/`, incluidos los apócrifos. En cada `\Verse` van, en orden, el número, el hebreo, el versículo en español y el comentario. Los colores y las letras conservan las convenciones del original. La portada interior, los títulos, la guía de colores y los dos avisos de los editores están en `master.tex`. Las notas que citan literalmente la mezcla de escrituras distinguen el comentario de la cita con `\textit{Original}\quad`.

## De dónde salen los versículos

`esp/genesis.txt` conserva el texto de la [Santa Biblia libre Latinoamericano](https://ebible.org/spabll/copyright.htm), de dominio público, en la revisión del 7 de diciembre de 2026. Es un borrador. El [archivo USFM](https://ebible.org/Scriptures/spabll_usfm.zip) da el texto de cada versículo. Aquí guardamos capítulo, versículo y texto en una sola línea, sin etiquetas de morfología, notas de la traducción ni instrucciones de maquetación. El cotejo funciona sin red.

La numeración y el orden del libro siguen al original hebreo. El 2:25 está en `03.tex`. En el capítulo 2 se repiten 6 y 7 en un bloque conjunto, y el 11 reaparece con un juego de palabras. El 32:1 corresponde al 31:55 de la Biblia libre. El resto de ese capítulo va desfasado un versículo. El 49:24 se reparte entre la nota de 24a y el texto de 24b. El cotejo conserva incluso la lectura «se les abrirán» de 3:7.

## Antes de imprimir

El lomo se calcula con el número final de páginas de cada interior. Para comparar el frente de pasta dura con la portada de Kindle, ejecuta `python3 ebook/cover.py --check pub/kdp/01-genesis-cover-fancycover-8.25x11-original.pdf`. El modelo de pasta dura se basa en una plantilla anterior. Si cuentas con las medidas exactas de KDP para la edición que acabas de componer, puedes pasar `PRINT_HARDCOVER_TEMPLATE=/ruta/absoluta/plantilla.json` a Make, como se explica en [las instrucciones de impresión](../PUBLISH.md#hardcover-template).

Para impresión se usa la foto grande del ladrillo y se remuestrea la mandrágora a 300 ppp al ancho del formato más grande. El remuestreo conserva el detalle disponible en el original. Los mapas y las historietas se imprimen sobre blanco.

La descripción y las siete frases de búsqueda propuestas se editan en `esp/kdp.html`. La ficha usa las dimensiones y la paginación de los archivos que vas a subir. No se conecta a la cuenta de Amazon.
