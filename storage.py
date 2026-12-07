# JSON load/save functions
import json # Import the json module for reading and writing JSON files
from models import TriviaQuestion, Player # Import the TriviaQuestion and Player classes from the models module

# region DATA FILES

DATA_FILE = "data/trivia.json" # Define a constant for the path to the JSON file where trivia questions are stored
PLAYER_FILE = "data/players.json" # Define a constant for the path to the JSON file where player data is stored
HISTORY_FILE = "data/quiz_history.json" # Define a constant for the path to the JSON file where quiz history is stored

# endregion

# region QUESTION STORAGE

def load_questions():

    try:
        with open(DATA_FILE, "r", encoding="utf-8") as file: # Open the JSON file in read mode
            data = json.load(file) # Load the JSON data from the file
            questions = [] # Initialize an empty list to store TriviaQuestion objects

        for item in data["questions"]: # Iterate over each item in the loaded JSON data
            question = TriviaQuestion(
                item["id"], # Set the question ID
                item["prompt"], # Set the question prompt
                item["choices"], # Set the question choices
                item["correct_index"], # Set the question correct answer index
                item["category"], # Set the question category
                item["difficulty"], # Set the question difficulty
                item["explanation"], # Set the question explanation
                item["active"] # Set the question active status
            )
            valid, message = question.is_valid() # Check the question before adding it to the list
            if not valid:
                raise ValueError(message)
            for existing in questions:
                if existing.question_id == question.question_id:
                    raise ValueError("Duplicate question ID.")
            questions.append(question) # Add the TriviaQuestion object to the list
        return questions # Return the list of TriviaQuestion objects

    except FileNotFoundError:
        if save_questions([]):
            return []
        return None
    except (OSError, ValueError, KeyError, TypeError) as error:
        print(f"Error reading trivia file: {error}")
        return None # None means the file could not be loaded, not that the list is empty


def save_questions(questions):
    data = {"version": 1, "questions":[]} # Initialize a dictionary to store question data

    for question in questions: # Iterate over each TriviaQuestion object in the list
        data["questions"].append({
            "id": question.question_id, # Add the question ID to the dictionary
            "prompt": question.prompt, # Add the question prompt to the dictionary
            "choices": question.choices, # Add the question choices to the dictionary
            "correct_index": question.correct_answer, # Add the question correct answer index to the dictionary
            "category": question.category, # Add the question category to the dictionary
            "difficulty": question.difficulty, # Add the question difficulty to the dictionary
            "explanation": question.explanation, # Add the question explanation to the dictionary
            "active": question.active # Add the question active status to the dictionary
        })
    try:
        with open(DATA_FILE, "w", encoding="utf-8") as file:
            json.dump(data, file, indent=4)
        return True
    except (OSError, TypeError) as error:
        print(f"\nError saving trivia data: {error}")
        return False


# endregion

# region PLAYER STORAGE

def load_players():
    try:
        with open(PLAYER_FILE, "r", encoding="utf-8") as file: # Open the JSON file in read mode
            data = json.load(file) # Load the JSON data from the file
            players = [] # Initialize an empty list to store Player objects

        for item in data["players"]: # Iterate over each item in the loaded JSON data
            player = Player(
                item["id"], # Set the player ID
                item["name"], # Set the player name
                item.get("high_score", 0) # Set the player high score, defaulting to 0 if not present
            )
            players.append(player) # Add the Player object to the list
        return players # Return the list of Player objects

    except FileNotFoundError:
        if save_players([]):
            return []
        return None
    except (OSError, ValueError, KeyError, TypeError) as error:
        print(f"Error reading players file: {error}")
        return None # None means the file could not be loaded, not that the list is empty


def save_players(players):
    data = {"players": []} # Initialize a dictionary to store player data

    for player in players: # Iterate over each Player object in the list
        data["players"].append({
            "id": player.player_id, # Add the player ID to the dictionary
            "name": player.name, # Add the player name to the dictionary
            "high_score": player.high_score # Add the player high score to the dictionary
        })
    try:
        with open(PLAYER_FILE, "w", encoding="utf-8") as file:
            json.dump(data, file, indent=4)
        return True
    except (OSError, TypeError) as error:
        print(f"\nError saving player data: {error}")
        return False


def reset_high_scores(players):
    for player in players: # Iterate over each Player object in the list
        player.reset_high_score() # Reset the player's high score to 0
    if save_players(players):
        return True # Return True to indicate that resetting high scores was successful
    else:
        return False # Return False to indicate that resetting high scores failed
    

# endregion

# region QUIZ HISTORY

def load_quiz_history():
    try:
        with open(HISTORY_FILE, "r", encoding="utf-8") as file: # Open the JSON file in read mode
            data = json.load(file) # Load the JSON data from the file
            history = data.get("history", [])
            if not isinstance(history, list):
                raise ValueError("Quiz history must be a list.")
            return history
    except FileNotFoundError: # Catch FileNotFoundError to handle the case where the file does not exist
        return [] # Return an empty list if the file is not found
    except (OSError, ValueError, AttributeError) as error: # Catch errors when reading or loading the history file
        print(f"\nError reading quiz history file: {error}")
        return None # Return None if there is an error reading the file

def save_quiz_history(player, score, category, difficulty, question_count=0, category_results=None):
    history = load_quiz_history() # Load the existing quiz history from storage

    if history is None: # Check if the loaded history is None, indicating an error occurred and stop trying to save.
        print("\nError: Quiz history is None.")
        return

    next_id = len(history) + 1 # Generate a new quiz ID based on the number of existing history entries
    quiz_id = f"Q{next_id:03d}" # Generate a new quiz ID in the format "Q###"


    history_entry = {
        "Quiz ID": quiz_id, # Store the Quiz ID
        "player_id": player.player_id, # Store the player ID
        "score": score, # Store the quiz score
        "category": category, # Store the quiz category
        "difficulty": difficulty, # Store the quiz difficulty
        "question_count": question_count,
        "category_results": category_results or {}
    }

    history.append(history_entry) # Add the new history entry to the list

    try:
        with open(HISTORY_FILE, "w", encoding="utf-8") as file:
            json.dump({"history": history}, file, indent=4)
        return True
    except (OSError, TypeError) as error:
        print(f"\nError saving quiz history: {error}")
        return False

# endregion
