import random
from typing import Dict

from google.adk.agents import Agent


# =========================
# GAME STATE (PERSISTENT)
# =========================

game_state: Dict = {
    "current_round": 1,
    "max_rounds": 3,
    "user_score": 0,
    "bot_score": 0,
    "user_bomb_used": False,
    "bot_bomb_used": False,
    "game_over": False
}


# =========================
# TOOLS (EXPLICIT FUNCTIONS)
# =========================

def validate_move(move: str) -> Dict:
    """
    Validates user input and bomb constraint.
    """
    move = move.strip().lower()
    valid_moves = ["rock", "paper", "scissors", "bomb"]

    if move not in valid_moves:
        return {"valid": False, "reason": "Invalid move"}

    if move == "bomb" and game_state["user_bomb_used"]:
        return {"valid": False, "reason": "Bomb already used"}

    return {"valid": True, "move": move}


def resolve_round(user_move: str, bot_move: str) -> str:
    """
    Pure game logic to determine winner.
    """
    if user_move == bot_move:
        return "draw"

    if user_move == "bomb" and bot_move != "bomb":
        return "user"

    if bot_move == "bomb" and user_move != "bomb":
        return "bot"

    rules = {
        "rock": "scissors",
        "scissors": "paper",
        "paper": "rock"
    }

    return "user" if rules[user_move] == bot_move else "bot"


def update_game_state(round_result: str, user_move: str, bot_move: str) -> Dict:
    """
    Mutates state and advances round.
    """
    if user_move == "bomb":
        game_state["user_bomb_used"] = True

    if bot_move == "bomb":
        game_state["bot_bomb_used"] = True

    if round_result == "user":
        game_state["user_score"] += 1
    elif round_result == "bot":
        game_state["bot_score"] += 1

    game_state["current_round"] += 1

    if game_state["current_round"] > game_state["max_rounds"]:
        game_state["game_over"] = True

    return game_state


# =========================
# BOT MOVE SELECTION
# =========================

def get_bot_move() -> str:
    moves = ["rock", "paper", "scissors"]
    if not game_state["bot_bomb_used"]:
        moves.append("bomb")
    return random.choice(moves)


# =========================
# GOOGLE ADK AGENT
# =========================
# NOTE:
# Your ADK version allows ONLY name + tools.
# No instructions/system_prompt fields.

agent = Agent(
    name="game_referee_agent",
    tools=[
        validate_move,
        resolve_round,
        update_game_state
    ],
)


# =========================
# CLI GAME LOOP
# =========================

def explain_rules():
    print("\nGame Rules:")
    print("1. Best of 3 rounds")
    print("2. Moves: rock, paper, scissors, bomb")
    print("3. Bomb can be used once and beats all moves")
    print("4. Invalid input wastes the round")
    print("5. Game ends automatically after 3 rounds\n")


def run_game():
    explain_rules()

    while not game_state["game_over"]:
        print(f"--- Round {game_state['current_round']} ---")
        user_input = input("Enter your move: ")

        validation = validate_move(user_input)
        bot_move = get_bot_move()

        if not validation["valid"]:
            print(f"Invalid input: {validation['reason']}")
            round_result = "bot"
            user_move = "invalid"
        else:
            user_move = validation["move"]
            round_result = resolve_round(user_move, bot_move)

        update_game_state(round_result, user_move, bot_move)

        print(f"User move: {user_move}")
        print(f"Bot move: {bot_move}")

        if round_result == "draw":
            print("Round result: Draw")
        elif round_result == "user":
            print("Round result: You win")
        else:
            print("Round result: Bot wins")

        print(
            f"Score -> You: {game_state['user_score']} | "
            f"Bot: {game_state['bot_score']}\n"
        )

    print("=== GAME OVER ===")
    if game_state["user_score"] > game_state["bot_score"]:
        print("Final Result: You win the game!")
    elif game_state["bot_score"] > game_state["user_score"]:
        print("Final Result: Bot wins the game!")
    else:
        print("Final Result: Draw!")


if __name__ == "__main__":
    run_game()
