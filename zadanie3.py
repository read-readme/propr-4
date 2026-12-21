from abc import ABC, abstractmethod


class Character(ABC):
    @abstractmethod
    def attack(self):
        pass


class Weapon(ABC):
    @abstractmethod
    def use(self):
        pass


class Warrior(Character):
    def attack(self):
        print("Warrior")


class Mage(Character):
    def attack(self):
        print("Mage")


class Sword(Weapon):
    def use(self):
        print("sword")


class Staff(Weapon):
    def use(self):
        print("staff")


class GameFactory(ABC):
    @abstractmethod
    def create_character(self) -> Character:
        pass

    @abstractmethod
    def create_weapon(self) -> Weapon:
        pass


class WarriorFactory(GameFactory):
    def create_character(self) -> Character:
        return Warrior()

    def create_weapon(self) -> Weapon:
        return Sword()


class MageFactory(GameFactory):
    def create_character(self) -> Character:
        return Mage()

    def create_weapon(self) -> Weapon:
        return Staff()


def create_player(factory: GameFactory):
    character = factory.create_character()
    weapon = factory.create_weapon()

    character.attack()
    weapon.use()


if __name__ == "__main__":
    warrior_factory = WarriorFactory()
    mage_factory = MageFactory()

    create_player(warrior_factory)
    create_player(mage_factory)