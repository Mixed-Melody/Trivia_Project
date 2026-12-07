from storage import load_players, load_quiz_history, reset_high_scores
import global_functions as gf
from models import TriviaQuestion
from storage import load_questions, save_questions, save_players

# region QUIZ HISTORY 

def display_quiz_history():
    gf.typewriter_print("=== Quiz History ===")
    history = load_quiz_history() # Load the quiz history from storage
    if history: # Check if the history is not empty
        for entry in history: # Iterate through each entry in the quiz history
            print(f"Quiz ID: {entry['Quiz ID']:<10} | Player ID: {entry['player_id']:<10} | Score: {entry['score']:<5} | Category: {entry['category']:<15} | Difficulty: {entry['difficulty']:<10}") # Display the quiz history entry in a formatted manner
    else:
        print("No quiz history available yet.")
    input("\nPress Enter to return to the main menu...") # Prompt the user to press Enter to return to the main menu
    return  # Return to the main menu

# endregion

# region HIGH SCORES 

def get_high_score(player):
    return player.high_score


def display_high_scores():
    gf.typewriter_print("=== High Scores ===")
    players = load_players() # Load the list of players from storage
    if not players: # Check if the list of players is empty
        print("No players found. Please add players to view high scores.")
        return
    else:
        for player in sorted(players, key=get_high_score, reverse=True): # Sort players by high score before displaying them
            print(f"{player.name:<20} ({player.player_id:<10}) - High Score: {player.high_score:<10}") # Display each player's name, ID, and high score
            
    print("""
    1. Return to Main Menu
    2. Reset High Scores
    """)

    choice = gf.get_valid_int("Enter your choice: ", 1, 2)# Prompt the user for their choice to return to the main menu or reset high scores
    if choice == 1:
        return  # Return to the main menu
    elif choice == 2:
        print() # Space for better readability
        reset_choice = gf.get_valid_int("Are you sure you want to reset all high scores? (1. Yes, 2. No): ".strip(), 1, 2
        ) # Prompt the user for confirmation to reset high scores
        if reset_choice == 1:
            if reset_high_scores(players): # Call the function to reset high scores and check if it was successful
                print("\nFile Saved: All high scores have been reset.")
        elif reset_choice == 2:
            print("\nHigh scores were not reset.")
        return  # Return to the main menu
    
# endregion
    
# region MANAGE QUESTIONS

# region Helper Functions for Questions

def show_questions(questions): # Print the question objects using their __str__ method
    if not questions:
        print("No matching questions found.")
    for question in questions:
        print(question)
        print(f"Correct choice: {question.choices[question.correct_answer]}\n")


def choose_question(questions):
    show_questions(questions)
    if not questions:
        return None
    # Use the ID so questions with the same prompt can still be selected
    question_id = gf.get_valid_str("Enter question ID (or q to cancel): ").lower()
    if question_id == "q":
        return None
    for question in questions:
        if question.question_id.lower() == question_id:
            return question
    print("Question ID not found.")
    return None


def enter_question(question_id, active=True):
    # Collect the question information before changing the saved list
    prompt = gf.get_valid_str("Enter question prompt: ")
    choices = []
    for i in range(4): # Collect four different answer choices
        while True:
            choice = gf.get_valid_str(f"Enter choice {i + 1}: ")
            duplicate = False
            for answer in choices:
                if choice.lower() == answer.lower():
                    duplicate = True
                    break

            if not duplicate:
                choices.append(choice)
                break
            print("Answer choices must be unique.")
    correct_answer = gf.get_valid_int("Enter correct choice (1-4): ", 1, 4) - 1
    category = gf.get_valid_str("Enter category: ")
    if category.lower() == "all":
        print("All is reserved for filtering.")
        return None
    difficulties = ["Easy", "Medium", "Hard"]
    print("1. Easy\n2. Medium\n3. Hard")
    difficulty = difficulties[gf.get_valid_int("Choose difficulty: ", 1, 3) - 1]
    explanation = input("Enter explanation (optional): ").strip()
    question = TriviaQuestion(question_id, prompt, choices, correct_answer, category, difficulty, explanation, active)
    valid, message = question.is_valid()
    if not valid:
        print(message)
        return None
    return question


def add_question(questions):
    next_id = 1 # Keep checking IDs until we find one that is not in use
    while True:
        duplicate = False
        for question in questions:
            if question.question_id == f"Q{next_id:03d}":
                duplicate = True
                break
        if not duplicate:
            break
        next_id += 1
    question = enter_question(f"Q{next_id:03d}")
    if question is not None:
        questions.append(question)
        if save_questions(questions):
            print("Question saved.")


def edit_question(questions):
    question = choose_question(questions)
    if question is None:
        return
    # Keep the ID and active status when editing a question
    print("Enter the updated question details.")
    updated_question = enter_question(question.question_id, question.active)
    if updated_question is not None:
        questions[questions.index(question)] = updated_question
        if save_questions(questions):
            print("Question updated.")


def change_question_status(questions):
    question = choose_question(questions)
    if question is not None:
        question.set_active(not question.active) # change the active status without deleting the question
        if save_questions(questions):
            print("Question status updated.")


def delete_question(questions):
    question = choose_question(questions)
    if question is not None:
        choice = gf.get_valid_int("Permanently delete this question? (1. Yes, 2. No): ", 1, 2)
        if choice == 1: # Only remove the question if the user confirms
            questions.remove(question)
            if save_questions(questions):
                print("Question deleted.")


def search_questions(questions):
    search = gf.get_valid_str("Search prompt or ID (enter all for all): ").lower()
    category = gf.get_valid_str("Category (enter all for all): ").lower()
    difficulty = gf.get_valid_str("Difficulty (enter all for all): ").lower()
    filtered_questions = [] # Entering all will match any value
    for question in questions:
        matches_search = search == "all" or search in question.prompt.lower() or search in question.question_id.lower()
        matches_category = category == "all" or category == question.category.lower()
        matches_difficulty = difficulty == "all" or difficulty == question.difficulty.lower()
        if matches_search and matches_category and matches_difficulty:
            filtered_questions.append(question)
    show_questions(filtered_questions)
  # endregion

    # Questions Menu
def display_manage_questions():
    while True:
        gf.typewriter_print("=== Manage Questions ===")
        print("""
        1. View Questions
        2. Add Question
        3. Edit Question
        4. Archive or Reactivate Question
        5. Delete Question
        6. Search and Filter Questions
        7. Return to Main Menu
        """)
        choice = gf.get_valid_int("Enter your choice: ", 1, 7)
        if choice == 7:
            return
        questions = load_questions() # Reload the list it shows the latest saved changes
        if questions is None:
            print("Question data could not be loaded. Please fix the data file first.")
            return
        if choice == 1:
            show_questions(questions)
        elif choice == 2:
            add_question(questions)
        elif choice == 3:
            edit_question(questions)
        elif choice == 4:
            change_question_status(questions)
        elif choice == 5:
            delete_question(questions)
        elif choice == 6:
            search_questions(questions)
        input("\nPress Enter to continue...")

# endregion

# region MANAGE PLAYERS

def display_manage_players():
    players = load_players()
    if players is None:
        return
    print("1. Add Player\n2. Rename Player\n3. View Category Performance\n4. Return")
    choice = gf.get_valid_int("Enter choice: ", 1, 4)
    if choice == 1:
        from game_logic import create_new_player
        create_new_player()
    elif choice == 2:
        for player in players:
            print(player)
        player_id = gf.get_valid_str("Enter player ID (or q to cancel): ").upper()
        if player_id == "Q":
            return
        for player in players:
            if player.player_id == player_id:
                player.change_name(gf.get_valid_str("Enter new name: "))
                if save_players(players):
                    print("Player updated.")
                return
        print("Player ID not found.")
    elif choice == 3:
        player_id = gf.get_valid_str("Enter player ID (or q to cancel): ").upper()
        if player_id == "Q":
            return
        player_found = False
        for player in players:
            if player.player_id == player_id:
                player_found = True
                break
        if not player_found:
            print("Player ID not found.")
            return
        history = load_quiz_history()
        results = {} # Store the total and correct answers for each category
        for entry in history or []:
            if entry["player_id"] == player_id:
                for category, counts in entry.get("category_results", {}).items():
                    if category not in results:
                        results[category] = {"correct": 0, "total": 0}
                    # Add the results from each saved round to the category totals
                    results[category]["correct"] += counts["correct"]
                    results[category]["total"] += counts["total"]
        for category, counts in results.items():
            if counts["total"]:
                print(f"{category}: {counts['correct']}/{counts['total']} ({counts['correct']/counts['total']*100:.2f}%)")
        if not results:
            print("No category results available yet.")
        input("Press Enter to continue...")

# endregion

# region DISPLAY SETTINGS 

def display_settings():
    gf.typewriter_print("=== Settings ===")
    print("""
    1. Set Typewriter Speed. (0.01 to 0.5, lower is faster)
    2. Set Typewriter Wait Time. (0.0 to 2.0 seconds).
    3. Set Typewriter on/off.
    4. Return to Main Menu.
    """)

    choice = gf.get_valid_int("Enter your choice: ".strip(), 1, 4) # Prompt the user for their choice in settings
    if choice == 1:
        new_speed = gf.get_valid_float("Enter new typewriter speed (seconds per character): ".strip(), 0.01, 0.5) # Prompt the user for a new typewriter speed
        gf.set_typewriter_delay(new_speed) # Set the new typewriter speed
        print(f"Typewriter speed set to {new_speed} seconds per character.")
    elif choice == 2:
        new_wait_time = gf.get_valid_float("Enter new typewriter wait time (seconds after printing): ".strip(), 0.0, 2.0) # Prompt the user for a new typewriter wait time
        gf.set_typewriter_wait(new_wait_time) # Set the new typewriter wait time
        print(f"Typewriter wait time set to {new_wait_time} seconds after printing.")
    elif choice == 3:
        new_state = gf.get_valid_int("Enter 1 to turn typewriter ON or 2 to turn it OFF: ".strip(), 1, 2) # Prompt the user to turn the typewriter effect on or off
        if new_state == 1:
            gf.set_typewriter_effect(True) # Turn the typewriter effect on
            print("Typewriter effect is now ON.")
        else:
            gf.set_typewriter_effect(False) # Turn the typewriter effect off
            print("Typewriter effect is now OFF.")
    elif choice == 4:
        return  # Return to the main menu
    
# endregion

# region DISPLAY ABOUT ###

def display_about():
    gf.typewriter_print("=== About ===")
    print("""
    Version 1.0
    Developed by Daniel Hacker
    This is a fun trivia game where you can test your knowledge across various categories and difficulties.
    """)
    input("Press Enter to return to the main menu...")
    return  # Return to the main menu

# endregion
