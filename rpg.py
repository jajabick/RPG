class ValidatedStat:
    def __init__(self, min_val=0, max_val=100):
        self.min = min_val
        self.max = max_val

    def __set_name__(self, owner, name):
        self.name = name
        self.key = "_" + name

    def __get__(self, instance, owner):
        if instance is None:
            return self
        if self.key not in instance.__dict__:
            instance.__dict__[self.key] = self.min
        return instance.__dict__[self.key]

    def __set__(self, instance, value):
        old = value

        if not isinstance(value, (int, float)):
            value = self.min
            print(f"⚠️ {self.name} არ შეიძლება იყოს {old}, დაყენდა {value}")

        if value < self.min:
            value = self.min
            print(f"⚠️ {self.name} არ შეიძლება იყოს {old}, დაყენდა {value}")

        if value > self.max:
            value = self.max
            print(f"⚠️ {self.name} არ შეიძლება იყოს {old}, დაყენდა {value}")

        instance.__dict__[self.key] = value


class Character:
    health = ValidatedStat()
    mana = ValidatedStat()
    experience = ValidatedStat(0, 1000)

    def __init__(self, name):
        self.name = name
        self.level = 1
        self.health = 100
        self.mana = 50
        self.experience = 0

    def __str__(self):
        return self.name + " (Level " + str(self.level) + ")"

    def display_stats(self):
        print("===" , self , "===")
        print("Health:", self.health)
        print("Mana:", self.mana)
        print("Experience:", self.experience)

    def gain_experience(self, amount):
        self.experience += amount
        while self.experience >= 100:
            self.experience -= 100
            self.level_up()

    def level_up(self):
        self.level += 1
        self.health += 20
        self.mana += 10
        print(self.name, "ახლა", self.level, "დონეზეა!")

    def take_damage(self, dmg):
        self.health -= dmg
        if self.health < 0:
            self.health = 0
        print(self.name, "მიიღო", dmg, "ზიანი! Health:", self.health)

    def heal(self, amount):
        self.health += amount
        print(self.name, "განიკურნა", amount, "ერთეულით! Health:", self.health)

    def is_alive(self):
        if self.health > 0:
            return True
        return False


class Warrior(Character):
    strength = ValidatedStat()
    defense = ValidatedStat()

    def __init__(self, name):
        super().__init__(name)
        self.strength = 10
        self.defense = 8

    def power_attack(self):
        if self.mana < 10:
            return 0
        self.mana -= 10
        return self.strength * 2


class Mage(Character):
    intelligence = ValidatedStat()
    spell_power = ValidatedStat()

    def __init__(self, name):
        super().__init__(name)
        self.intelligence = 10
        self.spell_power = 8

    def cast_fireball(self):
        if self.mana < 15:
            return 0
        self.mana -= 15
        return self.spell_power * 3


class Rogue(Character):
    agility = ValidatedStat()
    stealth = ValidatedStat()

    def __init__(self, name):
        super().__init__(name)
        self.agility = 10
        self.stealth = 8

    def backstab(self):
        if self.mana < 5:
            return 0
        self.mana -= 5
        return self.agility * 1.5


warrior = Warrior("Conan")
mage = Mage("Gandalf")
rogue = Rogue("Ezio")

print(warrior.power_attack())
print(mage.cast_fireball())
print(rogue.backstab())

warrior.gain_experience(150)
warrior.display_stats()

warrior.take_damage(30)
warrior.heal(20)
print(warrior.is_alive())

warrior.strength = 200
warrior.health = -10

print("Strength:", warrior.strength)
print("Health:", warrior.health)
