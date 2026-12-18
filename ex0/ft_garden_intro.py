#!/usr/bin/env python3

class Plant:
    def __init__(self: Plant, name: str, height: int, age: int):
        self.name = name
        self.height = height
        self.age = age


def main():
    plant: Plant = Plant("rose", 25, 30)
    print("=== Welcome to My Garden ===")
    print("Plant: {}".format(plant.name.capitalize()))
    print("Height: {}cm".format(plant.height))
    print("Age: {} days".format(plant.age))
    print()
    print("=== End of Program ===")


if __name__ == "__main__":
    main()
