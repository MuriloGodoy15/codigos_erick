from modelo.perfil import Perfil
from modelo.competencias import Competencia
from modelo.avaliacao import Avaliacao

def main():
    print("\n=== Sistema Avançado de Análise Linear de Candidatos ===\n")

    pesos = Competencia({
        "formacao": 2,
        "experiencia": 3,
        "certificacoes": 4,
        "hard_skills": 5,
        "soft_skills": 2
    }).vetor_pesos()

    avaliador = Avaliacao(pesos)

    candidatos = [
        Perfil("Ana", 8, 7, 6, 9, 8),
        Perfil("Bruno", 7, 9, 8, 6, 9),
        Perfil("Carla", 9, 5, 7, 8, 7)
    ]

    resultados = []

    for c in candidatos:
        score = avaliador.calcular_pontuacao(c)
        resultados.append((c.nome, score))

    resultados.sort(key=lambda x: x[1], reverse=True)

    print("=== Ranking Final dos Candidatos ===")
    for nome, score in resultados:
        print(f"{nome}: {score}")

if __name__ == "__main__":
    main()
