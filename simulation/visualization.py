import pygame
from algorithms.minimax import choose_safe_move

class Visualization:
    def __init__(self, width=1000, height=700):
        pygame.init()

        self.width = width
        self.height = height

        self.screen = pygame.display.set_mode(
            (self.width, self.height)
        )

        pygame.display.set_caption(
            "OMEGA PROTOCOL - Alien Megastructure"
        )

        self.clock = pygame.time.Clock()
        self.font = pygame.font.SysFont("Arial", 22)
        self.small_font = pygame.font.SysFont("Arial", 16)

        self.positions = {
        "A": (150, 270),
        "B": (350, 120),
        "C": (350, 420),
        "D": (550, 270),
        "E": (750, 120),
        "F": (850, 420)

        }

        self.selected_robot = 0
        self.message = "Select a robot using keys 1, 2 or 3."
        self.total_moves = 0
        self.hostile_attacks = 0

    def draw_map(self, graph, robots=None, enemies=None, knowledge=None):
        self.screen.fill((12, 17, 30))
        display_graph = knowledge.to_graph() if knowledge else graph

        # Draw corridors
        for room, neighbors in display_graph.edges.items():
            x1, y1 = self.positions[room]

            for neighbor, cost in neighbors.items():
                if room < neighbor:
                    x2, y2 = self.positions[neighbor]

                    pygame.draw.line(
                        self.screen,
                        (90, 110, 140),
                        (x1, y1),
                        (x2, y2),
                        5
                    )

                    text = self.small_font.render(
                        str(cost), True, (220, 220, 220)
                    )

                    self.screen.blit(
                        text,
                        ((x1 + x2) // 2, (y1 + y2) // 2)
                    )

        # Draw rooms
        for room in display_graph.rooms:
            x, y = self.positions[room]

            pygame.draw.circle(
                self.screen,
                (35, 130, 190),
                (x, y),
                32
            )

            label = self.font.render(
                room, True, (255, 255, 255)
            )

            self.screen.blit(label, (x - 7, y - 12))


        
        # Draw robots
        if robots:
            for index, robot in enumerate(robots):

                # Hide robots in rooms unknown to selected robot
                if robot.position not in display_graph.rooms:
                    continue

                x, y = self.positions[robot.position]

                color = (30, 220, 120)

                if index == self.selected_robot:
                    pygame.draw.circle(
                        self.screen,
                        (255, 230, 70),
                        (x, y - 12 - index * 12),
                        17,
                        2
                    )

                pygame.draw.circle(
                    self.screen,
                    color,
                    (x, y - 12 - index * 12),
                    12
                )


     

        # Draw enemies
        if enemies:
            for enemy in enemies:
                if enemy.position not in display_graph.rooms:
                    continue
                x, y = self.positions[enemy.position]

                pygame.draw.circle(
                    self.screen,
                    (230, 50, 65),
                    (x, y + 15),
                    15
                )

        # Title
        title = self.font.render(
            "OMEGA PROTOCOL - SURVIVAL SIMULATION",
            True,
            (255, 255, 255)
        )
        self.screen.blit(title, (30, 25))

        # Robot information
        if robots:
            selected = robots[self.selected_robot]

            info = [
                f"Selected: {selected.robot_id} ({selected.role})",
                f"Position: {selected.position}",
                f"Health: {selected.health}",
                f"Energy: {selected.energy}"
            ]

            for index, line in enumerate(info):
                text = self.small_font.render(
                    line, True, (220, 230, 240)
                )
                self.screen.blit(text, (30, 520 + index * 23))

        
        # MISSION STATISTICS PANEL
        total_rooms = len(graph.rooms)

        if knowledge is not None:
            discovered_rooms = len(knowledge.known_rooms)
        else:
            discovered_rooms = total_rooms

        exploration = (
            discovered_rooms / total_rooms * 100
            if total_rooms > 0 else 0
        )

        # Determine mission status
        if any(robot.health <= 0 for robot in robots):
            mission_status = "FAILED"
            status_color = (255, 60, 60)

        elif any(
            robot.position == enemy.position
            for robot in robots
            for enemy in enemies
        ) or any(robot.health <= 30 for robot in robots):
            mission_status = "DANGER"
            status_color = (255, 180, 40)

        else:
            mission_status = "ACTIVE"
            status_color = (50, 220, 120)


        stats_lines = [
            "MISSION STATISTICS",
            f"Exploration: {discovered_rooms}/{total_rooms}",
            f"Progress: {exploration:.1f}%",
            f"Total moves: {self.total_moves}",
            f"Hostile attacks: {self.hostile_attacks}",
            f"Mission status: {mission_status}"
        ]

        # Add robot statistics to the same panel
        for robot in robots:
            stats_lines.append(
                f"{robot.robot_id}: HP {robot.health} | EN {robot.energy}"
            )

        for index, line in enumerate(stats_lines):
            if line.startswith("Mission status"):
                color = status_color
            elif line.startswith("MISSION"):
                color = (100, 200, 255)
            else:
                color = (220, 230, 240)

            text = self.small_font.render(
                line, True, color
            )

            self.screen.blit(
                text,
                (350, 475 + index * 22)
            )

            


        # Controls
        controls = [
            "CONTROLS:",
            "1 / 2 / 3 = Select robot",
            "A / B / C / D / E / F = Move to room",
            "M = Minimax strategic move",
            "ESC = Exit simulation"
    ]
        for index, line in enumerate(controls):
            text = self.small_font.render(
                line, True, (180, 200, 220)
            )
            self.screen.blit(text, (650, 550 + index * 23))

        message_text = self.small_font.render(
            self.message, True, (255, 220, 100)
        )
        self.screen.blit(message_text, (30, 650))

        pygame.display.flip()

   
        
    def run(self, graph, robots=None, enemies=None, knowledge=None):
        running = True
        robots = robots or []
        enemies = enemies or []

        while running:
            for event in pygame.event.get():

                if event.type == pygame.QUIT:
                    running = False

                elif event.type == pygame.KEYDOWN:

                    if event.key == pygame.K_ESCAPE:
                        running = False

                    # Select robot
                    elif event.key in (
                        pygame.K_1,
                        pygame.K_2,
                        pygame.K_3
                    ):
                        index = event.key - pygame.K_1

                        if index < len(robots):
                            self.selected_robot = index
                            self.message = (
                                f"Selected {robots[index].robot_id}"
                            )




                    
                    # Strategic movement using Minimax
                    elif event.key == pygame.K_m:

                        if not robots or not enemies:
                            self.message = "No robot or enemy available!"
                            continue

                        robot = robots[self.selected_robot]
                        enemy = enemies[0]

                        # Use only the robot's known map
                        known_graph = robot.knowledge.to_graph()

                        # Check whether enemy's room is known
                        if enemy.position not in known_graph.rooms:
                            self.message = (
                                "Enemy location is outside known map!"
                            )
                            continue

                        best_move, safety_score = choose_safe_move(
                            known_graph,
                            robot.position,
                            enemy.position,
                            depth=3
                        )

                        if best_move == robot.position:
                            self.message = (
                                f"Minimax recommends staying. "
                                f"Safety score: {safety_score}"
                            )
                        else:
                            moved = robot.move_to(graph, best_move)

                            if moved:
                                self.total_moves += 1
                                self.message = (
                                    f"Minimax selected {best_move}. "
                                    f"Safety score: {safety_score}"
                                )

                        for enemy in enemies:
                            decision = enemy.take_turn(graph, robots)

                            if decision.get("action") == "ATTACK":
                                self.hostile_attacks += 1

                        # Enemy reacts after strategic decision
                        for enemy in enemies:
                            decision = enemy.take_turn(graph, robots)

                            if decision.get("action") == "ATTACK":
                                self.hostile_attacks += 1


                    # Move selected robot
                    elif event.unicode.upper() in "ABCDEF":

                        if not robots:
                            continue

                        destination = event.unicode.upper()
                        robot = robots[self.selected_robot]

                        if destination not in graph.rooms:
                            self.message = "Unknown room!"
                            continue

                        moved = robot.move_to(graph, destination)

                        if moved:
                            self.total_moves += 1

                            self.message = (
                                f"{robot.robot_id} moved to {destination}"
                            )

                            # Enemy reacts after robot movement
                            for enemy in enemies:
                                decision = enemy.take_turn(graph, robots)

                                if decision.get("action") == "ATTACK":
                                    self.hostile_attacks += 1

                        else:
                            self.message = (
                                f"Cannot move to {destination}. "
                                "Room may be unknown, unreachable "
                                "or energy may be insufficient."
                            )

            # Display the selected robot's personal knowledge
            selected_knowledge = (
                robots[self.selected_robot].knowledge
                if robots else knowledge
            )

            self.draw_map(
                graph,
                robots,
                enemies,
                selected_knowledge
            )

            self.clock.tick(30)

        pygame.quit()
