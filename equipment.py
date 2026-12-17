
class Equipment:
    def __init__(self, name, equipment_type, model, status):
        self.name = name
        self.equipment_type = equipment_type
        self.model = model
        self.status = status

    def display(self):
        print(f"Название: {self.name}")
        print(f"Тип: {self.equipment_type}")
        print(f"Модель: {self.model}")
        print(f"Состояние: {self.status}")
        print("-" * 30)


class EquipmentRegistry:
    def __init__(self):
        self.equipment = []

    def add_equipment(self, item):
        self.equipment.append(item)
        print("Оборудование добавлено!")

    def show_equipment(self):
        if not self.equipment:
            print("Список оборудования пуст.")
            return

        for item in self.equipment:
            item.display()


if __name__ == "__main__":
    registry = EquipmentRegistry()

    computer = Equipment(
        "Компьютер №1",
        "Компьютер",
        "HONOR",
        "Исправен"
    )

    printer = Equipment(
        "Принтер №1",
        "Принтер",
        "HP",
        "Исправен"
    )

    registry.add_equipment(computer)
    registry.add_equipment(printer)

    print("\nСписок оборудования:")
    registry.show_equipment()
