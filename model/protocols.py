from abc import ABC, abstractmethod


class Player(ABC):

    @abstractmethod
    def move(self) -> None:
        pass

    @abstractmethod
    def use_weapon(self) -> None:
        pass

    @abstractmethod
    def take_damage(self, damage) -> None:
        pass

    @abstractmethod
    def heal(self) -> None:
        pass

    @abstractmethod
    def wear_armor(self) -> None:
        pass

class Weapon(ABC):
    @abstractmethod
    def use(self) -> None:
        pass

    @property
    @abstractmethod
    def possible_usings(self) -> int:
        pass

    def take_damage(self, damage) -> None:
        pass



class Armor(ABC):
    @abstractmethod
    def be_wore(self) -> None:
        pass




class Barricade(ABC):
    pass

class Enemy(ABC):
    pass


class RigidBody:
    pass