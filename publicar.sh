#!/bin/bash
# Publica el sitio: trae lo nuevo, guarda tus cambios y los sube a GitHub.
# Netlify los detecta y publica solo (~1 min).
cd "$(dirname "$0")"
git add -A
git commit -m "Actualización del sitio — $(date '+%Y-%m-%d %H:%M')" || echo "(sin cambios locales nuevos)"
git pull --rebase origin main || { echo "⚠️  Conflicto al sincronizar — avísale a Claude"; exit 1; }
git push origin main
