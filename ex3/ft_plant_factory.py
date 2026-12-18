#!/usr/bin/env python3

class Plant:
    def __init__(self: Plant, name: str, height: float, days: float):
        self.name = name
        self.height = height
        self.days = days

    def show(self: Plant) -> None:
        print("{}:  {}cm, {} days old"
              .format(self.name.capitalize(),
                      round(self.height, 2),
                      self.days))

    def grow(self: Plant):
        self.height += .3

    def age(self: Plant):
        self.days += 1


class Factory:
    def create(self, plant: tuple[str, float, float]) -> Plant:
        newPlant: Plant = Plant(plant[0], plant[1], plant[2])
        print("Created: ", end="")
        newPlant.show()
        return newPlant


def main():
    data: tuple[tuple[str, float, float], ...] = (("rose", 25, 30),
                                                  ("oak", 200, 365),
                                                  ("cactus", 5, 90),
                                                  ("sunflower", 80, 45),
                                                  ("fern", 15, 120))
    plants: list[Plant] = []
    factory: Factory = Factory()
    print("=== Plant Factory Output ===")
    for plant in data:
        plants.append(factory.create(plant))


if __name__ == "__main__":
    main()
