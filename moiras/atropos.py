"""ÁTROPOS — corta. Registro inmutable con cadena de hashes,
resolución, Brier/log score y curva de calibración."""
import json, hashlib, math, os
from datetime import datetime, timezone

def brier(p, ocurrio):
    return (p - (1.0 if ocurrio else 0.0)) ** 2

def log_score(p, ocurrio):
    p = max(1e-6, min(1 - 1e-6, p))
    return -math.log(p if ocurrio else 1 - p)

class Registro:
    def __init__(self, ruta):
        self.ruta = ruta
        os.makedirs(os.path.dirname(ruta) or ".", exist_ok=True)
        self.entradas = []
        if os.path.exists(ruta):
            with open(ruta, encoding="utf-8") as f:
                self.entradas = [json.loads(l) for l in f if l.strip()]

    def _hash(self, entrada, previo):
        datos = json.dumps(entrada, sort_keys=True, ensure_ascii=False) + previo
        return hashlib.sha256(datos.encode()).hexdigest()

    def registrar(self, pregunta, probabilidad, horizonte="", criterio=""):
        previo = self.entradas[-1]["hash"] if self.entradas else "GENESIS"
        e = {"id": len(self.entradas) + 1, "pregunta": pregunta,
             "probabilidad": probabilidad, "horizonte": horizonte,
             "criterio_resolucion": criterio,
             "fecha": datetime.now(timezone.utc).isoformat(),
             "resuelta": False, "ocurrio": None, "previo": previo}
        e["hash"] = self._hash({k: v for k, v in e.items() if k != "hash"}, previo)
        self.entradas.append(e)
        with open(self.ruta, "a", encoding="utf-8") as f:
            f.write(json.dumps(e, ensure_ascii=False) + "\n")
        return e

    def verificar_cadena(self):
        previo = "GENESIS"
        for e in self.entradas:
            if e.get("previo") != previo:
                return False
            copia = {k: v for k, v in e.items() if k != "hash"}
            if self._hash(copia, previo) != e["hash"]:
                return False
            previo = e["hash"]
        return True

    def resolver(self, id_, ocurrio):
        for e in self.entradas:
            if e["id"] == id_ and not e["resuelta"]:
                e["resuelta"], e["ocurrio"] = True, bool(ocurrio)
                e["brier"] = round(brier(e["probabilidad"], ocurrio), 4)
                e["log_score"] = round(log_score(e["probabilidad"], ocurrio), 4)
                return e
        return None

    def calibracion(self):
        res = [e for e in self.entradas if e["resuelta"]]
        if not res:
            return {"resueltas": 0, "brier_medio": None, "bins": {}}
        bins = {}
        for e in res:
            b = int(e["probabilidad"] * 10) * 10
            bins.setdefault(b, []).append(e["ocurrio"])
        return {"resueltas": len(res),
                "brier_medio": round(sum(brier(e["probabilidad"], e["ocurrio"]) for e in res) / len(res), 4),
                "bins": {f"{b}-{b+10}%": {"n": len(v), "ocurrio": round(sum(v)/len(v), 3)}
                         for b, v in sorted(bins.items())}}
