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
        check("11 agentes catalogados", ev("window.Orquestra.AGENTES.length") == 11)
        check("11 cards renderizados", page.locator(".card").count() == 11)
        numeros = ev("window.Orquestra.AGENTES.map(a=>a.n)")
        check("numeros da familia", numeros == [401, 420, 421, 422, 423, 424, 426, 427, 428, 429, 432], str(numeros))
        check("stat agentes", page.inner_text("#st-agentes") == "11")
        check("stat categorias", page.inner_text("#st-categorias") == "8")
        check("stat linguagens", page.inner_text("#st-linguagens") == "3")
        check("emblema proprio presente", ev("window.__emblema === true && !!document.getElementById('emblema')"))
        check("sem sprite da Lia", ev("!document.getElementById('lia') && !document.body.innerHTML.includes('LIA_MAP')"))
        check("busca 'sentinela' acha 401", ev("window.Orquestra.buscar('sentinela')") == [401])
        check("busca 'pulse' acha 426", ev("window.Orquestra.buscar('pulse')") == [426])
        check("busca '432' acha Regressa", ev("window.Orquestra.buscar('432')") == [432])
        check("busca vazia de resultado", ev("window.Orquestra.buscar('zzzz')") == [])
        check("estado vazio visivel", page.locator("#vazio").is_visible())
        ev("window.Orquestra.limpar()")
        check("categoria Social = 422,428", ev("window.Orquestra.categoria('Social')") == [422, 428])
        check("categoria Engenharia = 429,432", ev("window.Orquestra.categoria('Engenharia')") == [429, 432])
        ev("window.Orquestra.limpar()")
        check("linguagem Python = 423,426,429,432",
              ev("window.Orquestra.linguagem('Python')") == [423, 426, 429, 432])
        ev("window.Orquestra.limpar()")
        links = ev("[...document.querySelectorAll('a.repo')].map(a=>a.href)")
        check("links dos repos", links == [f"https://github.com/allyxzs/ara{n}" for n in numeros], str(links))
        check("aria-labels nos links", ev("[...document.querySelectorAll('a.repo')].every(a=>a.getAttribute('aria-label'))"))
        check("busca com aria-label", bool(page.get_attribute("#busca", "aria-label")))
        check("chips com aria-pressed", page.locator(".chip[aria-pressed]").count() == 9)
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
