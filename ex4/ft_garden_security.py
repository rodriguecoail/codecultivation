#!/usr/bin/env python3

class Plant:
    def __init__(self: Plant, name: str, height: float, age: float):
        self.set_name(name)
        self.set_height(height)
        self.set_age(age)

    def show(self: Plant) -> None:
        print("{}: {}cm, {} days old"
              .format(self.get_name().capitalize(),
                      round(self.get_height(), 2),
                      round(self.get_age())))

    def get_height(self: Plant) -> float:
        return self.__height

    def get_name(self: Plant) -> str:
        return self.__name

    def get_age(self: Plant) -> float:
        return self.__age

    def set_height(self: Plant, height: float):
        if height > 0:
            self.__height = height

    def set_name(self: Plant, name: str):
        self.__name = name

    def set_age(self: Plant, age: float):
        if age > 0:
            self.__age = age

    def update_name(self: Plant, name: str):
        msg: str = "name"
        if name:
            self.set_name(name)
            print("{} updated: {}"
                  .format(msg.capitalize(), self.get_name().capitalize()))
        else:
            self.error(msg)

    def update_height(self: Plant, height: float):
        msg: str = "height"
        if height > 0:
            self.set_height(height)
            print("{} updated: {}cm"
                  .format(msg.capitalize(), self.get_height()))
        else:
            self.error(msg)

    def update_age(self: Plant, age: float):
        msg: str = "age"
        if age > 0:
            self.set_age(age)
            print("{} updated: {} days"
                  .format(msg.capitalize(), round(self.get_age())))
        else:
            self.error(msg)

    def update(self: Plant, data: str | float, label: str):
        if label == "name":
            self.update_name(str(data))
        elif label == "age":
            self.update_age(float(data))
        elif label == "height":
            self.update_height(float(data))

    def error(self: Plant, msg: str) -> None:
        print("{}: Error, {} can't be negative"
              .format(self.get_name().capitalize(), msg))
        print("{} update rejected".format(msg.capitalize()))

    def grow_height(self: Plant):
        self.set_height(self.get_height() + .3)

    def grow_age(self: Plant):
        self.set_age(self.get_age() + 1)


class Factory:
    def create(self, plant: tuple[str, float, float]) -> Plant:
        newPlant: Plant = Plant(plant[0], plant[1], plant[2])
        print("Plant created: ", end="")
        newPlant.show()
        return newPlant


def main():
    factory: Factory = Factory()
    print("=== Garden Security System ===")
    plant: Plant = factory.create(("rose", 15., 10.))
    print()
    plant.update(25, "height")
    plant.update(30, "age")
    print()
    plant.update(-25, "height")
    plant.update(-30, "age")
    print()
    print("Current state: ", end="")
    plant.show()


if __name__ == "__main__":
    main()
