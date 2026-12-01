
class Aluno:
    def __init__(self, nome, notas):
        self.nome = nome
        self.notas = notas

    def media_aluno(self):
        return sum(self.notas) / len(self.notas)


class Turma:
    def __init__(self, nome):
        self.nome = nome
        self.alunos = []

    def adicionar_aluno(self, aluno):
        self.alunos.append(aluno)

    def listar_alunos(self):
        return [aluno.nome for aluno in self.alunos]

    def media_turma(self):
        if not self.alunos:
            return 0

        return sum(aluno.media_aluno() for aluno in self.alunos) / len(self.alunos)

    def melhor_aluno(self):
        if not self.alunos:
            return None

        return max(self.alunos, key=lambda aluno: aluno.media_aluno())

    def exibir_turma(self):
        print(f"Turma: {self.nome}")
        print("Alunos:")

        for aluno in self.alunos:
            print(f"- {aluno.nome} (Média: {aluno.media_aluno():.2f})")

        print(f"Média da turma: {self.media_turma():.2f}")

        melhor = self.melhor_aluno()

        if melhor:
            print(f"Melhor aluno: {melhor.nome} (Média: {melhor.media_aluno():.2f})")
        else:
            print("Nenhum aluno na turma.")


turma1 = Turma("Turma A")

aluno1 = Aluno("João", [8.5, 7.0, 9.0])
aluno2 = Aluno("Maria", [9.0, 8.5, 9.5])

turma1.adicionar_aluno(aluno1)
turma1.adicionar_aluno(aluno2)

turma1.exibir_turma()
