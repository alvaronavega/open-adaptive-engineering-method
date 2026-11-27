class IntentNormalizer:
    def __init__(self):
        pass

    def normalize(self, user_input: str) -> str:
        """Normalize human intent into structured commands."""
        normalized = user_input.lower().strip()
        
        # Simple mapping - expand as needed
        intent_map = {
            "continue": "CONTINUAR",
            "corrija esse teste e valide": "CORRIGIR E VALIDAR TESTE",
            "rode os testes": "EXECUTAR TESTES"
        }

        return intent_map.get(normalized, "AÇÕES DESCONHECIDAS")

    def classify_intent(self, user_input: str) -> int:
        """Classify intent into three levels."""
        if "corrija" in user_input or "valide" in user_input:
            return 1
        if "continue" in user_input or "próximo" in user_input:
            return 0
        return 2

# Usage
def main():
    normalizer = IntentNormalizer()
    print(normalizer.normalize("continue"))
    print(normalizer.classify_intent("corrija esse teste e valide"))

if __name__ == "__main__":
    main()
