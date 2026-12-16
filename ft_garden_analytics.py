#!/usr/bin/env python3

class Plant:
    def __init__(self: Plant, name: str, height: float, age: float) -> None:
        self.set_name(name)
        self.set_height(height)
        self.set_age(age)
        self.set_usage_show(0)
        self.set_usage_age(0)
        self.set_usage_grow(0)

    def show(self: Plant) -> None:
        self.set_usage_show(self.get_usage_show() + 1)
        print("{}: {}cm, {} days old"
              .format(self.get_name().capitalize(),
                      round(self.get_height(), 2),
                      round(self.get_age())))

    def set_usage_show(self: Plant, usage: int) -> None:
        self.__usage_show = usage

    def get_usage_show(self: Plant) -> int:
        return self.__usage_show

    @staticmethod
    def is_over_a_year(age: float):
        print("Is {} days more than a year? -> {}"
              .format(round(age), (age > 365)))

    def set_height(self: Plant, height: float):
        if height > 0:
            self.__height = height

    def get_height(self: Plant) -> float:
        return self.__height

    def set_name(self: Plant, name: str):
        self.__name = name

    def get_name(self: Plant) -> str:
        return self.__name

    def set_age(self: Plant, age: float):
        if age > 0:
            self.__age = age

    def get_age(self: Plant) -> float:
        return self.__age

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

    def grow(self: Plant):
        self.set_usage_grow(self.get_usage_grow() + 1)
        self.set_height(self.get_height() + .3)

    def set_usage_grow(self: Plant, usage: int) -> None:
        self.__usage_grow = usage

    def get_usage_grow(self: Plant) -> int:
        return self.__usage_grow

    def age(self: Plant):
        self.set_usage_age(self.get_usage_age() + 1)
        self.set_age(self.get_age() + 1)

    def set_usage_age(self: Plant, usage: int) -> None:
        self.__usage_age = usage

    def get_usage_age(self: Plant) -> int:
        return self.__usage_age

    def stats(self: Plant):
        print("[statistics for {}]"
              .format(self.get_name().capitalize()))
        print("Stats: {} grow, {} age, {} show"
              .format(self.get_usage_grow(),
                      self.get_usage_age(),
                      self.get_usage_show()))


class Flower(Plant):
    def __init__(self: Flower,
                 name: str, height: float, age: float, color: str):
        super().__init__(name, height, age)
        self.set_has_bloomed(False)
        self.set_color(color)

    def set_has_bloomed(self: Flower, should_bloom: bool):
        self.__has_bloomed = should_bloom

    def get_has_bloomed(self: Flower):
        return self.__has_bloomed

    def set_color(self: Flower, color: str):
        self.__color = color

    def get_color(self: Flower) -> str:
        return self.__color

    def grow(self: Flower):
        super().grow()
        self.set_height(round(self.get_height() * 1.5))
        self.set_has_bloomed(True)
        print("[asking the {} to bloom]".format(self.get_name()))

    def show(self: Flower):
        super().show()
        print("Color: {}".format(self.get_color()))
        if self.get_has_bloomed():
            print("{} is blooming beautifully!"
                  .format(self.get_name().capitalize()))
        else:
            print("{} has not bloomed yet"
                  .format(self.get_name().capitalize()))


class Tree(Plant):
    def __init__(self: Tree,
                 name: str, height: float, age: float, diameter: float):
        super().__init__(name, height, age)
        self.set_diameter(diameter)
        self.set_usage_shade(0)

    def set_diameter(self: Tree, diameter: float):
        if diameter > 0:
            self.__diameter = diameter

    def get_diameter(self: Tree):
        return self.__diameter

    def shade(self: Tree):
        self.set_usage_shade(self.get_usage_shade() + 1)
        print("[asking the {} to produce shade]"
              .format(self.get_name().capitalize()))
        print("Tree {} now produces a shade of {}cm long and {}cm wide."
              .format(self.get_name().capitalize(),
                      round(self.get_height(), 2),
                      round(self.get_diameter(), 2)))

    def set_usage_shade(self: Tree, usage: int) -> None:
        self.__usage_shade = usage

    def get_usage_shade(self: Tree) -> int:
        return self.__usage_shade

    def show(self: Tree):
        super().show()
        print("Trunk diameter: {}cm".format(round(self.get_diameter(), 2)))

    def stats(self: Tree):
        super().stats()
        print("{} shade".format(self.get_usage_shade()))


class Seed(Flower):
    def __init__(self: Seed,
                 name: str,
                 height: float,
                 age: float,
                 color: str,
                 seeds: int):
        super().__init__(name, height, age, color)
        self.set_seeds(seeds)

    def set_seeds(self: Seed, seeds: int):
        if seeds >= 0:
            self.__seeds = seeds

    def get_seeds(self: Seed) -> int:
        return self.__seeds

    def grow(self: Seed):
        super().grow()
        self.age()
        self.set_seeds(self.get_seeds() + 42)

    def age(self: Seed) -> None:
        super().age()
        self.set_age(self.get_age() + 20)

    def show(self: Seed):
        super().show()
        print("Seeds: {}"
              .format(self.get_seeds()))

"""
=== Seed
Sunflower: 80.0cm, 45 days old
Color: yellow
Sunflower has not bloomed yet
Seeds: 0
[make sunflower grow, age and bloom]
Sunflower: 110.0cm, 65 days old
Color: yellow
Sunflower is blooming beautifully!
Seeds: 42
[statistics for Sunflower]
Stats: 1 grow, 1 age, 2 show

=== Anonymous
Unknown plant: 0.0cm, 0 days old
[statistics for Unknown plant]
Stats: 0 grow, 0 age, 1 show
"""

def main():
    print("=== Garden statistics ===")
    print()
    print("=== Check year-old")
    Plant.is_over_a_year(30)
    Plant.is_over_a_year(400)
    print()
    print("=== Flower")
    rose: Flower = Flower("rose", 15., 10., "red")
    rose.show()
    rose.stats()
    rose.grow()
    rose.show()
    rose.stats()
    print()
    print("=== Tree")
    oak: Tree = Tree("oak", 200., 365., 5.)
    oak.show()
    oak.stats()
    oak.shade()
    oak.stats()
    print()
    print("=== Seed")
    sunflower: Seed = Seed("sunflower", 80., 45., "yellow", 0)
    sunflower.show()
    sunflower.grow()
    sunflower.show()
    sunflower.stats()
    print()
    print("=== Anonymous")
    unknown: Plant = Plant("", 5., 10.)
    unknown.show()
    unknown.stats()


if __name__ == "__main__":
    main()
