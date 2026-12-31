import unittest
from unittest.mock import MagicMock

from consulta import consultar


class ConsultaTest(unittest.TestCase):
    def setUp(self):
        self.fichas = {("A", 42): {"nome": "A/42"}, ("B", 42): {"nome": "B/42"}}
        self.vinculos = {("ana", "A"), ("bia", "B")}

    def ler(self, usuario, empresa, contato=42):
        return consultar(usuario, empresa, contato,
                         vinculos=self.vinculos, fichas=self.fichas)

    def test_mesmo_id_em_duas_empresas(self):
        self.assertEqual(self.ler("ana", "A"), (200, {"nome": "A/42"}))
        self.assertEqual(self.ler("bia", "B"), (200, {"nome": "B/42"}))
        self.assertEqual(self.ler("bia", "B", 99), (404, None))

    def test_sem_vinculo_ou_empresa_trocada(self):
        self.fichas = MagicMock()
        for pessoa in ("ana", "sem-vinculo"):
            for numero in (42, 99):
                self.assertEqual(self.ler(pessoa, "B", numero), (403, None))
        self.assertEqual(self.fichas.mock_calls, [])

    def test_revogacao_imediata(self):
        self.assertEqual(self.ler("ana", "A")[0], 200)
        self.vinculos.remove(("ana", "A"))
        self.assertEqual(self.ler("ana", "A"), (403, None))
