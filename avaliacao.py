class Avaliacao:
    def __init__(self, pesos):
        self.pesos = pesos

    def calcular_pontuacao(self, perfil):
        comp = perfil.vetor_competencias()
        return sum(c * p for c, p in zip(comp, self.pesos))
