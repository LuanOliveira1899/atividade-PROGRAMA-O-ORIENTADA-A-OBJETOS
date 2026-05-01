class Paciente:
    def __init__(self, nome, idade):
        self.set_nome(nome)
        self.set_idade(idade)

    def set_nome(self, nome):
        self.__nome = nome

    def set_idade(self, idade):
        if idade <= 0:
            raise ValueError("Idade inválida!")
        self.__idade = idade

    def get_nome(self):
        return self.__nome

    def get_idade(self):
        return self.__idade


class Medico:
    def __init__(self, nome):
        self.set_nome(nome)

    def set_nome(self, nome):
        self.__nome = nome

    def get_nome(self):
        return self.__nome


class Medicamento:
    def __init__(self, nome, dose):
        self.set_nome(nome)
        self.set_dose(dose)

    def set_nome(self, nome):
        if not nome:
            raise ValueError("Nome inválido!")
        self.__nome = nome

    def set_dose(self, dose):
        if not dose:
            raise ValueError("Dose inválida!")
        self.__dose = dose

    def get_nome(self):
        return self.__nome

    def get_dose(self):
        return self.__dose


class Consulta:
    def __init__(self, paciente, medico, medicamentos):
        self.paciente = paciente
        self.medico = medico
        self.medicamentos = medicamentos

    def gerar_resumo(self):
        resumo = f"Paciente: {self.paciente.get_nome()}\n"
        resumo += f"Médico: {self.medico.get_nome()}\n"
        resumo += "Medicamentos:\n"

        for m in self.medicamentos:
            resumo += f"- {m.get_nome()} ({m.get_dose()})\n"

        return resumo


paciente = Paciente("Luan", 28)
medico = Medico("Dr. Marcelo Silva")

medicamentos = [
    Medicamento("Paracetamol", "500mg"),
    Medicamento("Ibuprofeno", "200mg")
]

consulta = Consulta(paciente, medico, medicamentos)


print(consulta.gerar_resumo())