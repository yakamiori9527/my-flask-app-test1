import random
import time

# --- 1. 父类：通用角色 ---
class Character:
    def __init__(self, name, hp):
        self.name = name
        self.hp = hp
        self.max_hp = hp

    def is_alive(self):
        return self.hp > 0

    def take_damage(self, damage):
        self.hp -= damage
        if self.hp < 0:
            self.hp = 0
        print(f"   🔻 {self.name} 受到了 {damage} 点伤害 (剩余HP: {self.hp})")

    # 这是一个“抽象”方法，意思是我只定义个名字，具体怎么打，由子类自己决定
    def attack(self, target):
        pass

# --- 2. 子类：战士 (稳定输出) ---
class Warrior(Character):
    def __init__(self, name, hp, strength):
        # 调用父类把 name 和 hp 设好
        super().__init__(name, hp)
        self.strength = strength

    # 重写攻击逻辑
    def attack(self, target):
        print(f"⚔️ 战士 {self.name} 挥舞大剑砍向 {target.name}!")
        damage = random.randint(self.strength - 2, self.strength + 2)
        target.take_damage(damage)

# --- 3. 子类：法师 (看脸输出) ---
class Mage(Character):
    def __init__(self, name, hp, magic_power):
        super().__init__(name, hp)
        self.magic_power = magic_power

    # 重写攻击逻辑
    def attack(self, target):
        print(f"🔮 法师 {self.name} 吟唱火球术轰向 {target.name}!")
        # 法师有几率暴击 (双倍伤害)
        if random.random() < 0.3: # 30% 几率
            print("   🔥 暴击！Boombastic！")
            damage = self.magic_power * 2
        else:
            damage = self.magic_power
        
        target.take_damage(damage)

# --- 4.5 子类：牧师 (治疗者) ---
class Healer(Character):
    def __init__(self, name, hp, attack_power=5):
        super().__init__(name, hp)
        self.attack_power = attack_power

    def attack(self, target):
        print(f"⛑️ 牧师 {self.name} 用圣光触及 {target.name}!")
        # 牧师攻击输出较低
        damage = random.randint(max(1, self.attack_power - 1), self.attack_power + 1)
        target.take_damage(damage)

        # 攻击后有 50% 几率给自己回复 10 点血
        if random.random() < 0.5:
            self.heal(10)

    def heal(self, amount):
        # 给自己加血，但不能超过 max_hp
        if self.hp >= self.max_hp:
            print(f"   ⚕️ {self.name} 已是满血 ({self.hp}/{self.max_hp})，治疗无效。")
            return 0
        old_hp = self.hp
        self.hp = min(self.max_hp, self.hp + amount)
        healed = self.hp - old_hp
        print(f"   ⚕️ {self.name} 自身回复了 {healed} 点 (当前HP: {self.hp}/{self.max_hp})")
        return healed

# --- 4. 游戏开始 (多态的魅力) ---
# 多态的意思是：我不关心你具体是战士还是法师，只要你是 Character，我就能让你 attack
def battle(p1, p2):
    print(f"=== {p1.name} VS {p2.name} ===")
    while p1.is_alive() and p2.is_alive():
        p1.attack(p2)
        if p2.is_alive():
            time.sleep(0.5)
            p2.attack(p1)
        time.sleep(1)
        print("---")
    
    winner = p1 if p1.is_alive() else p2
    print(f"🏆 胜利者是: {winner.name}!")

# 创建不同职业的实例
arthur = Warrior("亚瑟", 150, 15)  # 血厚，攻适中
angela = Mage("安琪拉", 80, 25)    # 血薄，攻极高

# 开始打架
# --- 大乱斗：随机两人单挑直到只剩下最后一人 ---
def free_for_all(players):
    print("=== 大乱斗开始 ===")
    participants = players[:]
    round_num = 1
    while True:
        alive = [p for p in participants if p.is_alive()]
        if len(alive) <= 1:
            break

        p1, p2 = random.sample(alive, 2)
        print(f"\n--- 大乱斗回合 {round_num}: {p1.name} VS {p2.name} ---")
        battle(p1, p2)

        # 移除已阵亡的参与者
        participants = [p for p in participants if p.is_alive()]
        round_num += 1
        time.sleep(1)

    alive = [p for p in participants if p.is_alive()]
    if alive:
        print(f"\n🏆 大乱斗胜者: {alive[0].name}!")
    else:
        print("\n无人幸存，平局。")


# 创建参与大乱斗的职业列表
players = [
    Warrior("亚瑟", 150, 15),
    Mage("安琪拉", 80, 25),
    Healer("路西法", 100, 5),
]

free_for_all(players)