"""Orquestador: tema -> informe completo de las tres Moiras + registro."""
from . import cloto, laquesis
from .atropos import Registro
import os

def analizar(tema, registro=None, con_web=True, horizonte="", criterio=""):
    hilo = cloto.hilar(tema, con_web=con_web)
    medida = laquesis.medir(tema, hilo)
    entrada = None
    if registro is not None:
        entrada = registro.registrar(tema, medida["probabilidad"],
                                     horizonte=horizonte, criterio=criterio)
    return {"tema": tema, "cloto": hilo, "laquesis": medida, "registro": entrada}

def informe_texto(inf):
    m, h = inf["laquesis"], inf["cloto"]
    lineas = [f"# TheMoiras — {inf['tema']}", "",
              f"**Probabilidad calibrada: {m['probabilidad']:.0%}** "
              f"(clase {m['clase']}, tasa base {m['tasa_base']:.0%}, "
              f"baseline tonto {m['baseline_tonto']:.0%})", "",
              "## Cloto hila (señales)"]
    lineas += [f"- [{x['tipo']}] {x['texto']} ({x['fuente']})" for x in h["hechos"]] or ["- Sin señales."]
    lineas += ["", "## Láquesis mide (escenarios)"]
    lineas += [f"- {e['nombre']}: {e['probabilidad']:.0%}" for e in m["escenarios"]]
    lineas += [f"- Medidores: {m['medidores']}", "",
               "## Abogado del diablo", m["abogado_del_diablo_texto"], "",
               "## Señales a vigilar"]
    lineas += [f"- {s}" for s in m["senales_a_vigilar"]]
    lineas += ["", "## Qué cambiaría la predicción", m["que_cambiaria"]]
    if inf.get("registro"):
        r = inf["registro"]
        lineas += ["", f"## Átropos corta\nRegistrada #{r['id']} · hash {r['hash'][:16]}… · {r['fecha']}"]
    return "\n".join(lineas)
