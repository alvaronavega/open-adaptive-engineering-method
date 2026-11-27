import unittest
from toolkit.intent import IntentNormalizer

class TestIntentNormalizer(unittest.TestCase):
    def setUp(self):
        self.normalizer = IntentNormalizer()

    def test_normalize_continue(self):
        self.assertEqual(self.normalizer.normalize("continue"), "CONTINUAR")

    def test_normalize_fix_and_validate(self):
        self.assertEqual(self.normalizer.normalize("corrija esse teste e valide"), "CORRIGIR E VALIDAR TESTE")

    def test_normalize_execute_tests(self):
        self.assertEqual(self.normalizer.normalize("rode os testes"), "EXECUTAR TESTES")

    def test_classify_continue(self):
        self.assertEqual(self.normalizer.classify_intent("continue"), 0)

    def test_classify_fix_and_validate(self):
        self.assertEqual(self.normalizer.classify_intent("corrija esse teste e valide"), 1)

    def test_undefined_action(self):
        self.assertEqual(self.normalizer.normalize("ação desconhecida"), "AÇÕES DESCONHECIDAS")
        self.assertEqual(self.normalizer.classify_intent("ação desconhecida"), 2)

if __name__ == "__main__":
    unittest.main()
