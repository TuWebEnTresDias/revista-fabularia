# revista-fabularia
Vista previa editorial de Revista Fabularia en GitHub Pages. El sitio es estático y funciona bajo el subdirectorio del repositorio. Las consultas abren los canales públicos de la revista. El sitio no recibe ni guarda datos de visitantes.

Para regenerar las páginas después de actualizar la selección o la estructura, ejecutá `python3 build.py`. Para verla localmente, ejecutá `python3 -m http.server 8080` desde la raíz.

Las diez fichas son presentaciones de archivo con enlace al original. `editorial.json` registra la procedencia de cada nota e imagen y los créditos consultados. El identificador visual y las redes provienen del WordPress de Fabularia. El teléfono comercial coincide entre la ficha de Google Maps y la página de Facebook. El mapa se usó para cotejar el contacto, sin publicar el domicilio. Las fuentes locales tienen sus licencias en `assets/`.

La vista previa incluye `noindex`. Para un lanzamiento definitivo, revisar con la revista qué contenidos y contactos quedan vigentes y configurar la URL final.
