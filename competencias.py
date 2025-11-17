class Competencia:
    def __init__(self, pesos=None):
        if pesos is None:
            pesos = {
                "formacao": 1,
                "experiencia": 1,
                "certificacoes": 1,
                "hard_skills": 1,
                "soft_skills": 1
            }
        self.pesos = pesos

    def vetor_pesos(self):
        return list(self.pesos.values())
