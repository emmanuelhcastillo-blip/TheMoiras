"""CLOTO — hila señales. Hechos atómicos con fuente, sin opinar.
Rumor marcado como rumor. Búsqueda web opcional y degradable:
sin red, trabaja solo con el texto del usuario y lo dice."""
import re, json, urllib.request, urllib.parse
from datetime import datetime, timezone

PALABRAS_RUMOR = ("rumor", "dicen que", "supuestamente", "presuntamente",
                  "fuentes anónimas", "sin confirmar", "allegedly", "reportedly")
PALABRAS_CERTEZA = ("confirmado", "oficial", "datos", "según", "anunció",
                    "publicó", "registró", "confirmed", "official")

def _ahora():
    return datetime.now(timezone.utc).isoformat()

def extraer_hechos(texto, fuente="usuario"):
    """Divide el texto en hechos atómicos clasificados hecho/rumor/opinión."""
    frases = [f.strip() for f in re.split(r"(?<=[.!?])\s+|\n+", texto) if len(f.strip()) > 12]
    hechos = []
    for f in frases[:40]:
        baja = f.lower()
        if any(p in baja for p in PALABRAS_RUMOR):
            tipo = "rumor"
        elif any(p in baja for p in PALABRAS_CERTEZA) or re.search(r"\d", f):
            tipo = "hecho"
        else:
            tipo = "afirmacion"
        hechos.append({"texto": f, "tipo": tipo, "fuente": fuente, "fecha": _ahora()})
    return hechos

def buscar_web(consulta, max_resultados=5, timeout=6):
    """Búsqueda degradable vía DuckDuckGo HTML. Sin red -> lista vacía + aviso."""
    try:
        q = urllib.parse.quote_plus(consulta[:200])
        req = urllib.request.Request(
            f"https://html.duckduckgo.com/html/?q={q}",
            headers={"User-Agent": "TheMoiras/0.1 (forecasting research)"})
        html = urllib.request.urlopen(req, timeout=timeout).read().decode("utf-8", "ignore")
        titulos = re.findall(r'class="result__a"[^>]*>(.*?)</a>', html, re.S)
        resumenes = re.findall(r'class="result__snippet"[^>]*>(.*?)</a>', html, re.S)
        limpiar = lambda s: re.sub(r"<[^>]+>", "", s).strip()
        return [{"texto": limpiar(t) + " — " + limpiar(r), "tipo": "hecho",
                 "fuente": "web:duckduckgo", "fecha": _ahora()}
                for t, r in list(zip(titulos, resumenes))[:max_resultados]]
    except Exception as e:
        return [{"texto": f"[sin búsqueda web: {type(e).__name__}]", "tipo": "aviso",
                 "fuente": "cloto", "fecha": _ahora()}]

def hilar(tema, con_web=True):
    hechos = extraer_hechos(tema)
    if con_web:
        hechos += buscar_web(tema)
    return {"tema": tema, "hechos": hechos,
            "n_hechos": sum(1 for h in hechos if h["tipo"] == "hecho"),
            "n_rumores": sum(1 for h in hechos if h["tipo"] == "rumor")}
