import _tkinter
import sys
from tkinter import *
from random import *
import time as t
import json

from oauthlib.uri_validate import pchar


class Player:
    def __init__(self, name, race, build):
        self.race = race
        self.build = build
        self.name = name
        self.health = self.max_hp = self.calc_hp(self.race, self.build)
        self.defence = self.calc_defence(self.race, self.build)
        self.strength = self.calc_strength(self.race, self.build)
        self.exp = 0
        self.level = 1
        self.exp_req = 100
        self.gold = 100
        self.inventory = ["lol fuck u"]
        self.weapon = "Dagger"
        self.armour = "Leather"

    def calc_hp(self, race, build):
        hp = 20
        if race == "Elf":
            pass
        elif race == "Orc":
            hp += 5
        elif race == "Human":
            hp += 7
        elif race == "Dwarf":
            hp += 10
        if build == "Warrior":
            hp += 4
        elif build == "Tank":
            hp += 5
        elif build == "mage":
            hp += 3
        return hp

    def calc_defence(self, race, build):
        defc = 0
        if race == "Elf":
            defc += 1
        elif race == "Orc":
            defc += 3
        elif race == "Human":
            defc += 0
        elif race == "Dwarf":
            defc += 5
        if build == "Warrior":
            defc += 2
        elif build == "Tank":
            defc += 4
        elif build == "Mage":
            defc +=1
        return defc

    def calc_strength(self, race, build):
        strgth = 0
        if race == "Elf":
            strgth += 5
        elif race == "Orc":
            strgth += 1
        elif race == "Human":
            strgth += 8
        elif race == "Dwarf":
            strgth += 2
        if build == "Warrior":
            strgth += 4
        elif build == "Tank":
            strgth += 0
        elif build == "Mage":
            strgth += 3
        return strgth

    def take_dmg(self, dmg):
        fdmg = dmg - self.defence * 1.5 * self.level

        match self.armour:
            case "Leather":
                adfc = 1
            case "Chainmail":
                adfc = 3
            case _:
                adfc = 0

        fdmg -= adfc
        if fdmg <= 0:
            fdmg = 0

        self.health -= fdmg
        return fdmg

    def gain_xp(self, xp):
        self.exp += xp
        if self.exp >= self.exp_req:
            leftover = self.exp - self.exp_req
            self.level_up(leftover)
        else:
            self.status()

    def level_up(self, left):
        self.level += 1
        self.max_hp += 2
        self.strength += 1
        self.defence += 1
        self.exp = 0 + left
        self.max_heal()
        print(f"you leveled up to level {self.level}\n")
        print(f"max hp + 2\n")
        print(f"strength + 1\n")
        print(f"defence + 1\n")
        self.exp_req += 50
        self.status()

    def damage(self):
        dmg = (
                randint(1, 3 + (1 * self.level)) + self.strength)

        match self.weapon:
            case "Dagger":
                wstr = 1
            case "Short Sword":
                wstr = 3
            case "Longsword":
                wstr = 5
            case _:
                wstr = 0
        dmg += wstr
        return dmg

    def heal(self, amount):
        self.health += amount
        if self.health > self.max_hp:
            self.health = self.max_hp
        print(f"You were healed {amount} health")

    def max_heal(self):
        self.health = self.max_hp
        print(f"You were healed to your max hp of {self.max_hp}")

    def add_gold(self, amount):
        self.gold += amount
        print(f"you now have {self.gold} gold")

    def status(self):
        print(f"Name: {self.name}\n")
        print(f"{self.race} {self.build}\n")
        print(f"Level: {self.level}\n")
        print(f"HP: {self.health}/{self.max_hp}\n")
        print(f"Strength: {self.strength}\n")
        print(f"Defence: {self.defence}\n")
        print(f"Weapon: {self.weapon}\n")
        print(f"Armour: {self.armour}\n")
        print(f"EXP: {self.exp}/{self.exp_req}\n")
        print(f"GOLD: {self.gold}")

    def death(self):
        print("You died!")
        print(f"You were level {self.level}")

    def show_inv(self):
        if not self.inventory:
            print("Your inventory is empty")
        else:
            print("Inventory:")
            for i, j in enumerate(self.inventory):
                print(f"{i + 1}- {j}")

    def pay_gold(self, amount):
        self.gold -= amount
class Enemy:
    def __init__(self, player):
        self.name = self.enemy_pick(player)
        self.level = self.level_pick(player)
        self.health = self.set_health(self.name, self.level)

    def enemy_pick(self, player):
        enemies = [
            [1, ("Goblin", "Rat", "Scorpion")],
            [3, ("Zombie", "Giant Rat", "Skeleton")],
            [5, ("Orc Warrior", "Dark Elf", "Troll")],
            [8, ("Dragon Whelp", "Ogre", "Vampire")],
            [12, ("Dragon", "Demon", "Lich")]
        ]

        available_enemies = []
        for req_level, enemy_group in enemies:
            if req_level <= player.level:
                available_enemies.extend(enemy_group)

        return choice(available_enemies)

    def level_pick(self, player):
        # Enemy level is between player level -2 and player level +1
        min_level = max(1, player.level - 2)
        max_level = player.level + 1
        return randint(min_level, max_level)

    def set_health(self, name, level):
        hp = 0

        hp += 3 * level
        return hp

    def damage(self):
        dmg = randint(1, 5 + (3 * self.level))
        match self.name:
            case "Goblin":
                hp = 20
            case "Rat":
                hp = 10
            case "Scorpion":
                hp = 15
            case "Zombie":
                hp = 30
            case "Giant Rat":
                hp = 27
            case "Skeleton":
                hp = 29
            case "Orc Warrior":
                hp = 40
            case "Dark Elf":
                hp = 35
            case "Troll":
                hp = 50
            case "Dragon Whelp":
                hp = 60
            case "Ogre":
                hp = 65
            case "Vampire":
                hp = 55
            case "Dragon":
                hp = 100
            case "Demon":
                hp = 90
            case "Lich":
                hp = 85
        return dmg

    def take_dmg(self, amount):
        self.health -= amount
        print(f"you dealt {amount} damage and the {self.name} has {self.health} hp left.")

    def loot(self):
        exp = randint(10,20)+(5*self.level)
        gold = randint(1,5)+(2*self.level)
        return exp, gold

def destroyWin(win):
    win.destroy()

def death():
    sys.exit()

def combatattk(pchar, enemy, infoLabel, attackButton, combatWin, enemyHpLabel):
    try:
        attackButton["state"] = DISABLED
        dmg = pchar.damage()
        enemy.take_dmg(dmg)
        if enemy.health > 0:
            currenthp = enemy.health
        else:
            currenthp = 0

        infoLabel.config(text=f"You dealt {dmg} damage and the {enemy.name} has {currenthp} hp left.")
        enemyHpLabel.config(text=f"{enemy.health}")
        infoLabel.update_idletasks()
        enemyHpLabel.update_idletasks()
        if not enemy.health > 0:
            exp, gold = enemy.loot()
            attackButton.destroy()
            infoLabel.config(text=f"You killed the {enemy.name}!")
            infoLabel.update_idletasks()
            t.sleep(2)
            infoLabel.config(text="Loot:")
            infoLabel.update_idletasks()
            t.sleep(2)
            infoLabel.config(text=f"EXP: {exp}")
            infoLabel.update_idletasks()
            pchar.gain_xp(exp)
            t.sleep(2)
            infoLabel.config(text=f"GOLD: {gold}")
            infoLabel.update_idletasks()
            pchar.add_gold(gold)
            t.sleep(2)
            combatWin.destroy()
            return None
        t.sleep(2)
        edmg = enemy.damage()
        fdmg = pchar.take_dmg(edmg)
        infoLabel.config(text=f"The {enemy.name} dealt {fdmg} damage and ")
        if pchar.health <= 0:
            death()
        attackButton["state"] = ACTIVE
    except _tkinter.TclError:
        pass

def inventory(pchar):
    inventorywin = Toplevel()
    contents = Listbox(inventorywin)
    contents.pack()
    for i,j in enumerate(pchar.inventory, 1):
        contents.insert(i,j)

def combat(pchar):
    enemy = Enemy(pchar)
    combatWin = Tk()
    infoLabel = Label(combatWin, text=f"", font=lfont)
    infoLabel.grid(column=2, row=1, padx= 20)
    enemyNameLabel = Label(combatWin, text=f"Name: {enemy.name}", font=lfont).grid(column=1, row=1, pady=2)
    enemyLevelLabel = Label(combatWin, text=f"Level: {enemy.level}", font=lfont).grid(column=1, row=2, pady=2)
    enemyHpLabel = Label(combatWin, text=f"HP: {enemy.health}", font=lfont)
    enemyHpLabel.grid(column=1, row=3, pady=2)
    fleeButton = Button(text="Flee", command=lambda: combatWin.destroy(), font=lfont).grid(column=2, row=4, padx=2)
    inventoryButton = Button(combatWin, text="Inventory", command=lambda: inventory(pchar)).grid(column=3, row=4, padx=2)
    attackButton = Button(text="Attack", command=lambda: combatattk(pchar, enemy, infoLabel, attackButton, combatWin, enemyHpLabel), font=lfont)
    attackButton.grid(column=1, row=4, pady=2)
    combatWin.mainloop()
    normal(pchar)
    return None

def village(pchar):
    try:
        villageWin = Tk()
        Label(villageWin, text="Welcome to the village", font=lfont).grid(sticky="n")
        healerButton = Button(villageWin, text="Go to the healer", command=lambda: [destroyWin(villageWin), healer(pchar)], font=lfont).grid(sticky="n", row=2)
        shopButton = Button(villageWin, text="Go to the shop", command=lambda: [destroyWin(villageWin),shop(pchar)], font=lfont).grid(sticky="n", row=3)
        exitVillageButton = Button(villageWin, text="Exit Village", command=lambda: [destroyWin(villageWin),normal(pchar)], font=lfont).grid(sticky="n", row=4)
        villageWin.mainloop()
        return None
    except _tkinter.TclError:
        pass

def healerCheck(pchar, amount, label):
    if pchar.gold >= amount:
        if pchar.health < pchar.max_hp:
            pchar.pay_gold(amount)
            pchar.max_heal()
            label.config(text=f"You were healed to your max health of {pchar.max_hp}")
        else:
            label.config(text="Your health is already full")
    else:
        label.config(text="You dont have enough gold to but this")

def healer(pchar):
    healerWin = Tk()
    healthLabel = Label(healerWin, text=f"Gold: {pchar.gold} - HP: {pchar.health}", font=lfont)
    healthLabel.grid(row=1, sticky="w")
    infoLabel1 = Label(healerWin, text="", font=lfont)
    infoLabel1.grid(row=1, sticky="e")
    healButton = Button(healerWin, text="Heal fully - cost: 10 gold", command=lambda: healerCheck(pchar,5, infoLabel1), font=lfont).grid(row=2, sticky="n")
    exitButton = Button(healerWin, text="Exit healer", command=lambda: [healerWin.destroy(),village(pchar)], font=lfont).grid(row=3, sticky="n")
    healerWin.mainloop()
    return None

def armourCheck(pchar, amount, label, item):
    if pchar.gold >= amount:
        if pchar.armour != item:
            pchar.armour = item
            label.config(text=f"Bought and equipped {item} armour")
            pchar.pay_gold(amount)
        else:
            label.config(text="You're already wearing this armour.")
    else:
        label.config(text="You don't have enough gold to buy this")

def weaponCheck(pchar, amount, label, item):
    if pchar.gold >= amount:
        if (pchar.weapon != item):
            pchar.weapon = item
            label.config(text=f"Bought and equipped {item}.")
            pchar.pay_gold(amount)
        else:
            label.config(text="You already have this item equipped.")
    else:
        label.config(text="You don't have enough gold to buy this")

def armourShop(pchar):
    armourWin = Tk()
    armourInfoLabel= Label(armourWin, text="", font=lfont)
    armourInfoLabel.grid(row=1, sticky="e")
    Label(armourWin, text="Armour to buy:").grid(row=2, sticky="n")
    for i, item in enumerate(armourItems,1):
        price = shopItems.get(item)
        Button(armourWin, text=f"{i} - {item} price: {price}", font=lfont, command=lambda it=item, pr=price: armourCheck(pchar, pr, armourInfoLabel, it)).grid(row=i + 2, sticky="n")
    exitArmourButton = Button(armourWin, text="Exit", command=lambda: [armourWin.destroy(), shop(pchar)])
    armourWin.mainloop()

def weaponShop(pchar):
    weaponWin = Tk()
    weaponInfoLabel = Label(weaponWin, text="", font=lfont)
    weaponInfoLabel.grid(row=1, sticky="e")
    Label(weaponWin, text="Weapons to buy:").grid(row=2, sticky="n")
    for i, item in enumerate(weaponItems,1):
        price = shopItems.get(item)
        Button(weaponWin, text=f"{i} - {item} price: {price}", font=lfont, command=lambda it=item, pr=price: weaponCheck(pchar, pr, weaponInfoLabel, it)).grid(row=i + 2, sticky="n")
    weaponWin.mainloop()

def shop(pchar):
    shopWin = Tk()
    goldLabel = Label(shopWin, text=f"Gold: {pchar.gold}", font=lfont).grid(sticky="w", row=1)
    shopLabel = Label(shopWin, text="Welcome to the shop.", font=lfont).grid(sticky="n", row=2)
    armourButton = Button(shopWin, text="Armour", font=lfont, command=lambda: armourShop(pchar)).grid(row=3,column=1)
    weaponButton = Button(shopWin, text="Weapons", font=lfont, command=lambda: weaponShop(pchar)).grid(row=3,column=2)
    exitShopButton = Button(shopWin, text="Exit", font=lfont, command=lambda: shopWin.destroy()).grid(row=4,sticky="n")
    shopWin.mainloop()
    village(pchar)
    return None

def normal(pchar):
    lfont = ('calibre',30, 'bold')
    normalWin = Tk()
    nameLabel = Label(normalWin, text=f"Name: {pchar.name}", font=lfont).grid(column=1, row=1, pady=2)
    raceLabel = Label(normalWin, text=f"Race: {pchar.race}", font=lfont).grid(column=1, row=2, pady=2)
    buildLabel = Label(normalWin, text=f"Build: {pchar.build}", font=lfont).grid(column=1, row=3, pady=2)
    hpLabel = Label(normalWin, text=f"Hp: {pchar.health}/{pchar.max_hp}", font=lfont).grid(column=1, row=4, pady=2)
    weaponLabel = Label(normalWin, text=f"Weapon: {pchar.weapon}", font=lfont).grid(column=1, row=5, pady=2)
    armourLabel = Label(normalWin, text=f"Armour: {pchar.armour}", font=lfont).grid(column=1, row=6, pady=2)
    levelLabel = Label(normalWin, text=f"Level: {pchar.level}", font=lfont).grid(column=1, row=7, pady=2)
    expLabel = Label(normalWin, text=f"EXP: {pchar.exp}/{pchar.exp_req}", font=lfont).grid(column=1, row=8, pady=2)
    strengthLabel = Label(normalWin, text=f"Strength: {pchar.strength}", font=lfont).grid(column=2, row=1, pady=2)
    defenceLabel = Label(normalWin, text=f"Defence: {pchar.defence}", font=lfont).grid(column=2, row=2, pady=2)
    goldLabel = Label(normalWin, text=f"GOLD: {pchar.gold}", font=lfont).grid(column=2, row=3, pady=2)
    exploreButton = Button(normalWin, text="Explore", command=lambda: [destroyWin(normalWin),combat(pchar)], font=lfont).grid(column=1, row=9, pady=2)
    villageButton = Button(normalWin, text="Village", command=lambda: [destroyWin(normalWin),village(pchar)],font=lfont).grid(column=2, row=9, pady=2)
    exitButton = Button(normalWin, text="exit", command=lambda: normalWin.destroy(), font=lfont).grid(column=3, row=9, pady=2)
    saveButton = Button(normalWin, text="Save Character", command= lambda: [save(pchar), destroyWin(normalWin)], font=lfont).grid(column=4, row=9, padx=2)

    normalWin.mainloop()

def create_char(win, name, racenum, buildnum):
    win.destroy()
    pName = name.get()
    pRace = races[racenum.get()]
    pBuild = builds[buildnum.get()]
    print(pName, pRace, pBuild)
    pchar = Player(pName, pRace, pBuild)
    normal(pchar)

def start():
    startwin = Tk()
    root.destroy()
    r=IntVar(startwin)
    c=IntVar(startwin)
    n = StringVar(startwin)
    l1 = Label(startwin, text="Name",font=lfont).grid(column=1, row=1)
    e1 = Entry(startwin, textvariable=n,font=lfont).grid(column=1, row=2)
    for i,j in enumerate(races, 1):
        Radiobutton(startwin, text=j, variable=r, value=i-1, font=lfont).grid(column=i, row=3)
    for i,j in enumerate(builds, 1):
        Radiobutton(startwin, text=j, variable=c, value=i-1, font=lfont).grid(column=i, row=4)
    initiate = Button(startwin, text="Create Character", command= lambda: create_char(startwin, n, r, c),font=lfont).grid(row=5, column=1)
    startwin.mainloop()

def load():
    try:
        with open("save.json","r") as file:
            rawText = file.read()
        parsedJSON = json.loads(rawText)
        pchar = Player(parsedJSON['name'], parsedJSON['race'], parsedJSON['build'])
        pchar.level = parsedJSON['level']
        pchar.exp = parsedJSON['exp']
        pchar.health = parsedJSON['health']
        pchar.strength = parsedJSON['strength']
        pchar.defence = parsedJSON['defence']
        pchar.gold = parsedJSON['gold']
        pchar.inventory = parsedJSON['inventory']
        pchar.armour = parsedJSON['armour']
        pchar.weapon = parsedJSON['weapon']
        root.destroy()
        normal(pchar)
    except FileNotFoundError:
        Label(root, text="There is no valid save file in this directory").pack()

def save(pchar):
    saveStr = {"name": pchar.name,
               "race": pchar.race,
               "build": pchar.build,
               "level": pchar.level,
               "exp": pchar.exp,
               "health": pchar.health,
               "strength": pchar.strength,
               "defence": pchar.defence,
               "gold": pchar.gold,
               "inventory": pchar.inventory,
               "armour": pchar.armour,
               "weapon": pchar.weapon}
    with open("save.json","w") as f:
        f.write(json.dumps(saveStr, indent=2))

if __name__ == "__main__":
    shopItems = {
        "Short Sword": 50,
        "Chainmail": 45,
        "Longsword": 150,
        "Heal Potion": 20
    }
    weaponItems = ["Short Sword", "Longsword"]
    armourItems = ["Chainmail"]
    utilityItems = ["Heal Potion"]
    lfont = ('calibre', 30, 'bold')
    races = ["Orc", "Elf", "Human", "Dwarf"]
    builds = ["Warrior", "Tank", "Mage"]

    root = Tk()
    Label(root, text="Welcome to the game.",font=lfont).pack()
    start = Button(root, text="Start Game", command=start,font=lfont).pack()
    loadButton = Button(root, text="Load character", command=load).pack()
    root.mainloop()