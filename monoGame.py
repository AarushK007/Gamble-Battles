from random import randrange
from copy import deepcopy
from time import sleep
from os import get_terminal_size
#from tqdm import tqdm

sleep_time = 1.5

class Roll:

    def __init__(self: "Roll"):
        self.number = 0 #The number rolled
        self.hit = False #If the hit is successful
        self.block = False #If a block is activated
        self.bonus = 0 #If any bonus damage is applicable

class Fighter:

    def __init__(self: "Fighter", name: str, health: int, probability: float, damage: int):
        self.name: str = name
        self.max_health: int = health
        self.health: int = health
        self.probability: float = probability
        self.damage: int = damage
        self._roll = Roll()
        self.status_effect: dict[str, int] = {"poison": 0, "toxic": 0, "iv": 0}
        self.barrage: dict[int, int] = {}
        self.combo = 0

    def display(self: "Fighter") -> None:
        print(f"{self.name}: {self.health}")

    def is_hit(self: "Fighter", roll: int) -> bool:
        lower = round((1 - self.probability) * 6)
        return roll > lower
    
    def roll(self: "Fighter") -> None:
        self._roll.number = randrange(1, 7)
        self._roll.hit = self.is_hit(self._roll.number)
        self._roll.block = False
        self._roll.bonus = 0

    def bonus_damage(self: "Fighter") -> int:
        return 0

    def block(self: "Fighter") -> bool:
        return False

    def scaling_damage(self: "Fighter") -> bool:
        return False

    def poison(self: "Fighter", opponent: "Fighter") -> list[bool, bool]:
        return [False, False]

    def sawed_off(self: "Fighter") -> bool:
        return False

    def enraged(self: "Fighter") -> bool:
        return False

    def smoke_screen(self: "Fighter", opponent, game) -> bool:
        return 0

    def axecution(self: "Fighter", opponent, game) -> None:
        return None

    def proceed(self: "Fighter") -> None:
        return

    def recoil(self: "Fighter") -> bool:
        return False

    def teleport(self: "Fighter") -> bool:
        return False

    def malpractice(self: "Fighter") -> None:
        return

    def achillean(self: "Fighter") -> int:
        return 0

    def counterattack(self: "Fighter") -> bool:
        return False

    def tuning(self: "Fighter") -> bool:
        return False

    def loop(self: "Fighter", opponent: "Fighter") -> None:
        return

#Season 1 Fighters

class Unarmed(Fighter):

    def __init__(self):
        super().__init__("Unarmed", 100, 1/2, 15)

class Pistol(Fighter):

    def __init__(self):
        super().__init__("Pistol", 100, 5/6, 8)

class Sledgehammer(Fighter):

    def __init__(self):
        super().__init__("Sledgehammer", 100, 1/6, 49)

class GlassCannon(Fighter):

    def __init__(self):
        super().__init__("Glass Cannon", 30, 1, 30)

class Flail(Fighter):

    def __init__(self):
        super().__init__("Flail", 100, 1/2, 10)

    def bonus_damage(self) -> int: #on_roll

        if self._roll.hit and self._roll.number > 4:
            self._roll.bonus = (self._roll.number - 4) * 5

        else:
            self._roll.bonus = 0

class Shield(Fighter):

    def __init__(self):
        super().__init__("Shield", 140, 1/2, 7)

    def block(self) -> bool: #on_roll

        if self._roll.number in [3, 6]:
            self._roll.block = True

        else:
            self._roll.block = False

class Weights(Fighter):

    def __init__(self):
        super().__init__("Weights", 100, 1/2, 10)

    def scaling_damage(self) -> None: #on_roll

        if not self._roll.hit:
            self.damage += 1
            return True
        
        return False

class Vial(Fighter):

    def __init__(self):
        super().__init__("Vial", 100, 1/3, 1)

    def poison(self, opponent: Fighter) -> list[bool, bool]: #on_hit

        poisons = [False, False]

        if self._roll.hit:

            if self._roll.number == 6:
                opponent.status_effect["toxic"] += 1
                poisons[1] = True

            else:
                opponent.status_effect["poison"] += 1
                poisons[0] = True

        return poisons

class Shotgun(Fighter):

    def __init__(self):
        super().__init__("Shotgun", 100, 25, 100)

    def is_hit(self, roll):
        return roll == 1

    def roll(self) -> None:
        self._roll.number = randrange(1, self.probability + 1)
        self._roll.hit = self.is_hit(self._roll.number)
        self._roll.block = False
        self._roll.bonus = 0

    def sawed_off(self) -> bool: #on_damage

        if self.probability > 1:
            self.probability -= 1
            return True
        
        return False

class Battlehorn(Fighter):

    def __init__(self):
        super().__init__("Battlehorn", 70, 1/2, 15)
        self.flag = False

    def enraged(self): #on_damage

        if not self.flag and 0 < self.health <= 35:
            self.flag = True
            self.damage = 30
            return True

        return False

class Smokebomb(Fighter):

    def __init__(self):
        super().__init__("Smokebomb", 100, 1/2, 9)

    def smoke_screen(self, opponent, game): #on_roll

        if self._roll.hit:

            reduction = 2 if self._roll.number == 6 else 1
            opponent._roll.number = max(opponent._roll.number - reduction, 1)
            game.calculate_roll(opponent)

            return reduction

        return 0

class Axe(Fighter):

    def __init__(self):
        super().__init__("Axe", 100, 1/2, 12)

    def axecution(self, opponent, game): #on_hit

        if 0 < opponent.health <= 25:
            opponent.health = 0
            return game.winnerName(self, opponent)

        return None

class Thornring(Fighter):

    def __init__(self):
        super().__init__("Thornring", 100, 1/3, 0)

    def proceed(self): #on-hit
        self.damage = (100 - self.health) // 2

# Season 2 Fighters

class Rocket(Fighter):

    def __init__(self):
        super().__init__("Rocket", 100, 1/2, 30)

    def recoil(self):
        return True

class Portal(Fighter):

    def __init__(self):
        super().__init__("Portal", 100, 2/3, 10)

    def teleport(self):
        if (self._roll.hit and self._roll.number >= 5):
            return True

class Syringe(Fighter):

    def __init__(self):
        super().__init__("Syringe", 100, 2/3, 8)
        self.status_effect["iv"] = 1

    def malpractice(self):
        if self._roll.hit:
            self.status_effect["iv"] += 0.5

class Rapier(Fighter):

    def __init__(self):
        super().__init__("Rapier", 100, 1/2, 20)

    def achillean(self):
        if self._roll.number < 3:
            return 1
        return 0

class Dagger(Fighter):

    def __init__(self):
        super().__init__("Dagger", 100, 5/6, 5)

    def counterattack(self):
        return True

class Microphone(Fighter):

    def __init__(self):
        super().__init__("Microphone", 100, 2/3, 5)

    def tuning(self):
        return True

class Boomerang(Fighter):

    def __init__(self):
        super().__init__("Boomerang", 100, 2/3, 7)

    def loop(self, opponent: "Fighter"):

        if self._roll.hit:

            if opponent._roll.number in opponent.barrage.keys():
                opponent.barrage[opponent._roll.number] += 1

            else:
                opponent.barrage[opponent._roll.number] = 1

class Game:

    def __init__(self, fighter1: Fighter, fighter2: Fighter):
        self.fighter1: Fighter = fighter1
        self.fighter2: Fighter = fighter2

    def winnerName(self, fighter1: Fighter, fighter2: Fighter) -> str | None:

        if fighter1.health <= 0:
            return fighter2.name

        elif fighter2.health <= 0:
            return fighter1.name

        return None
    
    def calculate_roll(self, fighter):

        fighter._roll.hit = fighter.is_hit(fighter._roll.number)
        fighter.bonus_damage()
        fighter.block()

    def on_roll(self, fighter, opponent):

        fighter.roll()
        self.calculate_roll(fighter)
        opponent.smoke_screen(fighter, self)

    def ply(self, fighter: Fighter, opponent: Fighter) -> list:

        self.on_roll(fighter, opponent)

        if fighter._roll.block:

            if fighter._roll.hit:
                print(f"{fighter.name} charges forth bravely!\n")

            else:
                print(f"{fighter.name}s up!\n")

    def ply_monte_carlo(self, fighter: Fighter, opponent: Fighter):
        self.on_roll(fighter, opponent)

    def damage(self, defender: Fighter, damage: int):
        defender.health = max(0, defender.health - damage)

    def lethal_injection(self, defender):
        
        if defender.health > 0:

            if (defender.status_effect["poison"] > 0 or defender.status_effect["toxic"] > 0):
                print(f"\n{defender.name} takes poison damage for {defender.status_effect["poison"] + (defender.status_effect["toxic"] * 5)}\n")
                self.damage(defender, defender.status_effect["poison"] + (defender.status_effect["toxic"] * 5))

                defender.proceed()

                if defender.sawed_off():
                    print(f"{defender.name}'s barrel has been chipped off. {defender.probability} cm left\n")

        if defender.health > 0 and defender.enraged():
            print(f"The {defender.name} has been blown. Damage doubled to {defender.damage}!\n")

    def lethal_injection_monte_carlo(self, defender):
        
        if defender.health > 0:

            if (defender.status_effect["poison"] > 0 or defender.status_effect["toxic"] > 0):
                self.damage(defender, defender.status_effect["poison"] + (defender.status_effect["toxic"] * 5))
                defender.proceed()
                defender.sawed_off()

        defender.enraged()

    def apply_recoil(self, attacker):

        if attacker.recoil():
            self.damage(attacker, 15)
            print(f"{attacker.name} has taken recoil damage!\n")

    def apply_recoil_monte_carlo(self, attacker):
        
        if attacker.recoil():
            self.damage(attacker, 15)

    def heal(self, attacker):

        if attacker.status_effect["iv"] > 0:
            attacker.health = min(attacker.health + int(attacker.status_effect["iv"]), attacker.max_health)
            print(f"{attacker.name} heals for {int(attacker.status_effect["iv"])} HP!\n")
            
    def heal_monte_carlo(self, attacker):

        if attacker.status_effect["iv"] > 0:
            attacker.health = min(attacker.health + int(attacker.status_effect["iv"]), attacker.max_health)

    def slasher(self, attacker, defender):

        if attacker.counterattack():
            print(f"{attacker.name} breaks the parry and hits {defender.name} for 30 damage!\n")
            self.damage(defender, 30)
    
    def slasher_monte_carlo(self, attacker, defender):

        if attacker.counterattack():
            self.damage(defender, 30)

    def amplify(self, attacker, defender):

        if attacker.tuning():

            if attacker._roll.hit:

                if not defender._roll.block:
                    attacker.damage += 3
                    attacker.combo += 1

                    if attacker.combo > 1:
                        print(f"Combo x{attacker.combo}\n")

            else:
                if attacker.combo:
                    print(f"{attacker.name}'s combo is broken!\n")

                attacker.damage = 5
                attacker.combo = 0
                
    def amplify_monte_carlo(self, attacker, defender):

        if attacker.tuning():

            if attacker._roll.hit:
                if not defender._roll.block:
                    attacker.damage += 3
                    attacker.combo += 1

            else:
                attacker.damage = 5
                attacker.combo = 0

    def barrage(self, attacker, defender: Fighter):
            
        if defender.health > 0:
    
            if (defender._roll.number in defender.barrage):
                print(f"\n{defender.name} got hit by a {attacker.name} barrage for {(defender.barrage[defender._roll.number] * 3)}\n")
                self.damage(defender, defender.barrage[defender._roll.number] * 3)
    
                defender.proceed()
    
                if defender.sawed_off():
                    print(f"{defender.name}'s barrel has been chipped off. {defender.probability} cm left\n")
    
        if defender.health > 0 and defender.enraged():
            print(f"The {defender.name} has been blown. Damage doubled to {defender.damage}!\n")

    def barrage_monte_carlo(self, defender: Fighter):

        if defender.health > 0:

            if (defender._roll.number in defender.barrage):
                self.damage(defender, defender.barrage[defender._roll.number] * 3)
                defender.proceed()
                defender.sawed_off()

        defender.enraged()

    def battle(self, attacker: Fighter, defender: Fighter) -> str | None:

        poisoned = [False, False]

        if attacker._roll.hit:

            if not defender._roll.block:

                if attacker.axecution(defender, self):
                    print(f"{defender.name} has been axe-cuted!\n")
                    return self.winnerName(attacker, defender)
                
                damage = attacker.damage + attacker._roll.bonus + (15 * defender.achillean())
                self.damage(defender, damage)
                print(f"{attacker.name} hits {defender.name} for {damage} damage!\n")

                if self.winnerName(attacker, defender) is None:
                    self.apply_recoil(attacker)

                defender.proceed()

                if damage > 0 and defender.sawed_off():
                    print(f"{defender.name}'s barrel has been chipped off. {defender.probability} cm left\n")

                if defender.health <= 0:
                    return self.winnerName(attacker, defender)

                poisoned = attacker.poison(defender)
                attacker.loop(defender)

                if defender.health > 0 and defender.enraged():
                    print(f"The {defender.name} has been blown. Damage doubled to {defender.damage}!\n")

                attacker.malpractice()
                self.heal(attacker)

            else:
                self.apply_recoil(attacker)

        if poisoned[0]:
            print(f"{attacker.name} has poisoned {defender.name}!\n")

        if poisoned[1]:
            print(f"{attacker.name} has badly poisoned {defender.name}!\n")

        self.amplify(attacker, defender)

        return self.winnerName(attacker, defender)

    def battle_monte_carlo(self, attacker: Fighter, defender: Fighter) -> str | None:

        if attacker._roll.hit:

            if not defender._roll.block:
            
                if attacker.axecution(defender, self):
                    return self.winnerName(attacker, defender)
                
                damage = attacker.damage + attacker._roll.bonus + (15 * defender.achillean())
                self.damage(defender, damage)

                if self.winnerName(attacker, defender) is None:
                    self.apply_recoil_monte_carlo(attacker)

                defender.proceed()

                if damage > 0: 
                    defender.sawed_off()
                
                if defender.health <= 0:
                    return self.winnerName(attacker, defender)
                
                attacker.poison(defender)
                attacker.loop(defender)
                defender.enraged()
                attacker.malpractice()
                self.heal_monte_carlo(attacker)

            else:
                self.apply_recoil_monte_carlo(attacker)

        self.amplify_monte_carlo(attacker, defender)

        return self.winnerName(attacker, defender)

    def fight(self) -> str | None:

        while self.fighter1.health > 0 and self.fighter2.health > 0:

            terminal_size = get_terminal_size()
            terminal_width = terminal_size.columns
            #print('-' * terminal_width)
            print()

            self.ply(self.fighter1, self.fighter2)
            self.ply(self.fighter2, self.fighter1)

            if self.fighter1.teleport():
                self.fighter1.health, self.fighter2.health = self.fighter2.health, self.fighter1.health
                print(f"{self.fighter1.name} and {self.fighter2.name} swap health!\n")

            if self.fighter2.teleport():
                self.fighter1.health, self.fighter2.health = self.fighter2.health, self.fighter1.health
                print(f"{self.fighter2.name} and {self.fighter1.name} swap health!\n")

            self.barrage(self.fighter1, self.fighter2)
            self.barrage(self.fighter2, self.fighter1)

            winner = self.winnerName(self.fighter1, self.fighter2)

            if winner:
                self.fighter1.display()
                self.fighter2.display()
                return winner

            reduction = self.fighter1.smoke_screen(self.fighter2, self)

            if reduction:
                print(f"A plume of ash emerges from {self.fighter1.name}! {self.fighter2.name}'s roll decreased by {reduction}!\n")

            reduction = self.fighter2.smoke_screen(self.fighter1, self)

            if reduction:
                print(f"A plume of ash emerges from {self.fighter2.name}! {self.fighter1.name}'s roll decreased by {reduction}!\n")

            if self.fighter1.scaling_damage():
                print(f"{self.fighter1.name} has bulked up! Currently lifting: {self.fighter1.damage}\n")

            if self.fighter2.scaling_damage():
                print(f"{self.fighter2.name} has bulked up! Currently lifting: {self.fighter2.damage}\n")

            if not self.fighter1._roll.hit and not self.fighter2._roll.hit and not self.fighter1._roll.block and not self.fighter2._roll.block:

                print("Both fighters missed!\n")

                self.amplify(self.fighter1, self.fighter2)
                self.amplify(self.fighter2, self.fighter1)

                self.lethal_injection(self.fighter1)
                self.lethal_injection(self.fighter2)

            elif self.fighter1._roll.hit and self.fighter2._roll.hit and self.fighter1._roll.number == self.fighter2._roll.number:

                print("Parry!\n")

                self.slasher(self.fighter1, self.fighter2)
                self.slasher(self.fighter2, self.fighter1)

                self.lethal_injection(self.fighter2)
                self.lethal_injection(self.fighter1)

                self.apply_recoil(self.fighter1)
                self.apply_recoil(self.fighter2)

            else:

                if self.fighter1._roll.number > self.fighter2._roll.number:

                    winner = self.battle(self.fighter1, self.fighter2)

                    if winner:
                        self.fighter1.display()
                        self.fighter2.display()
                        return winner
                    
                    winner = self.battle(self.fighter2, self.fighter1)

                    if winner:
                        self.fighter1.display()
                        self.fighter2.display()
                        return winner

                    self.lethal_injection(self.fighter2)
                    winner = self.winnerName(self.fighter1, self.fighter2)

                    if winner:
                        self.fighter1.display()
                        self.fighter2.display()
                        return winner

                    self.lethal_injection(self.fighter1)
                    winner = self.winnerName(self.fighter1, self.fighter2)

                    if winner:
                        self.fighter1.display()
                        self.fighter2.display()
                        return winner

                else:

                    winner = self.battle(self.fighter2, self.fighter1)

                    if winner:
                        self.fighter1.display()
                        self.fighter2.display()
                        return winner

                    winner = self.battle(self.fighter1, self.fighter2)

                    if winner:
                        self.fighter1.display()
                        self.fighter2.display()
                        return winner

                    self.lethal_injection(self.fighter1)
                    winner = self.winnerName(self.fighter1, self.fighter2)

                    if winner:
                        self.fighter1.display()
                        self.fighter2.display()
                        return winner

                    self.lethal_injection(self.fighter2)
                    winner = self.winnerName(self.fighter1, self.fighter2)

                    if winner:
                        self.fighter1.display()
                        self.fighter2.display()
                        return winner

            self.fighter1.display()
            self.fighter2.display()
            print("\n")

            sleep(sleep_time)

        return self.winnerName(self.fighter1, self.fighter2)

    def fight_monte_carlo(self) -> str:
    
        while self.fighter1.health > 0 and self.fighter2.health > 0:
    
            self.ply_monte_carlo(self.fighter1, self.fighter2)
            self.ply_monte_carlo(self.fighter2, self.fighter1)

            if self.fighter1.teleport():
                self.fighter1.health, self.fighter2.health = self.fighter2.health, self.fighter1.health

            if self.fighter2.teleport():
                self.fighter1.health, self.fighter2.health = self.fighter2.health, self.fighter1.health

            self.barrage_monte_carlo(self.fighter2)
            self.barrage_monte_carlo(self.fighter1)

            winner = self.winnerName(self.fighter1, self.fighter2)

            if winner:
                return winner
            
            self.fighter1.smoke_screen(self.fighter2, self)
            self.fighter2.smoke_screen(self.fighter1, self)

            self.fighter1.scaling_damage()
            self.fighter2.scaling_damage()
    
            if not self.fighter1._roll.hit and not self.fighter2._roll.hit and not self.fighter1._roll.block and not self.fighter2._roll.block:

                self.amplify_monte_carlo(self.fighter1, self.fighter2)
                self.amplify_monte_carlo(self.fighter2, self.fighter1)

                self.lethal_injection_monte_carlo(self.fighter1)
                self.lethal_injection_monte_carlo(self.fighter2)
    
            elif self.fighter1._roll.hit and self.fighter2._roll.hit and self.fighter1._roll.number == self.fighter2._roll.number:

                self.slasher_monte_carlo(self.fighter1, self.fighter2)
                self.slasher_monte_carlo(self.fighter2, self.fighter1)

                self.lethal_injection_monte_carlo(self.fighter2)
                self.lethal_injection_monte_carlo(self.fighter1)

                self.apply_recoil_monte_carlo(self.fighter1)
                self.apply_recoil_monte_carlo(self.fighter2)
    
            else:

                if self.fighter1._roll.number > self.fighter2._roll.number:

                    winner = self.battle_monte_carlo(self.fighter1, self.fighter2)

                    if winner:
                        return winner
                    
                    winner = self.battle_monte_carlo(self.fighter2, self.fighter1)

                    if winner:
                        return winner

                    self.lethal_injection_monte_carlo(self.fighter2)
                    winner = self.winnerName(self.fighter1, self.fighter2)

                    if winner:
                        return winner

                    self.lethal_injection_monte_carlo(self.fighter1)
                    winner = self.winnerName(self.fighter1, self.fighter2)

                    if winner:
                        return winner

                else:

                    winner = self.battle_monte_carlo(self.fighter2, self.fighter1)

                    if winner:
                        return winner

                    winner = self.battle_monte_carlo(self.fighter1, self.fighter2)

                    if winner:
                        return winner

                    self.lethal_injection_monte_carlo(self.fighter1)
                    winner = self.winnerName(self.fighter1, self.fighter2)

                    if winner:
                        return winner

                    self.lethal_injection_monte_carlo(self.fighter2)
                    winner = self.winnerName(self.fighter1, self.fighter2)

                    if winner:
                        return winner
    
        return self.winnerName(self.fighter1, self.fighter2)

    def monteCarlo_simulation(self, num_simulations: int) -> dict[str, int]:
        
        results = {self.fighter1.name: 0, self.fighter2.name: 0, "Draw": 0}

        for _ in (range(num_simulations)):

            dummy1 = deepcopy(self.fighter1)
            dummy2 = deepcopy(self.fighter2)

            game = Game(dummy1, dummy2)
            result = game.fight_monte_carlo()

            if result is not None:
                winner = result
                results[winner] += 1
            else:
                results["Draw"] += 1

        return results

def main():

    #"""
    fighter1 = Boomerang()
    fighter2 = Vial()

    game = Game(fighter1, fighter2)

    terminal_size = get_terminal_size()
    terminal_width = terminal_size.columns
    #print('-' * terminal_width)
    print()

    fighter1.display()
    fighter2.display()
    sleep(sleep_time)

    winner = game.fight()
    #print('-' * terminal_width)
    print()

    print(f"Winner: {winner}\n")
    #"""

    """
    fighters = [Unarmed(), Pistol(), Sledgehammer(), GlassCannon(), Flail(), Shield(), Weights(), Vial(), Shotgun(), Battlehorn(), Smokebomb(), Axe(), Thornring(), Rocket(), Portal(), Syringe(), Rapier(), Dagger(), Microphone(), Boomerang()]
    chosen_fighter = Vial()
    num_simulations = 10000

    for opponent in fighters:
        if type(chosen_fighter) == type(opponent):
            continue

        game = Game(chosen_fighter, opponent)
        results = game.monteCarlo_simulation(num_simulations)

        print(f"\n{chosen_fighter.name} vs {opponent.name}")
        print(f"Results: {results}")
        print(f"Win rate: {results[chosen_fighter.name] / num_simulations * 100:.2f}%")
    #"""
    
if __name__ == "__main__":
    main()
