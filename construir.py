"""Arma docs/ (lo que publica GitHub Pages) a partir de src/. Uso: python3 construir.py"""
import base64, pathlib

RAIZ = pathlib.Path(__file__).parent
SRC, DOCS = RAIZ / "src", RAIZ / "docs"


def fuente(familia, peso):
    datos = base64.b64encode((SRC / "fuentes" / f"{familia.lower()}-latin-{peso}-normal.woff2").read_bytes()).decode()
    return (f"@font-face{{font-family:{familia};font-weight:{peso};font-display:swap;"
            f"src:url(data:font/woff2;base64,{datos})}}\n")


fuentes = "".join(fuente("Sora", p) for p in (600, 700)) + "".join(fuente("Inter", p) for p in (400, 500, 600, 700))
html = (SRC / "pagina.html").read_text(encoding="utf-8")
html = html.replace("/*ESTILOS*/", fuentes + (SRC / "style.css").read_text(encoding="utf-8"))
html = html.replace("/*CODIGO*/", (SRC / "app.js").read_text(encoding="utf-8"))
(DOCS / "index.html").write_text(html, encoding="utf-8")
print("Listo: docs/index.html")
