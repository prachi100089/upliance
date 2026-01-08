from typing import Dict
import random

# --------------------------------------------------
# Google ADK fallback for local execution
# --------------------------------------------------
try:
    from google.adk import Agent, tool
except Exception:
    def tool(fn):
        return fn

    class Agent:
        def __init__(self, *args, **kwargs):
            pass


# --------------------------------------------------
# Game State
# --------------------------------------------------
game_state: Dict = {
    "round": 1,
    "max_rounds": 3,
    "user_score": 0,
    "bot_score": 0,
    "user_bomb_used": False,
    "bot_bomb_used": False,
    "game_over": False,
}

VALID_MOVES = ["rock", "paper", "scissors", "bomb"]


# --------------------------------------------------
# Tools
# --------------------------------------------------

@tool
def validate_move(move: str, state: Dict) -> Dict:
    """Validate user input and bomb usage."""
    move = move.lower().strip()

    if move not in VALID_MOVES:
        return {"valid": False, "reason": "Invalid move"}

    if move == "bomb" and state["user_bomb_used"]:
        return {"valid": False, "reason": "Bomb already used"}

    return {"valid": True, "reason": None}


@tool
def resolve_round(user_move: str, bot_move: str) -> Dict:
    """Resolve round outcome based on game rules."""

    # Highest-priority edge case
    if user_move == "bomb" and bot_move == "bomb":
        return {"winner": "draw", "explanation": "Bomb vs Bomb is a draw"}

    if user_move == bot_move:
        return {"winner": "draw", "explanation": "Both played the same move"}

    if user_move == "bomb":
        return {"winner": "user", "explanation": "Bomb beats everything"}

    if bot_move == "bomb":
        return {"winner": "bot", "explanation": "Bomb beats everything"}

    rules = {
        "rock": "scissors",
        "scissors": "paper",
        "paper": "rock",
    }

    if rules[user_move] == bot_move:
        return {"winner": "user", "explanation": f"{user_move} beats {bot_move}"}

    return {"winner": "bot", "explanation": f"{bot_move} beats {user_move}"}


@tool
def update_game_state(
    state: Dict,
    user_move: str,
    bot_move: str,
    round_result: Dict,
) -> Dict:
    """Update scores, bomb usage, and round progression."""

    if user_move == "bomb":
        state["user_bomb_used"] = True
    if bot_move == "bomb":
        state["bot_bomb_used"] = True

    if round_result["winner"] == "user":
        state["user_score"] += 1
    elif round_result["winner"] == "bot":
        state["bot_score"] += 1

    state["round"] += 1

    if state["round"] > state["max_rounds"]:
        state["game_over"] = True

    return state


# --------------------------------------------------
# Agent Definition
# --------------------------------------------------
agent = Agent(
    name="RPSPlusReferee",
    instructions="""
You are a referee for Rock–Paper–Scissors–Plus.
Explain rules briefly, prompt for moves, validate input using tools,
resolve rounds, track state, and end the game after 3 rounds.
Be clear and concise.
""",
    tools=[validate_move, resolve_round, update_game_state],
)


# --------------------------------------------------
# Game Loop (CLI)
# --------------------------------------------------

def explain_rules():
    print(
        """Welcome to Rock–Paper–Scissors–Plus!
- Best of 3 rounds
- Moves: rock, paper, scissors, bomb
- Bomb can be used once and beats everything
- Invalid input wastes the round
Let's play!
"""
    )


def bot_choose_move(state: Dict) -> str:
    if not state["bot_bomb_used"]:
        return random.choice(VALID_MOVES)
    return random.choice(["rock", "paper", "scissors"])


def run_game():
    explain_rules()

    while not game_state["game_over"]:
        print(f"\nRound {game_state['round']}")
        user_move = input("Your move: ")

        validation = validate_move(user_move, game_state)

        if not validation["valid"]:
            print(f"Invalid move: {validation['reason']}. Round wasted.")
            game_state["round"] += 1
            if game_state["round"] > game_state["max_rounds"]:
                game_state["game_over"] = True
            continue

        bot_move = bot_choose_move(game_state)
        result = resolve_round(user_move.lower(), bot_move)

        update_game_state(game_state, user_move.lower(), bot_move, result)

        print(f"You played: {user_move}")
        print(f"Bot played: {bot_move}")
        print(f"Result: {result['winner']} — {result['explanation']}")

    print("\n--- Final Result ---")
    print(f"User score: {game_state['user_score']}")
    print(f"Bot score: {game_state['bot_score']}")

    if game_state["user_score"] > game_state["bot_score"]:
        print("🏆 You win!")
    elif game_state["bot_score"] > game_state["user_score"]:
        print("🤖 Bot wins!")
    else:
        print("🤝 It's a draw!")


if __name__ == "__main__":
    run_game()
