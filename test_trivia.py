from models import TriviaQuestion, Player, QuizRound
from quiz import filter_questions, select_random_questions


# region TEST HELPER

def create_question(): # Create a fresh question so the tests do not affect each other
    return TriviaQuestion("Q001", "Largest planet?", ["Earth", "Mars", "Jupiter", "Venus", "Saturn"], 2, "Science", "Easy", "", True)

# endregion

# region QUESTION TESTS

def test_question_validation():
    question = create_question()
    if question.is_valid()[0] != True:
        print("FAIL: Valid question rejected")
        return False

    question.prompt = "" # An empty prompt should fail validation
    if question.is_valid()[0] != False:
        print("FAIL: Blank prompt accepted")
        return False

    question = create_question()
    question.choices[1] = "Earth" # Change a choice to a duplicate
    if question.is_valid()[0] != False:
        print("FAIL: Duplicate choices accepted")
        return False

    question = create_question()
    question.correct_answer = 4 # Index 4 is outside the list of four choices
    if question.is_valid()[0] != False:
        print("FAIL: Invalid answer index accepted")
        return False

    return True

def test_check_answer():
    question = create_question()
    if question.check_answer(2) != True:
        print("FAIL: Correct answer rejected")
        return False
    if question.check_answer(0) != False:
        print("FAIL: Incorrect answer accepted")
        return False

    return True

def test_filter_questions():
    question = create_question()
    if filter_questions([question], "Science", "Easy") != [question]:
        print("FAIL: Matching question not returned")
        return False
    if filter_questions([question], "Science", "Hard") != []:
        print("FAIL: Wrong difficulty returned")
        return False

    question.set_active(False) # Archived questions should not be selected
    if filter_questions([question], "All", "All") != []:
        print("FAIL: Archived question returned")
        return False

    return True

def test_random_selection():
    question = create_question()
    if select_random_questions([question], 1) != [question]:
        print("FAIL: Random selection returned wrong question")
        return False

    # Check that asking for more questions than we have raises an error
    try:
        select_random_questions([question], 2)
    except ValueError:
        return True
    print("FAIL: Invalid question count should be rejected")
    return False

# endregion

# region ROUND TESTS

def test_round_score():
    question = create_question()
    player = Player("P001", "Test Player")
    quiz_round = QuizRound(player, [question])
    quiz_round.answer_question(2)
    quiz_round.next_question()
    if quiz_round.score != 1:
        print("FAIL: Correct answer score should be 1")
        return False
    if quiz_round.percentage() != 100:
        print("FAIL: Correct answer percentage should be 100")
        return False

    quiz_round = QuizRound(player, [question])
    quiz_round.answer_question(0)
    quiz_round.next_question()
    if quiz_round.score != 0:
        print("FAIL: Incorrect answer score should be 0")
        return False
    if quiz_round.percentage() != 0:
        print("FAIL: Incorrect answer percentage should be 0")
        return False

    return True

def test_empty_round():
    player = Player("P001", "Test Player")
    quiz_round = QuizRound(player, [])
    if quiz_round.percentage() != 0:
        print("FAIL: Empty round percentage should be 0")
        return False
    return True

# endregion

# region RUN TESTS
print("Running automated tests...")
passed = 0

if test_question_validation():
    passed += 1

if test_check_answer():
    passed += 1

if test_filter_questions():
    passed += 1

if test_random_selection():
    passed += 1

if test_round_score():
    passed += 1

if test_empty_round():
    passed += 1

if passed == 6:
    print("All six automated tests passed!")
else:
    print(f"{passed} out of 6 automated tests passed.")

# endregion
