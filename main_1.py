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



