from algorithms.dijkstra import dijkstra


def evaluate_state(graph, robot_room, enemy_room):
    """
    Evaluates the safety of the robot.
    Higher score means a safer distance from the enemy.
    """

    if robot_room == enemy_room:
        return -1000

    path, distance = dijkstra(graph, robot_room, enemy_room)

    if path is None:
        return 100

    return distance * 10


def get_possible_moves(graph, current_room):
    """
    Returns all possible moves, including staying in the current room.
    """

    moves = list(graph.get_neighbors(current_room).keys())
    moves.append(current_room)

    return sorted(set(moves))


def minimax(graph, robot_room, enemy_room, depth,
            maximizing_player, stats=None):
    """
    Standard Minimax algorithm.
    """

    if stats is not None:
        stats["nodes"] += 1

    if robot_room == enemy_room:
        return -1000, robot_room

    if depth == 0:
        return evaluate_state(graph, robot_room, enemy_room), robot_room

    if maximizing_player:
        best_score = float("-inf")
        best_move = robot_room

        for next_room in get_possible_moves(graph, robot_room):
            score, _ = minimax(
                graph,
                next_room,
                enemy_room,
                depth - 1,
                False,
                stats
            )

            if score > best_score:
                best_score = score
                best_move = next_room

        return best_score, best_move

    else:
        best_score = float("inf")
        best_move = enemy_room

        for next_room in get_possible_moves(graph, enemy_room):
            score, _ = minimax(
                graph,
                robot_room,
                next_room,
                depth - 1,
                True,
                stats
            )

            if score < best_score:
                best_score = score
                best_move = next_room

        return best_score, best_move


def minimax_alpha_beta(graph, robot_room, enemy_room, depth,
                       maximizing_player, alpha=float("-inf"),
                       beta=float("inf"), stats=None):
    """
    Minimax with Alpha-Beta Pruning.
    """

    if stats is not None:
        stats["nodes"] += 1

    if robot_room == enemy_room:
        return -1000, robot_room

    if depth == 0:
        return evaluate_state(graph, robot_room, enemy_room), robot_room

    if maximizing_player:
        best_score = float("-inf")
        best_move = robot_room

        for next_room in get_possible_moves(graph, robot_room):
            score, _ = minimax_alpha_beta(
                graph,
                next_room,
                enemy_room,
                depth - 1,
                False,
                alpha,
                beta,
                stats
            )

            if score > best_score:
                best_score = score
                best_move = next_room

            alpha = max(alpha, best_score)

            if beta <= alpha:
                break

        return best_score, best_move

    else:
        best_score = float("inf")
        best_move = enemy_room

        for next_room in get_possible_moves(graph, enemy_room):
            score, _ = minimax_alpha_beta(
                graph,
                robot_room,
                next_room,
                depth - 1,
                True,
                alpha,
                beta,
                stats
            )

            if score < best_score:
                best_score = score
                best_move = next_room

            beta = min(beta, best_score)

            if beta <= alpha:
                break

        return best_score, best_move


def choose_safe_move(graph, robot_room, enemy_room, depth=3):
    """
    Chooses the robot's safest move using Alpha-Beta Pruning.
    """

    score, best_move = minimax_alpha_beta(
        graph,
        robot_room,
        enemy_room,
        depth,
        True
    )

    return best_move, score


def compare_minimax(graph, robot_room, enemy_room, depth=3):
    """
    Compares standard Minimax with Alpha-Beta Pruning.
    """

    minimax_stats = {"nodes": 0}
    alpha_beta_stats = {"nodes": 0}

    minimax_score, minimax_move = minimax(
        graph,
        robot_room,
        enemy_room,
        depth,
        True,
        minimax_stats
    )

    alpha_beta_score, alpha_beta_move = minimax_alpha_beta(
        graph,
        robot_room,
        enemy_room,
        depth,
        True,
        stats=alpha_beta_stats
    )

    return {
        "minimax": {
            "move": minimax_move,
            "score": minimax_score,
            "nodes": minimax_stats["nodes"]
        },
        "alpha_beta": {
            "move": alpha_beta_move,
            "score": alpha_beta_score,
            "nodes": alpha_beta_stats["nodes"]
        }
    }
