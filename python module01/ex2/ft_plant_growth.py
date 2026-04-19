#!/usr/bin/env python3

class Plant:

    def __init__(self, name, height, age, evol):
        self.name = name
        self.height = height
        self.age = age
        self.evol = evol

    def show(self):
        print(f"{self.name}: {self.height:.1f}cm, {self.age} days old")

    def up_age(self):
        self.age += 1


    def grow(self):
        self.height += self.evol


def main():
    print("=== Garden Plant Growth ===")
    height = 25
    rose = Plant("Rose", height, 30, 0.8)
#    sunflower = Plant("Sunflower", 80, 45, 1)
#    cactus = Plant("Cactus", 15, 120, 0.2)
    
    for day in range(1, 8):
        rose.up_age()
        rose.grow()
        print(f"=== Day {day} ===")
        rose.show()
    
    print(f"Growth this week: {rose.height - height:.1f}cm")
        
   
if __name__ == "__main__":
    main()
