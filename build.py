"""Cifra los regalos de la carpeta contenido/ y los deja en datos/.

Uso:  pip install cryptography pillow
      python build.py

Carpeta contenido/ (por día, con dos dígitos):
    01.txt   -> el mensaje del día 1
    01.jpg   -> la foto del día 1 (jpg, png o webp; opcional)
    ...
    25.txt   -> Navidad
"""
import base64, getpass, io, json, os, sys
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.ciphers.aead import AESGCM
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
from PIL import Image, ImageOps

DIAS = 25
ITER = 200_000  # debe coincidir con index.html


def cifrar(obj, clave, dia):
    salt, iv = os.urandom(16), os.urandom(12)
    key = PBKDF2HMAC(hashes.SHA256(), 32, salt, ITER).derive(f"{clave}:{dia}".encode())
    ct = AESGCM(key).encrypt(iv, json.dumps(obj).encode(), None)
    return base64.b64encode(salt + iv + ct).decode()


def foto(ruta):
    img = ImageOps.exif_transpose(Image.open(ruta)).convert("RGB")
    img.thumbnail((1200, 1200))
    buf = io.BytesIO()
    img.save(buf, "JPEG", quality=80)
    return "data:image/jpeg;base64," + base64.b64encode(buf.getvalue()).decode()


def main():
    clave = getpass.getpass("Clave del calendario: ")
    if clave != getpass.getpass("Repite la clave: "):
        sys.exit("Las claves no coinciden.")
    if len(clave) < 12:
        print("⚠️  Usa una frase larga (12+ caracteres): los archivos son públicos y alguien podría probar claves.")

    os.makedirs("datos", exist_ok=True)
    with open("datos/00.enc", "w") as f:          # sirve para comprobar la clave
        f.write(cifrar({"ok": 1}, clave, 0))

    for d in range(1, DIAS + 1):
        n = f"{d:02d}"
        salida = f"datos/{n}.enc"
        txt = f"contenido/{n}.txt"
        img = next((f"contenido/{n}.{e}" for e in ("jpg", "jpeg", "png", "webp")
                    if os.path.exists(f"contenido/{n}.{e}")), None)
        if not os.path.exists(txt) and not img:
            if os.path.exists(salida):
                os.remove(salida)
            print(f"{n}: vacío")
            continue
        obj = {"msg": open(txt, encoding="utf-8").read().strip() if os.path.exists(txt) else ""}
        if img:
            obj["img"] = foto(img)
        with open(salida, "w") as f:
            f.write(cifrar(obj, clave, d))
        print(f"{n}: listo" + (" (con foto)" if img else ""))


if __name__ == "__main__":
    main()
