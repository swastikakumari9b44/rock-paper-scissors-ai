import random

def play(player1, player2, num_games, verbose=False):

    p1_prev_play = ""
    p2_prev_play = ""

    p1_score = 0
    p2_score = 0
    ties = 0

    for i in range(num_games):

        p1_play = player1(p2_prev_play)
        p2_play = player2(p1_prev_play)

        p1_prev_play = p1_play
        p2_prev_play = p2_play

        if p1_play == p2_play:
            ties += 1
            winner = "Tie"

        elif (p1_play == "R" and p2_play == "S") or \
             (p1_play == "P" and p2_play == "R") or \
             (p1_play == "S" and p2_play == "P"):

            p1_score += 1
            winner = "Player 1"

        else:
            p2_score += 1
            winner = "Player 2"

        if verbose:
            print("Player 1:", p1_play, "| Player 2:", p2_play, "|", winner)

    games = p1_score + p2_score

    win_rate = p1_score / games if games > 0 else 0

    print("Player 1 wins:", p1_score)
    print("Player 2 wins:", p2_score)
    print("Ties:", ties)
    print("Win rate:", win_rate)

    return win_rate


def quincy(prev_play, counter=[0]):

    counter[0] += 1
    choices = ["R", "R", "P", "P", "S"]
    return choices[counter[0] % len(choices)]


def abbey(prev_play, opponent_history=[]):

    if prev_play != "":
        opponent_history.append(prev_play)

    if len(opponent_history) < 2:
        return random.choice(["R","P","S"])

    last = opponent_history[-1]

    if last == "R":
        return "P"
    if last == "P":
        return "S"
    return "R"


def kris(prev_play):
    return "P"


def mrugesh(prev_play, opponent_history=[]):

    if prev_play != "":
        opponent_history.append(prev_play)

    if len(opponent_history) < 10:
        return random.choice(["R","P","S"])

    most_common = max(set(opponent_history), key=opponent_history.count)

    if most_common == "R":
        return "P"
    if most_common == "P":
        return "S"
    return "R"