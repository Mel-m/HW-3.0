from __future__ import annotations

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

#3

#сущность: ассортимент
#поля: владелец. товар, стоимость
#поведение: изменить состав, изменить стоимость, изменить количество

class Stock:

    owner: Farmer
    items: list[Item]
    prices: list[float]

    def __init__(self, owner: Farmer, items: list[Item], prices: list[float]):

        self.owner = owner
        self.items = items
        self.prices = prices

    def set_composition(self, new_items: list[Item]):
        self.items = new_items

    def set_prices(self, new_prices: list[float]):
        self.prices = new_prices



#сущность: фермер
#поля: имя, возраст, ассортимент
#поведение: посчитать стоимость, взять деньги, отдать товар, отдать сдачу, проверить ассортимент

class Farmer:

    name: str
    age: int
    stock: Stock

    def __init__(self, name: str, age: int, stock: Stock):

        self.name = name
        self.age = age
        self.stock = stock

    def count_cost(self, items: list[Item], costumer_reputation: int):  #в зависимости от репутации стоимость выше/ниже
        pass

    def receive_payment(self, cost: float):
        pass

    def give_items(self):
        pass

    def give_change(self, change: float):
        pass

    def get_stock(self):
        pass



#сущность: продукт
#поля: наименование, количество, дата изготовления
#поведение: испортиться, изменить количество

class Item:

    name: str
    amount: int
    produce_date: Date

    def __init__(self, name: str, amount: int, produce_date: Date):

        self.name = name
        self.amount = amount
        self.produce_date = produce_date

    def expire(self):
        pass

    def set_amount(self, new_amount: int):
        self.amount = new_amount



#сущность: покупатель
#поля: имя, возраст, пол, предпочтения в товарах, количество денег
#поведение: выбрать товар, принять товар, отдать деньги, получить сдачу

class Customer:

    name: str
    age: int
    gender: str
    preferences: list[str]
    wealth: float

    def __init__(self, name: str, age: int, gender: str, preferences: list[str]):

        self.name = name
        self.age = age
        self.gender = gender
        self.preferences = preferences

    def choose_item(self, items: list[Item]):
        pass

    def pay(self, price: float):
        pass

    def receive_items(self, items: list[Item]):
        pass

    def receive_change(self, change: float):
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
