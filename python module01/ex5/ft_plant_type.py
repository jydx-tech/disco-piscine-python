#!/usr/bin/env python3

class Plant:

    def __init__(self, name, height, age):
        self.name = name
        self.height = height
        self.age = age

    def show(self):
        print(f"{self.name}: {self.height:.1f}cm, {self.age} days old")

    def up_age(self, days):
        self.age += 1


    def grow(self, seize):
        self.height += seize


class Flower(Plant):
    def __init__(self, name, height, age, color):
        super().__init__(name, height, age)
        self.color = color
        self.blooming = False

    def bloom(self):
    	self.blooming = True

    def show(self):
        super.show()
        print(f" Color: {color}")
        if self.blooming:
            print(" Rose is blooming beautifully!")
        else:
            print(" Rose has not bloomed yet")



class Tree(plant):
    def __init__(self, name, height, age, trk_diameter)
        


def main():
    print("=== Garden Plant Types ===")
    print("===Flower")
    rose = Plant("Rose", 15, 10, "red")
    print()

    if rose.set_height(25):
        print(f"Height updated: {rose.get_height():.0f}cm")

    if rose.set_age(30):
        print(f"Age updated: {rose.get_age()} days")
    print()

    rose.set_height(-5)
    rose.set_age(-4)
    print()
    rose.show()


if __name__ == "__main__":
    main()
