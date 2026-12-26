"""LÁQUESIS — mide. Tasa base primero, medidores independientes,
abogado del diablo obligatorio, baseline tonto siempre presente.
Probabilidades calibradas por construcción: nunca 0 ni 1, encogidas
hacia la tasa base según la cantidad/calidad de evidencia."""
import math, re

# Tasas base de referencia (frecuencia histórica aproximada por clase de evento)
TASAS_BASE = {
    "caida_regimen": 0.05, "cambio_gobierno": 0.18, "protesta_masiva": 0.25,
    "crisis_economica": 0.20, "conflicto_armado": 0.08, "eleccion": 0.50,
    "precio_sube": 0.50, "negocio_sobrevive": 0.55, "generico": 0.30,
}
CLAVES = {
    "caida_regimen": ("dictadura", "régimen", "regimen", "cae", "derroca"),
    "cambio_gobierno": ("gobierno", "presidente", "dimite", "renuncia"),
    "protesta_masiva": ("protesta", "manifestación", "huelga", "calle"),
    "crisis_economica": ("crisis", "recesión", "inflación", "dólar", "precio"),
    "conflicto_armado": ("guerra", "invasión", "militar", "ataque"),
    "eleccion": ("elección", "eleccion", "vota", "gana las"),
    "precio_sube": ("sube", "subirá", "aumenta"),
    "negocio_sobrevive": ("negocio", "empresa", "sobrevive", "quiebra"),
}

def clasificar(tema):
    baja = tema.lower()
    for clase, claves in CLAVES.items():
        if any(c in baja for c in claves):
            return clase
    return "generico"

def _logit(p): return math.log(p / (1 - p))
def _sig(x): return 1 / (1 + math.exp(-x))

def medir(tema, hilo):
    clase = clasificar(tema)
    base = TASAS_BASE[clase]
    n_h, n_r = hilo["n_hechos"], hilo["n_rumores"]
    # Medidor 1: evidencia (hechos empujan, rumores apenas)
    evidencia = _sig(_logit(base) + 0.22 * min(n_h, 8) - 0.05 * min(n_r, 6))
    # Medidor 2: persistencia / baseline tonto (lo más probable es que siga igual)
    persistencia = base
    # Medidor 3: abogado del diablo (argumenta contra el cambio)
    diablo = _sig(_logit(base) - 0.55)
    # Agregación: media ponderada, encogida hacia la base (anti-sobreconfianza)
    cruda = 0.5 * evidencia + 0.3 * persistencia + 0.2 * diablo
    p = 0.65 * cruda + 0.35 * base
    p = max(0.02, min(0.92, p))
    escenarios = [
        {"nombre": "El evento ocurre en el horizonte", "probabilidad": round(p, 3)},
        {"nombre": "Continuidad: no ocurre / sigue igual", "probabilidad": round(1 - p, 3)},
    ]
    return {
        "clase": clase, "tasa_base": base, "baseline_tonto": persistencia,
        "medidores": {"evidencia": round(evidencia, 3),
                      "persistencia": round(persistencia, 3),
                      "abogado_del_diablo": round(diablo, 3)},
        "probabilidad": round(p, 3), "escenarios": escenarios,
        "abogado_del_diablo_texto": (
            "Contra el cambio: la tasa base histórica de esta clase es "
            f"{base:.0%}; la mayoría de los sistemas persisten; sin fractura "
            "de élite, defección coercitiva o gatillo externo verificable, "
            "la inercia gana. Los rumores no cuentan como evidencia."),
        "senales_a_vigilar": [
            "Fractura pública de élite o defección de aparatos coercitivos",
            "Protestas coordinadas en varias ciudades a la vez",
            "Corte o llegada de patrocinador externo (dinero, energía)",
            "Datos oficiales que contradigan la narrativa dominante",
            "Fecha de revisión: 30 días o ante señal mayor",
        ],
        "que_cambiaria": "Evidencia verificable de fractura interna o gatillo "
                         "externo subiría la probabilidad; meses de calma con "
                         "represión funcional la bajarían hacia la tasa base.",
    }
