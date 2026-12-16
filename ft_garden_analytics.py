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
    @staticmethod
    def is_over_a_year(age: float):
        print("Is {} days more than a year? -> {}"
              .format(round(age), (age > 365)))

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

    def grow(self: Plant):
        self.set_height(self.get_height() + .3)

    def age(self: Plant):
        self.set_age(self.get_age() + 1)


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

    def bloom(self: Flower):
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

    def set_diameter(self: Tree, diameter: float):
        if diameter > 0:
            self.__diameter = diameter

    def get_diameter(self: Tree):
        return self.__diameter

    def shade(self: Tree):
        print("[asking the {} to produce shade]"
              .format(self.get_name().capitalize()))
        print("Tree {} now produces a shade of {}cm long and {}cm wide."
              .format(self.get_name().capitalize(),
                      round(self.get_height(), 2),
                      round(self.get_diameter(), 2)))

    def show(self: Tree):
        super().show()
        print("Trunk diameter: {}".format(round(self.get_diameter(), 2)))


class Vegetable(Plant):
    def __init__(self: Vegetable,
                 name: str,
                 height: float,
                 age: float,
                 harvest_season: str,
                 nutritional_value: float):
        super().__init__(name, height, age)
        self.set_harvest_season(harvest_season)
        self.set_nutritional_value(nutritional_value)

    def set_nutritional_value(self: Vegetable, nutritional_value: float):
        if nutritional_value >= 0:
            self.__nutritional_value = nutritional_value

    def get_nutritional_value(self: Vegetable):
        return self.__nutritional_value

    def gain_nutritional_value(self: Vegetable):
        self.set_nutritional_value(self.get_nutritional_value() + 1)

    def set_harvest_season(self: Vegetable, harvest_season: str):
        if harvest_season:
            self.__harvest_season = harvest_season

    def get_harvest_season(self: Vegetable):
        return self.__harvest_season

    def grow(self: Vegetable):
        self.set_height(self.get_height() + 1.5)

    def mature(self: Vegetable):
        age: float = self.get_age() * 2
        print("[make {} grow and age for {} days]"
              .format(self.get_name(),
                      round(age)))
        x: range = range(0, int(age))
        for i in x:
            self.grow()
            self.age()
            self.gain_nutritional_value()

    def show(self: Vegetable):
        super().show()
        print("Harvest season: {}"
              .format(self.get_harvest_season().capitalize()))
        print("Nutritional value: {}"
              .format(round(self.get_nutritional_value(), 2)))

"""
=== Flower
Rose: 15.0cm, 10 days old
Color: red
Rose has not bloomed yet
[statistics for Rose]
Stats: 0 grow, 0 age, 1 show
[asking the sunflower to grow and bloom]
Rose: 23.0cm, 10 days old
Color: red
Rose is blooming beautifully!
[statistics for Rose]
Stats: 1 grow, 0 age, 2 show
=== Tree
Oak: 200.0cm, 365 days old
Trunk diameter: 5.0cm
[statistics for Oak]
Stats: 0 grow, 0 age, 1 show
0 shade
[asking the oak to produce shade]
Tree Oak now produces a shade of 200.0cm long and 5.0cm wide.
[statistics for Oak]
Stats: 0 grow, 0 age, 1 show
1 shade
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
    oak.shade()
    oak.stats()
    print()
    print("=== Seed")
    sunflower: Seed = Seed("sunflower", 80., 45., "yellow", 0.)
    sunflower.show()
    sunflower.grow()
    sunflower.show()
    sunflower.stats()
    print()
    print("=== Anonymous")
    unknown: Plant = Vegetable("", 5., 10.)
    tomato.show()
    sunflower.stats()


if __name__ == "__main__":
    main()
