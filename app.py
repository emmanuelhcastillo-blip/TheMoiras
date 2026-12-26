#!/usr/bin/env python3
"""TheMoiras web local — solo biblioteca estándar, sin claves ni pagos.
Uso: python3 app.py [puerto]  ->  http://localhost:8765"""
import json, os, sys
from http.server import BaseHTTPRequestHandler, HTTPServer
from urllib.parse import urlparse, parse_qs
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from moiras.informe import analizar, informe_texto
from moiras.atropos import Registro

BASE = os.path.dirname(os.path.abspath(__file__))
REG = Registro(os.path.join(BASE, "datos", "registro.jsonl"))
HTML = open(os.path.join(BASE, "web", "index.html"), encoding="utf-8").read()

class H(BaseHTTPRequestHandler):
    def log_message(self, *a): pass
    def _json(self, obj, code=200):
        cuerpo = json.dumps(obj, ensure_ascii=False).encode()
        self.send_response(code); self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(cuerpo))); self.end_headers()
        self.wfile.write(cuerpo)
    def do_GET(self):
        ruta = urlparse(self.path).path
        if ruta == "/":
            cuerpo = HTML.encode()
            self.send_response(200); self.send_header("Content-Type", "text/html; charset=utf-8")
            self.send_header("Content-Length", str(len(cuerpo))); self.end_headers()
            self.wfile.write(cuerpo)
        elif ruta == "/api/registro":
            self._json({"entradas": REG.entradas, "cadena_valida": REG.verificar_cadena(),
                        "calibracion": REG.calibracion()})
        else:
            self._json({"error": "no encontrado"}, 404)
    def do_POST(self):
        ruta = urlparse(self.path).path
        datos = json.loads(self.rfile.read(int(self.headers.get("Content-Length", 0))) or b"{}")
        if ruta == "/api/analizar":
            tema = (datos.get("tema") or "").strip()
            if not tema:
                return self._json({"error": "tema vacío"}, 400)
            inf = analizar(tema, registro=REG, con_web=bool(datos.get("web", True)),
                           horizonte=datos.get("horizonte", ""), criterio=datos.get("criterio", ""))
            inf["informe"] = informe_texto(inf)
            self._json(inf)
        elif ruta == "/api/resolver":
            e = REG.resolver(int(datos["id"]), bool(datos["ocurrio"]))
            self._json(e or {"error": "no existe o ya resuelta"}, 200 if e else 404)
        else:
            self._json({"error": "no encontrado"}, 404)

if __name__ == "__main__":
    puerto = int(sys.argv[1]) if len(sys.argv) > 1 else 8765
    print(f"TheMoiras en http://localhost:{puerto}")
    HTTPServer(("127.0.0.1", puerto), H).serve_forever()
