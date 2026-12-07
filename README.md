# Dani's Trivia Game

A command-line trivia game where players can answer randomized multiple-choice questions, select categories and difficulties, manage the question bank, and keep track of their scores and quiz history.

## Setup

Requires Python 3.11 or newer. Only Python standard library modules are used. Open a terminal in the Trivia_Project folder and run:

python menu.py


## How to play

1. Choose Start Game.
2. Select an existing player or create a new one.
3. Choose a category, difficulty, and number of questions.
4. Enter the number beside each answer.
5. Review your score, missed questions, and category breakdown.

## Menu guide

- Start Game: Play a randomized trivia round.
- View High Scores: View scores in descending order or reset them with confirmation.
- Manage Questions: View, add, edit, archive, reactivate, delete, or search questions.
- Quiz History: View saved quiz results.
- Settings: Change the typewriter effect, speed, and delay for the current session.
- About: View project information.
- Exit: Close the program.
- Manage Players: Create or rename players and review saved category performance.

## Project files

- menu.py: Main menu and navigation.
- game_logic.py: Player selection, round setup, and gameplay.
- models.py: TriviaQuestion, Player, and QuizRound classes.
- quiz.py: Question filtering and random selection.
- storage.py: JSON loading and saving.
- pages.py: Management screens, high scores, history, and settings.
- global_functions.py: Shared input validation and typewriter effect.
- data/: Question bank, player profiles, and quiz history.
- test_trivia.py: Automated unit tests.
- reflection.md: Personal reflection on the project.

## Testing

From the project folder, run:

python test_trivia.py

