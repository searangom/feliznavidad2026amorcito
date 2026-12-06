# Calendario de adviento

## 1. Prepara los regalos
1. Crea la carpeta `contenido/` junto a `build.py`.
2. Por cada día pon `01.txt` (mensaje) y, si quieres, `01.jpg` (foto). Hasta `25`.
3. Instala y ejecuta:
   ```
   pip install cryptography pillow
   python build.py
   ```
   Te pide la clave (usa una frase larga) y crea la carpeta `datos/` con todo cifrado.
   Puedes volver a ejecutarlo cuando agregues días.

## 2. Sube a GitHub
1. Crea un repo **público** (GitHub Pages gratis lo exige). Ponle un nombre difícil de adivinar.
2. Sube `index.html` y la carpeta `datos/`.
   **No subas `contenido/`**: son tus fotos y mensajes sin cifrar. Agrégala a `.gitignore`.
3. Settings → Pages → Deploy from a branch → `main` / root.
4. Tu link: `https://TU-USUARIO.github.io/NOMBRE-DEL-REPO/`

## 3. Pruébalo
- Abre `tu-link/?dia=25` para ver todo desbloqueado (borra esa línea en `index.html` si no quieres que exista).
- Cada día se abre según la fecha del celular de ella.
