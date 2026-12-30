# Brujxs Collective — sitio web

Sitio oficial del colectivo: **https://brujxs.netlify.app** (contraseña actual: `brujx-cuerna`).

## Cómo funciona

Todo el sitio se genera con **un solo archivo**: `build.py`. Ahí viven los textos
(en español e inglés), el equipo, las galerías de los rituales y la estructura de
cada página. Al correrlo, escribe los `.html` finales.

```bash
python3 build.py
```

No necesita instalar nada: Python 3 a secas.

## Editar lo más común

- **Textos bilingües**: busca `b("texto en español", "text in English")` y edita ambos.
- **El equipo**: en `build.py` busca `member(` — cada integrante es una llamada con
  nombre, bio ES, bio EN, foto y links.
- **Rituales / galerías**: busca `RITUALES = [` — cada fiesta es un bloque con
  título, fecha, portada, fotos (archivo + pie ES/EN) y videos (IDs de Google
  Drive, o archivos `.mp4` del repo; sufijo `|wide` para video horizontal).
- **Fotos nuevas**: copia el `.jpg` a esta carpeta (≤1400 px de ancho, ~82% de
  calidad) y agrégalo a la lista de su ritual.

## Publicar

El sitio está en Netlify conectado a este repo: **haz push a `main` y se publica
solo** (corre `python3 build.py` y sirve la carpeta).

## Notas

- La contraseña del sitio se administra en Netlify (Site protection), no en el código.
- Dominio previsto: **brujxs.mx** (configurar en Netlify → Domain management cuando se compre).
- Los videos de las galerías que siguen en Google Drive se ven en calidad baja;
  la mejora es comprimirlos (~10 MB) y meterlos al repo como `.mp4`.
