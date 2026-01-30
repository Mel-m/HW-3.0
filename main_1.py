#1

#сущность: домашний питомец
#поля: имя, вид, возраст, вес, вакцинирован
#поведение: ест, играет, спит

class Pet:

    name: str
    specie: str
    age: int
    weight: float
    has_vaccine: bool

    def __init__(self, name: str, specie: str, age: int, weight: float, has_vaccine: bool):
        self.name = name
        self.specie = specie
        self.age = age
        self.weight = weight
        self.has_vaccine = has_vaccine

    def eat(self, food: str) -> None:
        pass

    def play(self, toy: str) -> None:
        pass

    def sleep(self, place: str) -> None:
        pass

#2

#сущность: артифакт
#поля: материал, историческое значение, сила
#поведение: восстанавливает силу (после ритуала)

class Artifact:

    material = str
    significance = str
    power = float

    def __init__(self, material: str, significance: str, power: float):

        self.material = material
        self.significance = significance
        self.power = power

    def regain_power(self):
        pass



#сущность: дата
#поля: день, месяц, год

class Date:

    day: int
    month: int
    year: int

    def __init__(self, day: int, month: int, year: int):

        self.day = day
        self.month = month
        self.year = year



#сущность: роль в обществе
#поля: роль в обществе, одежда, опыт, артифакт
#поведение: участие в ритуале, передача знаний (обучение последователей)

class Insider:

    role: str
    clothes: str
    experience: int
    artifact: Artifact

    def __init__(self, role: str, clothes: str, experience: int, artifact: Artifact):

        self.role = role
        self.clothes = clothes
        self.experience = experience
        self.artifact = artifact

    def perform_ritual(self, artifact: Artifact) -> None:
        pass

    def teach_disciple(self, disciple: str) -> None:
        pass


#сущность: ритуал
#поля: название, дата, исполнитель, цель
#поведение: достижение результата

class Ritual:

    name: str
    date: Date
    performers: list[Insider]
    purpose: str

    def __init__(self, name: str, date: Date, performers: list[Insider], purpose: str):

        self.name = name
        self.date = date
        self.performers = performers
        self.purpose = purpose

    def give_results(self):
        pass