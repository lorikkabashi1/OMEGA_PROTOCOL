class DecisionManager:
    def __init__(self):
        self.decisions = []
        self.sealed_corridors = set()

    def seal_corridor(self, graph, room1, room2):
        corridor = frozenset((room1, room2))

        if corridor in self.sealed_corridors:
            print("Decision rejected: Corridor is already permanently sealed!")
            return False

        if graph.get_cost(room1, room2) is None:
            print("Decision rejected: Corridor does not exist!")
            return False

        # Permanently remove the corridor
        del graph.edges[room1][room2]
        del graph.edges[room2][room1]

        self.sealed_corridors.add(corridor)

        decision = {
            "action": "SEAL_CORRIDOR",
            "corridor": (room1, room2),
            "irreversible": True
        }

        self.decisions.append(decision)

        print(f"IRREVERSIBLE DECISION: Corridor {room1}-{room2} permanently sealed!")
        print("Consequence: Robots can no longer use this corridor.")

        return True

    def reopen_corridor(self, graph, room1, room2, cost=1):
        corridor = frozenset((room1, room2))

        if corridor in self.sealed_corridors:
            print("REJECTED: This corridor was permanently sealed!")
            return False

        graph.connect_rooms(room1, room2, cost)
        print(f"Corridor {room1}-{room2} reopened!")
        return True

    def display_history(self):
        print("\n===== IRREVERSIBLE DECISION HISTORY =====")

        for decision in self.decisions:
            print(decision)

        print("=========================================")
