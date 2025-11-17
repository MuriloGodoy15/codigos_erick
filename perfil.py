class Perfil:
    def __init__(self, nome, formacao, experiencia, certificacoes, hard_skills, soft_skills):
        self.nome = nome
        self.formacao = formacao
        self.experiencia = experiencia
        self.certificacoes = certificacoes
        self.hard_skills = hard_skills
        self.soft_skills = soft_skills

    def vetor_competencias(self):
        return [
            self.formacao,
            self.experiencia,
            self.certificacoes,
            self.hard_skills,
            self.soft_skills
        ]
