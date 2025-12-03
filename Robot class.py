# Define a Robot class
class Robot:
    def __init__(self, name):
        self.name = name

    def introduce(self):
        print(f"Hello, my name is {self.name}.")

# Create robot objects
robot1 = Robot("Tom")
robot2 = Robot("Jerry")

# Robots introduce themselves
robot1.introduce()
robot2.introduce()
