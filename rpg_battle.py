import time
import random

# --- 步骤 1: 设计图纸 (Class) ---
class Hero:
    def __init__(self, name, hp, attack_power):
        """初始化英雄属性"""
        self.name = name
        self.hp = hp
        self.max_hp = hp # 记录最大血量，方便后续可能的加血功能
        self.attack_power = attack_power

    def attack(self, enemy):
        """
        攻击逻辑
        self: 攻击者 (我自己)
        enemy: 被攻击者 (对手对象)
        """
        # 算出伤害 (在攻击力基础上波动一下)
        damage = random.randint(self.attack_power - 5, self.attack_power + 5)
        
        # 扣除敌人的血量
        enemy.hp = enemy.hp - damage
        
        # 打印战斗信息
        print(f"⚔️ {self.name} 攻击了 {enemy.name}，造成 {damage} 点伤害！")
        print(f"   (敌人 {enemy.name} 剩余血量: {enemy.hp})")

    def is_alive(self):
        """判断是否还活着"""
        return self.hp > 0

    def heal(self, amount):
        """给自己加血，但不能超过 max_hp。返回实际恢复的血量。"""
        if self.hp >= self.max_hp:
            print(f"⚕️ {self.name} 尝试治疗，但已是满血 ({self.hp}/{self.max_hp})")
            return 0

        old_hp = self.hp
        self.hp = min(self.max_hp, self.hp + amount)
        healed = self.hp - old_hp
        print(f"⚕️ {self.name} 治疗了 {healed} 点，当前血量: {self.hp}/{self.max_hp}")
        return healed

# --- 步骤 2: 游戏主逻辑 ---

print("=== 决战紫禁之巅 ===")

# 实例化两个英雄对象
hero1 = Hero("亚瑟", 100, 15)  # 血量100，攻15
hero2 = Hero("狂铁", 120, 12)  # 血量120，攻12

print(f"选手介绍: {hero1.name} (HP:{hero1.hp}) VS {hero2.name} (HP:{hero2.hp})")
print("--------------------------")
time.sleep(1)

round_num = 1

# 只要两个人都活着，就一直打
while hero1.is_alive() and hero2.is_alive():
    print(f"\n--- 第 {round_num} 回合 ---")
    
    # 英雄1 打 英雄2
    # 英雄1 行动：20% 概率治疗 10 点，否则攻击
    if random.random() < 0.2:
        hero1.heal(10)
    else:
        hero1.attack(hero2)
    
    # 检查英雄2是不是挂了，如果挂了就不用反击了
    if not hero2.is_alive():
        print(f"💀 {hero2.name} 倒下了！")
        print(f"🏆 胜利者是: {hero1.name}")
        break
        
    time.sleep(0.5) # 稍微停顿，增加紧张感
    
    # 英雄2 反击 英雄1
    # 英雄1 行动：20% 概率治疗 10 点，否则攻击
    if random.random() < 0.2:
        hero2.heal(10)
    else:
        hero2.attack(hero1)
    
    if not hero1.is_alive():
        print(f"💀 {hero1.name} 倒下了！")
        print(f"🏆 胜利者是: {hero2.name}")
        break

    time.sleep(2)
    round_num += 1

print("\n=== 游戏结束 ===")