import unittest
from environment.graph import Graph
from algorithms.dijkstra import dijkstra
from algorithms.astar import astar
from algorithms.minimax import minimax, minimax_alpha_beta
from algorithms.coordination import plan_with_reservations
from algorithms.task_allocation import assign_tasks
from robots.robot import Robot
from environment.events import apply_event
from environment.knowledge import RobotKnowledge
from environment.decisions import DecisionManager
from algorithms.knapsack import knapsack
from robots.robot import Robot
from environment.graph import Graph


def create_test_graph():
    graph = Graph()

    positions = {
        "A": (0, 0),
        "B": (2, 0),
        "C": (0, 1),
        "D": (1, 1),
        "E": (2, 1),
        "F": (3, 1)
    }

    for room, position in positions.items():
        graph.add_room(room, "normal", position)

    graph.connect_rooms("A", "B", 2)
    graph.connect_rooms("A", "C", 4)
    graph.connect_rooms("B", "D", 3)
    graph.connect_rooms("C", "D", 1)
    graph.connect_rooms("D", "E", 2)
    graph.connect_rooms("E", "F", 3)

    return graph


class TestOmegaAlgorithms(unittest.TestCase):

    def setUp(self):
        self.graph = create_test_graph()

    def test_dijkstra_finds_optimal_path(self):
        path, cost = dijkstra(self.graph, "A", "F")

        self.assertIsNotNone(path)
        self.assertEqual(cost, 10)
        self.assertEqual(path[0], "A")
        self.assertEqual(path[-1], "F")

    def test_astar_finds_optimal_path(self):
        path, cost, nodes = astar(self.graph, "A", "F")

        self.assertIsNotNone(path)
        self.assertEqual(cost, 10)
        self.assertGreater(nodes, 0)

    def test_dijkstra_and_astar_agree(self):
        _, dijkstra_cost = dijkstra(self.graph, "A", "F")
        _, astar_cost, _ = astar(self.graph, "A", "F")

        self.assertEqual(dijkstra_cost, astar_cost)

    def test_unreachable_room(self):
        self.graph.add_room("G", "normal", (5, 5))

        path, cost = dijkstra(self.graph, "A", "G")

        self.assertIsNone(path)
        self.assertEqual(cost, float("inf"))

    def test_minimax_and_alpha_beta_agree(self):
        standard_stats = {"nodes": 0}
        alpha_beta_stats = {"nodes": 0}

        standard_score, standard_move = minimax(
            self.graph, "B", "C", 3, True, standard_stats
        )

        alpha_score, alpha_move = minimax_alpha_beta(
            self.graph, "B", "C", 3, True,
            stats=alpha_beta_stats
        )

        self.assertEqual(standard_score, alpha_score)
        self.assertEqual(standard_move, alpha_move)

    def test_alpha_beta_explores_no_more_nodes(self):
        standard_stats = {"nodes": 0}
        alpha_beta_stats = {"nodes": 0}

        minimax(
            self.graph, "B", "C", 4, True, standard_stats
        )

        minimax_alpha_beta(
            self.graph, "B", "C", 4, True,
            stats=alpha_beta_stats
        )

        self.assertLessEqual(
            alpha_beta_stats["nodes"],
            standard_stats["nodes"]
        )

    def test_robot_coordination_prevents_collision(self):
        reservations = {
            "rooms": {},
            "edges": {}
        }

        first_robot = plan_with_reservations(
            "ROBOT-1",
            ["A", "D"],
            reservations
        )

        second_robot = plan_with_reservations(
            "ROBOT-2",
            ["C", "D"],
            reservations
        )

        self.assertIsNotNone(first_robot)
        self.assertIsNotNone(second_robot)

        first_arrival = next(
            step["time"]
            for step in first_robot
            if step["room"] == "D"
        )

        second_arrival = next(
            step["time"]
            for step in second_robot
            if step["room"] == "D"
        )

        self.assertNotEqual(first_arrival, second_arrival)

    
    def test_robot_coordination_prevents_head_on_collision(self):
        reservations = {
        "rooms": {},
        "edges": {}
    }

     # Robot 1 moves from A to B
        first_robot = plan_with_reservations(
        "ROBOT-1",
        ["A", "B"],
        reservations
    )

    # Robot 2 attempts to move from B to A
        second_robot = plan_with_reservations(
        "ROBOT-2",
        ["B", "A"],
        reservations
    )

        self.assertIsNotNone(first_robot)

    # The second robot must not perform
    # a head-on collision with the first robot
        self.assertIsNone(second_robot)



    def test_task_allocation_assigns_compatible_tasks(self):
        robots = [
            Robot("ROBOT-1", "Scout", "A", energy=100),
            Robot("ROBOT-2", "Engineer", "B", energy=100),
            Robot("ROBOT-3", "Carrier", "C", energy=100)
        ]

        tasks = [
            {
                "id": "EXPLORE-1",
                "required_role": "Scout",
                "target": "D",
                "reward": 40
            },
            {
                "id": "REPAIR-1",
                "required_role": "Engineer",
                "target": "B",
                "reward": 50
            },
            {
                "id": "CARRY-1",
                "required_role": "Carrier",
                "target": "E",
                "reward": 30
            }
        ]

        assignments = assign_tasks(
            robots,
            tasks,
            self.graph
        )

        self.assertEqual(len(assignments), 3)

        self.assertEqual(
            assignments["ROBOT-1"]["task"],
            "EXPLORE-1"
        )

        self.assertEqual(
            assignments["ROBOT-2"]["task"],
            "REPAIR-1"
        )

        self.assertEqual(
            assignments["ROBOT-3"]["task"],
            "CARRY-1"
        )

        self.assertEqual(
            len(set(
                assignment["task"]
                for assignment in assignments.values()
            )),
            len(assignments)
        )



    def test_dynamic_events_update_graph_correctly(self):
        # Test 1: Close an existing corridor
        result = apply_event(
            self.graph,
            {
                "type": "close_corridor",
                "room1": "A",
                "room2": "B"
            }
        )

        self.assertTrue(result)
        self.assertIsNone(self.graph.get_cost("A", "B"))
        self.assertIsNone(self.graph.get_cost("B", "A"))

        # Test 2: Reopen the corridor
        result = apply_event(
            self.graph,
            {
                "type": "open_corridor",
                "room1": "A",
                "room2": "B",
                "cost": 5
            }
        )

        self.assertTrue(result)
        self.assertEqual(self.graph.get_cost("A", "B"), 5)
        self.assertEqual(self.graph.get_cost("B", "A"), 5)

        # Test 3: Increase corridor cost
        result = apply_event(
            self.graph,
            {
                "type": "increase_cost",
                "room1": "A",
                "room2": "B",
                "extra_cost": 3
            }
        )

        self.assertTrue(result)
        self.assertEqual(self.graph.get_cost("A", "B"), 8)
        self.assertEqual(self.graph.get_cost("B", "A"), 8)



    def test_partial_observability_limits_robot_knowledge(self):
        knowledge = RobotKnowledge("A")

        # Robot explores its starting room
        newly_discovered = knowledge.explore(
            self.graph,
            "A"
        )

        # A should reveal its direct neighbors B and C
        self.assertEqual(set(newly_discovered), {"B", "C"})

        # Create a graph using only the robot's knowledge
        known_graph = knowledge.to_graph()

        # The robot should know A, B and C
        self.assertIn("A", known_graph.rooms)
        self.assertIn("B", known_graph.rooms)
        self.assertIn("C", known_graph.rooms)

        # The robot should not know room F yet
        self.assertNotIn("F", known_graph.rooms)

        # The robot cannot plan a route to an unknown room
        path, cost = dijkstra(
            known_graph,
            "A",
            "F"
        )

        self.assertIsNone(path)
        self.assertEqual(cost, float("inf"))

        # After exploring B, the robot should discover D
        newly_discovered = knowledge.explore(
            self.graph,
            "B"
        )

        self.assertIn("D", newly_discovered)

        # F should still remain unknown
        self.assertNotIn("F", knowledge.known_rooms)


    def test_irreversible_decisions_prevent_reopening(self):
        manager = DecisionManager()

        # Save original corridor cost
        original_cost = self.graph.get_cost("A", "B")
        self.assertEqual(original_cost, 2)

        # Permanently seal corridor A-B
        result = manager.seal_corridor(
            self.graph,
            "A",
            "B"
        )

        self.assertTrue(result)

        # Verify corridor has been removed
        self.assertIsNone(
            self.graph.get_cost("A", "B")
        )

        self.assertIsNone(
            self.graph.get_cost("B", "A")
        )

        # Attempt to reopen permanently sealed corridor
        result = manager.reopen_corridor(
            self.graph,
            "A",
            "B",
            cost=5
        )

        self.assertFalse(result)

        # Verify corridor remains closed
        self.assertIsNone(
            self.graph.get_cost("A", "B")
        )

        # Verify decision history
        self.assertEqual(len(manager.decisions), 1)

        self.assertEqual(
            manager.decisions[0]["action"],
            "SEAL_CORRIDOR"
        )

        self.assertTrue(
            manager.decisions[0]["irreversible"]
        )



    def test_knapsack_finds_optimal_combination(self):
        artifacts = [
            {"name": "Alien Crystal", "weight": 2, "value": 40},
            {"name": "Energy Core", "weight": 3, "value": 50},
            {"name": "Ancient Data", "weight": 1, "value": 30},
            {"name": "Plasma Device", "weight": 4, "value": 70}
        ]

        selected, total_weight, total_value = knapsack(
            artifacts, capacity=5
        )

        self.assertEqual(total_weight, 5)
        self.assertEqual(total_value, 100)

        selected_names = [item["name"] for item in selected]

        self.assertEqual(
            selected_names,
            ["Ancient Data", "Plasma Device"]
        )


    

    def test_disabled_robot_cannot_move(self):
            graph = Graph()
            graph.add_room("A")
            graph.add_room("B")
            graph.connect_rooms("A", "B", 2)

            robot = Robot("OMEGA-01", "Scout", "A")
            robot.health = 0

            result = robot.move_to(graph, "B")

            self.assertFalse(result)
            self.assertEqual(robot.position, "A")
            self.assertEqual(robot.energy, 100)


if __name__ == "__main__":
    unittest.main(verbosity=2)

