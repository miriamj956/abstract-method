from abc import ABC, abstractmethod

class Games(ABC):
    @abstractmethod
    def play(self):
        pass

    @abstractmethod
    def exit(self):
        pass

class CoD(Games):
    def play(self):
        print("You play the game!")
    def exit(self):
        print("You quit the game!")

class Fortnite(Games):
    def play(self):
        print("you play the game!")
    def lose(self):
        print("you lost the game!")
    def exit(self):
        print("you quit the game!")

obj1 = CoD()
obj1.play()
obj1.exit()

obj2 = Fortnite()
obj2.play()
obj2.lose()
obj2.exit()