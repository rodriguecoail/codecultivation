#!/usr/bin/env python3

class Plant:
    def __init__(self: Plant, name: str, height: float, days: float):
        self.name = name
        self.height = height
        self.days = days

    def show(self: Plant):
        print("{}:  {}cm, {} days old"
              .format(self.name.capitalize(),
                      round(self.height, 2), self.days))

    def grow(self: Plant):
        self.height += .3

    def age(self: Plant):
        self.days += 1


def main():
    name: str = "rose"
    height: float = 25
    days: float = 30
    plant: Plant = Plant(name, height, days)
    x: range = range(1, 8)
    print("=== Garden Plant Growth ===")
    plant.show()
    for n in x:
        print("=== Day {} ===".format(n))
        n += 1
        plant.grow()
        plant.age()
        plant.show()
    print("Growth this week:    {}cm".format(round(plant.height - height, 2)))


if __name__ == "__main__":
    main()
