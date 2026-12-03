
import random


class NPC:
    def __init__(self):
        self.health = 80
        self.hunger = 70
        self.thirst = 75
        self.enemy_distance = 50
        self.food = 3
        self.water = 3
        self.wood = 2

    def show_status(self):
        print("\n===== STATUS NPC =====")
        print("Health        :", self.health)
        print("Hunger        :", self.hunger)
        print("Thirst        :", self.thirst)
        print("Enemy Distance:", self.enemy_distance)
        print("Food          :", self.food)
        print("Water         :", self.water)
        print("Wood          :", self.wood)


def decision_tree(npc):
    if npc.health <= 20:
        return "REST"
    elif npc.enemy_distance <= 15:
        return "FLEE"
    elif npc.thirst <= 25:
        if npc.water > 0:
            return "DRINK"
        return "GATHER WATER"
    elif npc.hunger <= 25:
        if npc.food > 0:
            return "EAT"
        return "GATHER FOOD"
    elif npc.health <= 50:
        return "HIDE"
    elif npc.wood <= 2:
        return "GATHER WOOD"
    else:
        return "EXPLORE"


class Node:
    def run(self, npc):
        raise NotImplementedError


class Condition(Node):
    def __init__(self, function):
        self.function = function

    def run(self, npc):
        return True if self.function(npc) else None


class Action(Node):
    def __init__(self, action):
        self.action = action

    def run(self, npc):
        return self.action


class Selector(Node):
    def __init__(self, children):
        self.children = children

    def run(self, npc):
        for child in self.children:
            result = child.run(npc)
            if result is not None and result is not False:
                return result
        return "IDLE"


class Sequence(Node):
    def __init__(self, children):
        self.children = children

    def run(self, npc):
        result = None

        for child in self.children:
            result = child.run(npc)
            if result is None or result is False:
                return None

        return result


def behaviour_tree(npc):
    tree = Selector([
        Sequence([
            Condition(lambda n: n.health <= 20),
            Action("REST")
        ]),
        Sequence([
            Condition(lambda n: n.enemy_distance <= 15),
            Action("FLEE")
        ]),
        Sequence([
            Condition(lambda n: n.thirst <= 25 and n.water > 0),
            Action("DRINK")
        ]),
        Sequence([
            Condition(lambda n: n.hunger <= 25 and n.food > 0),
            Action("EAT")
        ]),
        Sequence([
            Condition(lambda n: n.health <= 50),
            Action("HIDE")
        ]),
        Sequence([
            Condition(lambda n: n.wood <= 2),
            Action("GATHER WOOD")
        ]),
        Action("EXPLORE")
    ])

    return tree.run(npc)


def fuzzy_low(value):
    if value <= 20:
        return 1
    elif value >= 50:
        return 0
    return (50 - value) / 30


def fuzzy_high(value):
    if value <= 20:
        return 0
    elif value >= 80:
        return 1
    return (value - 20) / 60


def fuzzy_logic(npc):
    hunger_risk = fuzzy_low(npc.hunger)
    thirst_risk = fuzzy_low(npc.thirst)
    health_risk = fuzzy_low(npc.health)

    enemy_risk = max(
        0,
        min(1, (30 - npc.enemy_distance) / 30)
    )

    scores = {
        "REST": health_risk,
        "EAT": hunger_risk if npc.food > 0 else 0,
        "DRINK": thirst_risk if npc.water > 0 else 0,
        "FLEE": enemy_risk,
        "HIDE": health_risk * 0.7,
        "GATHER WOOD": fuzzy_high(100 - npc.wood * 25) * 0.6,
        "EXPLORE": 0.2
    }

    return max(scores, key=scores.get)


def get_state(npc):
    if npc.health <= 20:
        return "CRITICAL"
    elif npc.enemy_distance <= 15:
        return "DANGER"
    elif npc.health <= 50 or npc.hunger <= 25:
        return "ALERT"
    else:
        return "SAFE"


def markov_system(npc):
    states = ["SAFE", "ALERT", "DANGER", "CRITICAL"]

    transition = {
        "SAFE": [0.60, 0.25, 0.10, 0.05],
        "ALERT": [0.20, 0.50, 0.20, 0.10],
        "DANGER": [0.10, 0.20, 0.50, 0.20],
        "CRITICAL": [0.05, 0.15, 0.20, 0.60]
    }

    current_state = get_state(npc)

    next_state = random.choices(
        states,
        weights=transition[current_state],
        k=1
    )[0]

    actions = {
        "SAFE": "EXPLORE",
        "ALERT": "HIDE",
        "DANGER": "FLEE",
        "CRITICAL": "REST"
    }

    return next_state, actions[next_state]


def main():
    random.seed(7)

    npc = NPC()

    print("===================================")
    print("     SURVIVAL GAME - NPC AI SYSTEM")
    print("===================================")

    npc.show_status()

    print("\n===== HASIL PENGAMBILAN KEPUTUSAN =====")

    print("1. Decision Tree  :", decision_tree(npc))
    print("2. Behaviour Tree :", behaviour_tree(npc))
    print("3. Fuzzy Logic    :", fuzzy_logic(npc))

    next_state, action = markov_system(npc)

    print("4. Markov System  :", action)
    print("   Next State     :", next_state)

    print("\n===== SIMULASI SELESAI =====")


if __name__ == "__main__":
    main()
