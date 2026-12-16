#!/usr/bin/env python3

class Plant:
    def __init__(self: Plant, name: str, height: int, age: int):
        self.name = name
        self.height = height
        self.age = age

    def show(self: Plant):
        print("{}:  {}cm, {} days old".format(self.name.capitalize(),
                                              self.height, self.age))


def main():
    plant1: Plant = Plant("Rose", 25, 30)
    plant2: Plant = Plant("Sunflower", 80, 45)
    plant3: Plant = Plant("Cactus", 15, 120)
    plant1.show()
    plant2.show()
    plant3.show()


if __name__ == "__main__":
    main()
