import random

def player(user_move, opponent_history=None):
    if opponent_history is None:
        opponent_history = []
    
    # Track the current move in history
    opponent_history.append(user_move)

    # Need at least 5 moves in history to evaluate 4-move patterns + 1 outcome
    if len(opponent_history) < 5:
        return random.choice(["R", "P", "S"])

    # 1. Build N-gram pattern frequency map from all past moves
    # We look at length-4 sequences and count what came 5th
    n = 4
    play_order = {}
    
    for i in range(len(opponent_history) - n):
        pattern = "".join(opponent_history[i : i + n])
        next_move = opponent_history[i + n]
        
        if pattern not in play_order:
            play_order[pattern] = {"R": 0, "P": 0, "S": 0}
        
        play_order[pattern][next_move] += 1

    # 2. Get the player's most recent 4-move pattern
    recent_pattern = "".join(opponent_history[-n:])

    # 3. Predict the player's next move based on historical frequency
    if recent_pattern in play_order:
        predictions = play_order[recent_pattern]
        # Find the move the player chooses most often after this pattern
        predicted_user_move = max(predictions, key=predictions.get)
    else:
        # Fallback if this exact pattern hasn't been seen before:
        # Predict they repeat their previous move
        predicted_user_move = opponent_history[-1]

    # 4. Return the counter move
    counter = {"R": "P", "P": "S", "S": "R"}
    return counter[predicted_user_move]