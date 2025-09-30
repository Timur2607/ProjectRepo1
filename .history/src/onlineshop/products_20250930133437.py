from dataclasses import dataclass

@dataclass
class Product:
    id: int
    name: str
    price: float

CATALOG = [
    Product(1, "Кружка", 9.99),
    Product(2, "Футболка", 19.99),
    Product(3, "Сумка", 24.99),
    Product(4,"Мяч", 23)
]

def get_all():
    return CATALOG

def find(pid: int):
    return next((p for p in CATALOG if p.id == pid), None)