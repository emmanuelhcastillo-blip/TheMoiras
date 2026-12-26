# TheMoiras — primera versión funcional (fase 1)

Cloto hila · Láquesis mide · Átropos corta. Pega cualquier tema o noticia y
obtén informe con hechos/rumores, escenarios con probabilidades calibradas,
abogado del diablo, señales a vigilar y registro inmutable con cadena de
hashes puntuado con Brier. Solo biblioteca estándar de Python: sin claves,
sin servicios pagos. Búsqueda web opcional y degradable (sin red, lo dice).

## Uso
```bash
python3 app.py            # http://localhost:8765
python3 -m unittest discover tests -v
```
API: `POST /api/analizar {tema, horizonte, criterio, web}` ·
`GET /api/registro` · `POST /api/resolver {id, ocurrio}`

## Estructura
- `moiras/cloto.py` señales · `laquesis.py` medición · `atropos.py` registro
- `moiras/informe.py` orquestador · `app.py` web local · `web/index.html`
- `godot/` cara Godot 4 para el APK (consume la misma API; exportar APK
  requiere plantilla Android + SDK, fase siguiente)
- `datos/registro.jsonl` registro con hashes (se crea al usar)

## Honestidad
Esto es la fase 1: el motor de medición es heurístico calibrado por
construcción (tasa base + medidores + encogimiento anti-sobreconfianza),
no un oráculo. La credibilidad >80 % se demuestra registrando y puntuando
cientos de predicciones, como mandan las instrucciones. Qwen local, puente
a Muse y vigilancia de señales son fases siguientes.
