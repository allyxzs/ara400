"""Capturas do ARA 400 Orquestra: demo.gif (4 frames: família completa,
busca 'pulse', categoria Social, linguagem Python) + 3 prints reais.
Copia para ../capturas/ e assets/ (idênticas byte a byte).

Uso: ~/workspace/mazora-run/.venv/bin/python capture.py
"""
import hashlib
import io
import pathlib
import shutil

from PIL import Image
from playwright.sync_api import sync_playwright

ROOT = pathlib.Path(__file__).resolve().parent
CHROME = pathlib.Path.home() / "workspace/mazora-run/chrome-headless-shell-linux64/chrome-headless-shell"
URL = (ROOT / "index.html").as_uri()
OUT = ROOT.parent / "capturas"
ASSETS = ROOT / "assets"
OUT.mkdir(exist_ok=True)
ASSETS.mkdir(exist_ok=True)


def shot(page):
    return Image.open(io.BytesIO(page.screenshot())).convert("RGB")


def save(img, name):
    path = OUT / name
    img.save(path)
    shutil.copyfile(path, ASSETS / name)
    print(name, img.size, hashlib.md5(path.read_bytes()).hexdigest()[:10])


def main():
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path=str(CHROME), args=["--no-sandbox"])
        page = b.new_page(viewport={"width": 1100, "height": 760})
        page.goto(URL)
        page.wait_for_timeout(300)
        frames = [shot(page)]
        save(frames[0], "print-1-familia.png")
        page.evaluate("() => window.Orquestra.buscar('pulse')")
        page.wait_for_timeout(200)
        frames.append(shot(page))
        save(frames[1], "print-2-busca.png")
        page.evaluate("() => { window.Orquestra.limpar(); window.Orquestra.categoria('Social'); }")
        page.wait_for_timeout(200)
        frames.append(shot(page))
        page.evaluate("() => { window.Orquestra.limpar(); window.Orquestra.linguagem('Python'); }")
        page.wait_for_timeout(200)
        frames.append(shot(page))
        save(frames[3], "print-3-python.png")
        gif = OUT / "demo.gif"
        frames[0].save(gif, save_all=True, append_images=frames[1:], duration=1100, loop=0)
        shutil.copyfile(gif, ASSETS / "demo.gif")
        print("demo.gif", hashlib.md5(gif.read_bytes()).hexdigest()[:10])
        b.close()


if __name__ == "__main__":
    main()
