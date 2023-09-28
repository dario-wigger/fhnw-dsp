#!/usr/bin/env python3
import random
from enum import Enum, auto
from math import ceil
from operator import gt, lt


class Shape(Enum):
    ROCK = auto()
    PAPER = auto()
    SCISSOR = auto()
    SPOCK = auto()
    LIZZARD = auto()


class Result(Enum):
    PLAYER_WINS = 1
    COMPUTER_WINS = -1
    DRAW = 0


class Game:
    def __init__(self, player_name: str, max_rounds: int = 3) -> None:
        assert len(Shape) % 2 == 1, "Number of shapes must be odd"
        assert max_rounds % 2 == 1, "Number of rounds should be odd"
        self.max_rounds = max_rounds
        self.player_name = player_name
        self.results: list[Result] = []

    @staticmethod
    def decide(first: Shape, second: Shape) -> Result:
        if first == second:
            return Result.DRAW

        oper = lt if (first.value % 2) == (second.value % 2) else gt

        if oper(first.value, second.value):
            return Result.PLAYER_WINS
        else:
            return Result.COMPUTER_WINS

    @staticmethod
    def print_outcomes() -> None:
        for a in Shape:
            for b in Shape:
                if Game.decide(a, b) == Result.PLAYER_WINS:
                    print(f"{a.name.lower()} beats {b.name.lower()}")

    @staticmethod
    def _is_finished(results: list[Result], max_rounds: int) -> bool:
        both_players_can_still_win = abs(sum(r.value for r in results)) < ceil(
            max_rounds / 2
        )
        less_than_max_rounds = len(results) < max_rounds
        is_currently_tie = sum(r.value for r in results) == 0

        return (not both_players_can_still_win) or (
            not less_than_max_rounds and not is_currently_tie
        )

    def is_finished(self) -> bool:
        return Game._is_finished(self.results, self.max_rounds)

    def get_scores(self) -> tuple[int, int]:
        player_score = 0
        computer_score = 0

        for r in self.results:
            match r:
                case Result.PLAYER_WINS:
                    player_score += 1

                case Result.COMPUTER_WINS:
                    computer_score += 1

        return (player_score, computer_score)

    @staticmethod
    def get_player_choice() -> Shape:
        while True:
            try:
                choices = [f"{i + 1}: {s.name.lower()}" for i, s in enumerate(Shape)]
                prompt = "Please choose one:\n" + "\n".join(choices) + "\n"
                player_choice = Shape(int(input(prompt)))

            except ValueError:
                print("invalid choice, please try again")
                continue

            else:
                return player_choice

    @staticmethod
    def get_computer_choice() -> Shape:
        return random.choice(list(Shape))

    def play(self) -> None:
        player_choice = Game.get_player_choice()
        computer_choice = Game.get_computer_choice()

        print(f"you chose: {player_choice.name.lower()}")
        print(f"computer chose: {computer_choice.name.lower()}")

        result = Game.decide(player_choice, computer_choice)
        print(result.name.lower().replace("_", " "))
        self.results.append(result)


if __name__ == "__main__":
    player_name = input("Please enter your name: ")
    g = Game(player_name, max_rounds=3)
    while not g.is_finished():
        g.play()

    player_score, computer_score = g.get_scores()
    if player_score > computer_score:
        print(f"Congratulations {player_name}, you win the game")

    else:
        print(f"Sorry {player_name} the computer wins the game")

    print("Final Score")
    print(f"{player_name}: {player_score}")
    print(f"Computer: {computer_score}")
