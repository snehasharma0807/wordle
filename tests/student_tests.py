import unittest
from wordle import WordList, GuessResult, GuessState, LetterState, WordleGame

"""
Instructions:
Write a test case for any function that you implemented
"""
class StudentTestCases(unittest.TestCase):
    def test_student_case(self):
        game = WordleGame()

        game.start_new_game(5, "hello")
        result = game.submit_guess_and_get_result("feels")
        self.assertEqual(result.letter_state, [LetterState.NOT_FOUND, LetterState.MATCH_PLACE, LetterState.NOT_FOUND, LetterState.MATCH_PLACE, LetterState.NOT_FOUND])
        self.assertEqual(result.state, GuessState.GUESS_AGAIN)
        self.assertEqual(result.turns_remaining, 4)

        result = game.submit_guess_and_get_result("yellow")
        self.assertEqual(result.state, GuessState.INVALID_WORD)

        result = game.submit_guess_and_get_result("helps")
        self.assertEqual(result.letter_state, [LetterState.MATCH_PLACE, LetterState.MATCH_PLACE, LetterState.MATCH_PLACE, LetterState.NOT_FOUND, LetterState.NOT_FOUND])
        self.assertEqual(result.state, GuessState.GUESS_AGAIN)
        self.assertEqual(result.turns_remaining, 3)

        result = game.submit_guess_and_get_result("hello")
        self.assertEqual(result.letter_state, [LetterState.MATCH_PLACE, LetterState.MATCH_PLACE, LetterState.MATCH_PLACE, LetterState.MATCH_PLACE, LetterState.MATCH_PLACE])
        self.assertEqual(result.state, GuessState.YOU_WON)

    def test_WordList(self):
        test1 = WordList()
        test1.set_active_word_length(5)
        x = test1.is_valid_word("frowns")
        self.assertFalse(x, "didn't pass")

