import os, sys, tempfile, unittest
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from moiras import cloto, laquesis
from moiras.atropos import Registro, brier, log_score
from moiras.informe import analizar, informe_texto

class TestCloto(unittest.TestCase):
    def test_clasifica_rumor_y_hecho(self):
        h = cloto.extraer_hechos("Según datos oficiales el déficit fue 1600 MW. "
                                 "Dicen que supuestamente habrá un cambio pronto.")
        tipos = [x["tipo"] for x in h]
        self.assertIn("hecho", tipos); self.assertIn("rumor", tipos)
    def test_sin_web_no_explota(self):
        h = cloto.hilar("¿Sube el dólar?", con_web=False)
        self.assertEqual(h["tema"], "¿Sube el dólar?")

class TestLaquesis(unittest.TestCase):
    def test_probabilidad_calibrada_y_escenarios_suman_1(self):
        m = laquesis.medir("¿Se cae la dictadura en 2027?",
                           {"n_hechos": 3, "n_rumores": 1})
        self.assertGreater(m["probabilidad"], 0.02)
        self.assertLess(m["probabilidad"], 0.92)
        self.assertAlmostEqual(sum(e["probabilidad"] for e in m["escenarios"]), 1.0, places=2)
        self.assertIn("abogado_del_diablo", m["medidores"])
        self.assertEqual(m["baseline_tonto"], m["tasa_base"])
    def test_rumores_no_inflan(self):
        a = laquesis.medir("¿Caerá el régimen?", {"n_hechos": 0, "n_rumores": 0})
        b = laquesis.medir("¿Caerá el régimen?", {"n_hechos": 0, "n_rumores": 6})
        self.assertLessEqual(b["probabilidad"], a["probabilidad"] + 0.01)

class TestAtropos(unittest.TestCase):
    def test_cadena_hashes_y_brier(self):
        with tempfile.TemporaryDirectory() as d:
            r = Registro(os.path.join(d, "reg.jsonl"))
            e1 = r.registrar("¿Ocurrirá X?", 0.8)
            r.registrar("¿Ocurrirá Y?", 0.3)
            self.assertTrue(r.verificar_cadena())
            res = r.resolver(e1["id"], True)
            self.assertAlmostEqual(res["brier"], 0.04, places=3)
            self.assertEqual(r.calibracion()["resueltas"], 1)
            # Manipular rompe la cadena
            r.entradas[0]["probabilidad"] = 0.1
            self.assertFalse(r.verificar_cadena())
    def test_scores(self):
        self.assertAlmostEqual(brier(0.5, True), 0.25)
        self.assertGreater(log_score(0.9, False), log_score(0.9, True))

class TestInforme(unittest.TestCase):
    def test_flujo_completo_sin_web(self):
        with tempfile.TemporaryDirectory() as d:
            r = Registro(os.path.join(d, "reg.jsonl"))
            inf = analizar("¿Sobrevive este negocio de Boa Vista el año?",
                           registro=r, con_web=False)
            texto = informe_texto(inf)
            for palabra in ("Cloto", "Láquesis", "Átropos", "Abogado del diablo"):
                self.assertIn(palabra, texto)
            self.assertEqual(len(r.entradas), 1)

if __name__ == "__main__":
    unittest.main()
