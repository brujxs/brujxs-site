# Brujxs Collective — sitio web

Sitio oficial del colectivo: **https://brujxs.mx**

## Cómo funciona

El sitio se genera con `build.py` (estructura, textos, equipo) + `galerias.py`
(fotos y videos de cada ritual). Al correrlo, escribe los `.html` finales:

```bash
python3 build.py
```

No necesita instalar nada: Python 3 a secas.

## Editar lo más común

- **Galerías de rituales** → `galerias.py`: cada fiesta es un bloque con título,
  fecha, portada, fotos `("archivo.jpg","pie ES","pie EN","texto alt")` y videos
  (IDs de Google Drive, o archivos `.mp4` del repo; sufijo `|wide` para video
  horizontal).
- **El equipo** → en `build.py` busca `member(` — nombre, bio ES, bio EN, foto, links.
- **Textos bilingües** → busca `b("texto en español", "text in English")` y edita ambos.
- **Fotos nuevas** → copia el `.jpg` a esta carpeta (≤1400 px de ancho, ~82% de
  calidad) y agrégalo en `galerias.py`.

También puedes editar directo en github.com (lápiz ✏️ → Commit changes), sin
instalar nada.

## Publicar

El sitio está en Netlify conectado a este repo: **todo push a `main` se publica
solo** (~1 min). Si trabajas en tu copia local, usa el script:

```bash
./publicar.sh
```

(trae lo nuevo, guarda tus cambios con fecha y los sube)

## Notas

- La contraseña del sitio se administra en Netlify (Site protection), no en el código.
- Dominio: **brujxs.mx** (DNS en Netlify; registrado en Akky, renovar dic 2027).
- Los videos de galerías que siguen en Google Drive se ven en calidad baja; la
  mejora es comprimirlos (~10 MB) y meterlos al repo como `.mp4`.
