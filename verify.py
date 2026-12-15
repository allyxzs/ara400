"""Verificação headless do ARA 400 Orquestra (Playwright).

Uso: ~/workspace/mazora-run/.venv/bin/python verify.py
"""
import pathlib

from playwright.sync_api import sync_playwright

ROOT = pathlib.Path(__file__).resolve().parent
CHROME = pathlib.Path.home() / "workspace/mazora-run/chrome-headless-shell-linux64/chrome-headless-shell"
URL = (ROOT / "index.html").as_uri()
results = []


def check(name, ok, extra=""):
    results.append(bool(ok))
    print(("PASS " if ok else "FAIL ") + name + (f" ({extra})" if extra and not ok else ""))


def main():
    errors = []
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path=str(CHROME), args=["--no-sandbox"])
        page = b.new_page(viewport={"width": 1280, "height": 900})
        page.on("console", lambda m: errors.append(m.text) if m.type == "error" else None)
        page.on("pageerror", lambda e: errors.append(str(e)))
        page.goto(URL)
        ev = lambda expr, arg=None: page.evaluate(f"(a) => {expr}", arg)

        check("sem erros de JS", not errors, "; ".join(errors))
        check("titulo", "ARA 400 Orquestra" in page.title())
        check("99 agentes catalogados", ev("window.Orquestra.AGENTES.length") == 99)
        check("99 cards renderizados", page.locator(".card").count() == 99)
        numeros = ev("window.Orquestra.AGENTES.map(a=>a.n)")
        check("numeros da familia", numeros == [401, 402, 403, 404, 405, 406, 407, 408, 409, 410, 411, 412, 413, 414, 415, 416, 417, 418, 419, 420, 421, 422, 423, 424, 425, 426, 427, 428, 429, 430, 431, 432, 433, 434, 435, 436, 437, 438, 439, 440, 441, 442, 443, 444, 445, 446, 447, 448, 449, 450, 451, 452, 453, 454, 455, 456, 457, 458, 459, 460, 461, 462, 463, 464, 465, 466, 467, 468, 469, 470, 471, 472, 473, 474, 475, 476, 477, 478, 479, 480, 481, 482, 483, 484, 485, 486, 487, 488, 489, 490, 491, 492, 493, 494, 495, 496, 497, 498, 499], str(numeros))
        check("stat agentes", page.inner_text("#st-agentes") == "99")
        check("stat categorias", page.inner_text("#st-categorias") == "10")
        check("stat linguagens", page.inner_text("#st-linguagens") == "6")
        check("Lia 166 px opacos", ev("window.__liaOpacos") == 166, str(ev("window.__liaOpacos")))
        check("busca 'pulse' acha 426", ev("window.Orquestra.buscar('pulse')") == [426])
        check("busca '432' acha Regressa", ev("window.Orquestra.buscar('432')") == [432])
        check("busca vazia de resultado", ev("window.Orquestra.buscar('zzzz')") == [])
        check("estado vazio visivel", page.locator("#vazio").is_visible())
        ev("window.Orquestra.limpar()")
        check("categoria Social = 422,428", ev("window.Orquestra.categoria('Social')") == [422, 428])
        check("categoria Engenharia", ev("window.Orquestra.categoria('Engenharia')") == [402, 403, 404, 405, 406, 407, 408, 409, 410, 412, 413, 414, 415, 416, 417, 418, 419, 425, 429, 430, 431, 432, 433, 434, 435, 436, 437, 438, 439, 440, 441, 442, 443, 444, 445, 446, 447, 448, 449, 450, 451, 452, 453, 455, 457, 458, 459, 461, 462, 463, 464, 465, 466, 467, 468, 469, 470, 496, 497])
        check("categoria Seguranca", ev("window.Orquestra.categoria('Segurança')") == [401, 411, 454, 456, 460, 471, 472, 473, 488])
        ev("window.Orquestra.limpar()")
        check("linguagem Python",
              ev("window.Orquestra.linguagem('Python')") == [405, 409, 411, 414, 416, 423, 425, 426, 429, 431, 432, 436, 439, 442, 444, 447, 449, 452, 454, 457, 461, 466, 470, 473, 476, 478, 483, 486, 490, 493, 497, 499])
        ev("window.Orquestra.limpar()")
        check("linguagem Rust",
              ev("window.Orquestra.linguagem('Rust')") == [407, 418, 438, 446, 459, 463, 465, 469, 480, 487, 495])
        ev("window.Orquestra.limpar()")
        links = ev("[...document.querySelectorAll('a.repo')].map(a=>a.href)")
        check("links dos repos", links == [f"https://github.com/allyxzs/ara{n}" for n in numeros], str(links))
        check("aria-labels nos links", ev("[...document.querySelectorAll('a.repo')].every(a=>a.getAttribute('aria-label'))"))
        check("busca com aria-label", bool(page.get_attribute("#busca", "aria-label")))
        check("chips com aria-pressed", page.locator(".chip[aria-pressed]").count() == 11)
        check("resultado aria-live", page.get_attribute("#resultado", "aria-live") == "polite")
        foco = page.evaluate("""() => { const s=[...document.styleSheets].flatMap(sh=>{try{return [...sh.cssRules]}catch(e){return[]}});
            return s.some(r=>r.selectorText && r.selectorText.includes(':focus-visible')); }""")
        check("foco visivel definido", foco)
        check("sem overflow desktop", ev("document.documentElement.scrollWidth <= 1280"))
        page.set_viewport_size({"width": 390, "height": 844})
        page.wait_for_timeout(200)
        check("sem overflow em 390px", ev("document.documentElement.scrollWidth <= 390"),
              str(ev("document.documentElement.scrollWidth")))
        check("cards empilham no mobile", ev("getComputedStyle(document.querySelector('.grade')).gridTemplateColumns.split(' ').length") == 1)
        b.close()
    print(f"\n{sum(results)}/{len(results)} checks")
    raise SystemExit(0 if all(results) else 1)


if __name__ == "__main__":
    main()
