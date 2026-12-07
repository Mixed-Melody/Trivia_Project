# Trivia Question, Player and Quiz round
import global_functions as gf

# region TRIVIA QUESTION

# Trivia question class
class TriviaQuestion:
    def __init__(self, question_id, prompt, choices, correct_answer, category, difficulty, explanation, active):
        self.question_id = question_id
        self.prompt = prompt
        self.choices = choices
        self.correct_answer = correct_answer
        self.category = category
        self.difficulty = difficulty
        self.explanation = explanation
        self.active = active

    def __str__(self):
        return (
            f"Question ID: {self.question_id}\n"
            f"Prompt: {self.prompt}\n"
            f"Choices: {self.choices}\n"
            f"Correct Answer: {self.correct_answer}\n"
            f"Category: {self.category}\n"
            f"Difficulty: {self.difficulty}\n"
            f"Explanation: {self.explanation}\n"
            f"Active: {self.active}\n"
        )
    
    def check_answer(self, choice_index): # Compare the selected index to the correct answer
        return choice_index == self.correct_answer

    def set_active(self, active): # Change whether the question can appear in a quiz
        self.active = active

    def is_valid(self): 
            # Use type() to make sure the data loaded from JSON has the correct data types.
        if type(self.question_id) != str or self.question_id.strip() == "": # Check if the question ID is empty or contains only whitespace
            return False, "Question ID cannot be empty."

        if type(self.prompt) != str or self.prompt.strip() == "": # Check if the prompt is empty or contains only whitespace
            return False, "Prompt cannot be empty."

        if type(self.choices) != list or len(self.choices) < 2: # Check if the choices list is empty or has less than 2 choices
            return False, "At least two choices are required."

        for choice in self.choices:
            if type(choice) != str or choice.strip() == "":
                return False, "Answer choices cannot be blank."

        if type(self.correct_answer) != int: # Check if the answer index is an integer and not a boolean
            return False, "Correct answer cannot be None."

        if self.correct_answer < 0: # Check if the correct answer index is less than 0
            return False, "Correct answer cannot be less than 0."

        if self.correct_answer > len(self.choices) - 1: # Check if the correct answer index is greater than the number of choices
            return False, "Correct answer is more than the number of choices."

        checked_choices = [] # Check for duplicate choices after removing spaces and converting to lowercase
        for choice in self.choices:
            normalized_choice = choice.strip().lower()
            if normalized_choice in checked_choices:
                return False, "Answer choices must be unique."
            checked_choices.append(normalized_choice)

        if type(self.category) != str or self.category.strip() == "": # Check if the category is empty or contains only whitespace
            return False, "Category cannot be empty."
        
        if type(self.difficulty) != str or self.difficulty.strip() == "": # Check if the difficulty is empty or contains only whitespace
            return False, "Difficulty cannot be empty."
        
        if self.difficulty not in ["Easy", "Medium", "Hard"]: # Check if the difficulty matches one of the allowed values
            return False, "Difficulty must be 'Easy', 'Medium', or 'Hard'."

        return True, None


# endregion

# region PLAYER

# Player class
class Player:
    def __init__(self, player_id, name, high_score=0):
        self.player_id = player_id
        self.name = name
        self.high_score = high_score


    def __str__(self):
        return (
            f"Player ID: {self.player_id}\n"
            f"Name: {self.name}\n"
            f"High Score: {self.high_score}\n"
        )

    def update_high_score(self, score):
        if score > self.high_score:
            self.high_score = score
            return True  # Return True to indicate that the high score was updated
        return False  # Return False to indicate that the high score was not updated

    def change_name(self, new_name):
        self.name = new_name

    def reset_high_score(self):
        self.high_score = 0


# endregion

# region QUIZ ROUND

# Quiz round class
class QuizRound:
    def __init__(self, player, questions):
        self.player = player
        self.questions = questions
        self.current_index = 0
        self.score = 0
        self.missed_answers = {} # Store the answer index using the question ID
        self.missed_questions = []  # List to store missed questions

    def __str__(self):
        return (
            f"Player: {self.player.name}\n"
            f"Questions: {len(self.questions)}\n"
            f"Current Index: {self.current_index}\n"
            f"Score: {self.score}\n"
        )

    def get_current_question(self):
        return self.questions[self.current_index]

    def show_current_question(self):
        gf.typewriter_print(
            f"Question {self.current_index + 1}\n"
            f"{self.get_current_question().prompt}\n"
        )

    def show_choices(self):
        gf.typewriter_print(f"Choices: ")
        c = 1
        for each in self.get_current_question().choices:
            print(f"{c}. {each}")
            c += 1

    def answer_question(self, answer):
        if self.get_current_question().check_answer(answer):
            print("\nCorrect!\n")
            self.score += 1
        else:
            self.missed_questions.append(self.get_current_question())
            self.missed_answers[self.get_current_question().question_id] = answer
            print("\nIncorrect!\n")

    def show_question(self):
        self.show_current_question()
        self.show_choices()

    def percentage(self): # Calculate the percentage using the number of questions answered
        if self.current_index == 0: # Avoid dividing by zero
            return 0
        return self.score / self.current_index * 100

    def category_results(self):
        results = {} # Store the correct and total answers for each category
        for question in self.questions[:self.current_index]:
            if question.category not in results:
                results[question.category] = {"correct": 0, "total": 0}
            results[question.category]["total"] += 1
            if question not in self.missed_questions:
                results[question.category]["correct"] += 1
        return results

    def show_summary(self):
        gf.typewriter_print("=== Quiz Summary ===")
        gf.typewriter_print(f"Player: {self.player.name}")
        gf.typewriter_print(f"Score: {self.score}/{len(self.questions)}")
        gf.typewriter_print(f"Percentage: {self.percentage():.2f}%")
        print(f"Correct: {self.score} | Incorrect: {len(self.missed_questions)} | Points: {self.score}")
        # show breakdown of all missed questions with their correct answers and the player's answer
        if self.missed_questions:
            gf.typewriter_print("=== Missed Questions ===")
            for q in self.missed_questions:
                print(q.prompt)
                print(f"Your answer: {q.choices[self.missed_answers[q.question_id]]}")
                print(f"Explanation: {q.explanation}")
                gf.typewriter_print(f"Category: {q.category:<10} | Difficulty: {q.difficulty:<6} | Correct Answer: {q.choices[q.correct_answer]:<15}")
        else:
            gf.typewriter_print("No missed questions. Great job!")

        # show breakdown of score by category
        gf.typewriter_print("=== Category Breakdown ===")
        results = self.category_results()
        for category, counts in results.items():
            category_score = counts["correct"]
            category_total = counts["total"]
            gf.typewriter_print(
                f"Category: {category:<15} | "
                f"Score: {category_score}/{category_total} | "
                f"Percentage: {category_score / category_total * 100:.2f}%"
                )
        

    def next_question(self):
        if self.current_index < len(self.questions):
            self.current_index += 1
            return True
        else:
            self.show_summary()
            return False

    def is_finished(self):
        return self.current_index >= len(self.questions) # returns true if the current index is greater than or equal to the number of questions

 

# endregion
