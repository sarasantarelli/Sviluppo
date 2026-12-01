import os
import sys
import unittest
from datetime import date

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from campagna import messaggi, regole  # noqa: E402

RADICE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def contatto(**kw):
    base = {
        "id": "x", "nome": "Studio X", "segmento": "commercialista", "comune": "Milano",
        "email": "info@studio.example", "telefono": "", "fonte": "sito", "stato": "da_contattare",
        "ultimo_contatto": "", "solleciti": 0, "note": "",
    }
    base.update(kw)
    return base


class TestRegole(unittest.TestCase):
    def test_senza_fonte_non_si_scrive(self):
        self.assertEqual(regole.motivo_blocco(contatto(fonte=""), set()), "manca la fonte dell'indirizzo")

    def test_optout_per_indirizzo_e_dominio(self):
        self.assertIsNotNone(regole.motivo_blocco(contatto(), {"info@studio.example"}))
        self.assertIsNotNone(regole.motivo_blocco(contatto(), {"studio.example"}))

    def test_privato_escluso(self):
        self.assertIsNotNone(regole.motivo_blocco(contatto(segmento="privato"), set()))

    def test_datore_di_lavoro_mai_contattato(self):
        for nome in ("Sicurezza e Gestioni Srl", "SICUREZZA & GESTIONI", "sicurezza-e-gestioni s.r.l."):
            c = contatto(nome=nome)
            self.assertIsNotNone(regole.motivo_blocco(c, set()))
            self.assertFalse(regole.primo_contatto_possibile(c, set()))
        c = contatto(email="info@sicurezzaegestioni.example")
        self.assertIsNotNone(regole.motivo_blocco(c, set()))
        c = contatto(stato="inviata", ultimo_contatto="2026-12-01", nome="Sicurezza e Gestioni")
        self.assertFalse(regole.sollecito_dovuto(c, date(2026, 12, 20), 5, 1, set()))

    def test_email_non_valida(self):
        self.assertEqual(regole.motivo_blocco(contatto(email="boh"), set()), "email non valida")

    def test_primo_contatto_ok(self):
        self.assertTrue(regole.primo_contatto_possibile(contatto(), set()))

    def test_sollecito_solo_dopo_i_giorni(self):
        c = contatto(stato="inviata", ultimo_contatto="2026-12-01")
        self.assertFalse(regole.sollecito_dovuto(c, date(2026, 12, 5), 5, 1, set()))
        self.assertTrue(regole.sollecito_dovuto(c, date(2026, 12, 6), 5, 1, set()))

    def test_un_solo_sollecito(self):
        c = contatto(stato="inviata", ultimo_contatto="2026-12-01", solleciti=1)
        self.assertFalse(regole.sollecito_dovuto(c, date(2026, 12, 20), 5, 1, set()))
        self.assertTrue(regole.da_chiudere_senza_risposta(c, date(2026, 12, 20), 5, 1))

    def test_limite_giornaliero(self):
        eventi = [{"data": "2026-12-01", "id": str(i), "evento": "inviata"} for i in range(4)]
        self.assertEqual(regole.posti_rimasti(eventi, date(2026, 12, 1), 15), 11)
        self.assertEqual(regole.posti_rimasti(eventi, date(2026, 12, 2), 15), 15)


class TestMessaggi(unittest.TestCase):
    def setUp(self):
        self.config = messaggi.carica_json(os.path.join(RADICE, "config", "campagna.example.json"))
        self.segmenti = messaggi.carica_json(os.path.join(RADICE, "config", "segmenti.json"))
        self.tpl = os.path.join(RADICE, "templates")

    def test_primo_contatto_ha_opt_out_e_firma(self):
        oggetto, corpo = messaggi.componi(contatto(), self.config, self.segmenti, self.tpl, "primo")
        self.assertIn("no grazie", corpo)
        self.assertIn("Santarelli Consulting", corpo)
        self.assertNotIn("$", corpo)
        self.assertNotIn("$", oggetto)

    def test_segmento_sconosciuto_usa_default(self):
        oggetto, _ = messaggi.componi(contatto(segmento="boh"), self.config, self.segmenti, self.tpl, "primo")
        self.assertEqual(oggetto, self.segmenti["default"]["oggetto"])

    def test_sollecito(self):
        oggetto, corpo = messaggi.componi(contatto(), self.config, self.segmenti, self.tpl, "sollecito")
        self.assertTrue(oggetto.startswith("Re:"))
        self.assertIn("no grazie", corpo)


if __name__ == "__main__":
    unittest.main()
