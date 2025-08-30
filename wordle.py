from enum import Enum
from typing import List, Dict
import random

# ********************
# Instructions:
# ********************
# Implement the class headers, constructors, and methods in the placeholder 
# spots (indicated with the word TODO).  All variables and methods must use type hints.
# Use the APIs to determine how they should operate.  wordle_runner.py will
# handle running the game so that you can test out your functionality.
# ********************


# class WordList
# ******************
# A "dictionary" of words that you can use for the game; selects
# and verifies whether words are words of the length being tracked
class WordList:

    # Constructor
    # ******************
    # Initialize the following attributes (make sure you include the beginning "_"; names must be exact for tests to pass):
    # - _word_length: int: the length of the words we want to track
    # - _active_words: List[str]: a list of words that are of the correct length

    def __init__(self) -> None:
        # load words from file; DO NOT MODIFY UNLESS YOU WANT TO DO YOUR OWN FILE I/O;)
        with open("words.txt", "r", encoding="utf-8") as file:
            self._words = [line.rstrip() for line in file]
        # TODO: init any other attributes you need here
        self._word_length:int = 0
        self._active_words:List[str] = []
 

    # set_active_word_length
    # ************************
    # Sets the length of the words that we are looking for and adds all words 
    # of that length to _active_words
    # ************************
    # Parameters:
    #   length: int: the length of the words to track 
    # Return: None
    def set_active_word_length(self, length:int) -> None:
        # TODO: Implement set_active_word_length logic to update the _word_length and _active_words attributes
        self._active_words.clear()
        self._word_length = length
        for word in self._words:
            if (len(word) == self._word_length):
                self._active_words.append(word)


    # is_valid_word
    # ***************
    # Checks to see if word is a valid word of the length we are looking for.
    # ***************
    # Parameters:
    #   word: str: the word that we want to check is valid
    # Return: bool: true if the word is found, and false otherwise
    def is_valid_word(self, word:str) -> bool:
        #### TODO: write method for is_valid_word
        if word in self._active_words:
            return True
        else:
            return False

    # pick_random_word
    # ******************
    # Picks a random word of the current active word length
    # ******************
    # Parameters: None
    # Return: str: a random word of the current active length 
    def pick_random_word(self) -> str:
        #### TODO: write method for pick_random_word
        rand_index:int = random.randint(0, len(self._active_words)-1)
        return self._active_words[rand_index]



###################################### 
######## CONSTANTS AND ENUMS #########
######################################
# DO NOT MODIFY THESE ENUMS/CONSTANTS; use them as is in your code
class GuessState(Enum):
    UNKNOWN = 0
    INVALID_WORD = 1
    GUESS_AGAIN = 2
    YOU_LOST = 3
    YOU_WON = 4

class LetterState(Enum):
    MATCH_LETTER = 0 # letter in the word, but not in the right place
    MATCH_PLACE = 1 # letter in the word at the exact location
    NOT_FOUND = 2 # letter is not in the word at all

class TextColor:
    GREEN =  '\033[32m'
    YELLOW =  '\033[33m'
    RESET =  '\033[m'
# END CONSTANTS


# Class: GuessResult
# *************************
# An information object used by the WordleGame class to pass information about the result of a user's
# guess back to the UI (e.g. wordle_runner). Attributes are public and should be set directly from the 
# "submit_guess_and_get_result" method in the WordleGame class (no getters/setters needed).
#
# This object does not perform any logic or calculations to determine if a guess is correct; it just uses
# information put into its attributes to return a colored string to display. 
#
#### TODO: Declare class header for GuessResult

    # Constructor: 
    # ************************
    # Parameters: 
    #   guess: str: the guess string
    #   turns_remaining: int: the number of turns remaining after this guess
    # Return: None
    # ************************
    # Initialize the following attributes (names must be exact for tests to pass):
    #   user_guess: str: the guess that this object is storing state for (default: parameter value)  
    #   turns_remaining: int: the number of turns remaining after this one (default: parameter value)
    #   state: GuessState: the game result of this guess, e.g. if you won (default to GuessState.UNKNOWN)
    #   letter_state: List[LetterState]: LetterState of each letter in the current guess (default: empty list)
    #   current_word: str: set this to None until the user has lost the game to not give it away

class GuessResult:

    def __init__(self, guess:str, turns_remaining:int) -> None:
        self.user_guess:str = guess
        self.turns_remaining:int = turns_remaining
        self.state:GuessState = GuessState.UNKNOWN
        self.letter_state: List[LetterState] = []
        self.current_word: str = None

#### TODO: write constructor for GuessResult

    # get_state_string
    # ******************
    # Gets a string explaining the game state after the current guess
    # ****************** 
    # Parameters: None
    # Returns the following strings depending on the value of the state attribute:
    #   GUESS_AGAIN: "<NUMBER OF TURNS LEFT> turns left"
    #   YOU_WON: "You Won!!"
    #   YOU_LOST: "You lost.  Word was <THE WORD>"
    #   INVALID or UNKNOWN: "Not a word, try again."
    #
    # IMPORTANT: USE THE ENUMS ABOVE TO GENERATE THE RETURN STRINGS. e.g. you can check if
    # the attribute "state" is equal to the win state by using the statement 
    # "self.state == GuessResult.YOU_WON" 

    def get_state_string(self)->str:
        if self.state == GuessState.GUESS_AGAIN:
            return f"{self.turns_remaining} turns left"
        elif self.state == GuessState.YOU_WON:
            return "You Won!!"
        elif self.state == GuessState.YOU_LOST:
            return f"You lost.  Word was {self.current_word}"
        else:
            return "Not a word, try again."

#### TODO: write method for get_state_string
   
    # get_guess_string
    # *******************
    # Returns a string that has each letter of the guess color coded. 
    #
    # *******************
    # Parameters: None
    # Return: a color coded string of letter for the user's guess. The string must end in TextColor.RESET
    # in order to pass the test and prevent future UI text from remaining the color of the last letter.
    # 
    # Use the contents of the letter_state attribute to determine which colors to use for the string.
    # Concatenate the TextColor constants in front of each letter in the string to
    # make it a specific color:
    # GREEN: Letter is in the word at the correct position
    # YELLOW: Letter is in the word but at an incorrect position
    # RESET: Letter is not in the word
    #
    # For example: You can generate a yellow letter "k" by concatenating TextColor.YELLOW and "k"
    
#### TODO: write method for get_guess_string

    def get_guess_string(self)->str:
        to_return:str = ""
        for letter in range(len(self.letter_state)):
            if self.letter_state[letter] == LetterState.MATCH_PLACE:
                to_return += TextColor.GREEN + self.user_guess[letter]
            elif self.letter_state[letter] == LetterState.MATCH_LETTER:
                to_return += TextColor.YELLOW + self.user_guess[letter]
            else:
                to_return += TextColor.RESET + self.user_guess[letter]
        to_return += TextColor.RESET
        return to_return


MAX_GUESSES = 5

# class WordleGame
# ******************
# Manages the gameplay logic for Wordle.

#### TODO: Write class header for WordleGame 
class WordleGame():
    
    # Constructor:
    # Initialize your choice of attributes needed for your logic
#### TODO: Write Constructor for WordleGame 
    def __init__(self)->None:
        self.word_list:WordList = WordList()
        self.active_word:str = ""
        self.total_guesses:int = 0

    # has_more_guesses
    # *****************
    # Checks to see if you can continue to guess words
    # *****************
    # Parameters: None
    # Return: bool: true if you have not reached MAX_GUESSES, and false 
    # if no guesses remain.
#### TODO: write method for has_more_guesses
    def has_more_guesses(self)->bool:
        if self.total_guesses < MAX_GUESSES:
            return True
        else:
            return False

    # start_new_game
    # *****************
    # Starts a new game of Wordle using words of the given length
    # *****************
    # Parameters:
    #   length: int: the length of the words you want to use for this game
    #   test_word: str: optional: specify a word to use for this game for testing purposes.  
    # Return: None
    #
    # To make test_word optional,set it equal to a default value in the parameter, 
    # e.g. "test_word:str = None" 
#### TODO: write method for start_new_game
    def start_new_game(self, length:int, test_word:str = None)->None:
        self.word_list.set_active_word_length(length)
        if test_word is not None:
            self.active_word = test_word
        else:
            self.active_word = self.word_list.pick_random_word()

    # submit_guess_and_get_result
    # *****************
    # Creates a GuessResult object with the user's guess and assigns values to its attributes 
    # to indicate how the guess did against the target word. This method is responsible for setting the values
    # in the returned object. Remember that the current word should not be stored
    # in the object unless the user has lost the game with this guess.
    # *****************
    # Parameters:
    #   guess: str: the user's guess for the word
    # Return: GuessResult: object that contains the results of the current guess
    # 
    # If the word contains a letter that occurs more than once in the guess, only the first occurence 
    # of the letter in the guess should be recognized.
    # 
    # For example: if the word is "rains", and the guess is "array", the letter_state attribute of 
    # your GuessResult object should contain:
    # LetterState.MATCH_LETTER, LetterState.MATCH_LETTER, LetterState.NOT_FOUND, LetterState.NOT_FOUND, LetterState.NOT_FOUND
    #  
#### TODO: write method for submit_guess_and_get_result
    def submit_guess_and_get_result(self, guess:str)->GuessResult:

        #create guess result that will be returned
        to_return:GuessResult = GuessResult(guess, 4 - self.total_guesses)

        #testing if it is a valid word. if yes, then continue logic. if not, then guess state is invalid
        if self.word_list.is_valid_word(guess):
            #check if the guess is the exact same as the active word. if yes, then add letter state stuff and set guess state to YOU_WON
            if guess == self.active_word:
                to_return.state = GuessState.YOU_WON
                to_return.letter_state = self.get_the_letter_state(guess, self.active_word)
            else:
                #check if you lost and update letters accordingly
                if to_return.turns_remaining == 0:
                    to_return.state = GuessState.YOU_LOST
                    to_return.letter_state = self.get_the_letter_state(guess, self.active_word)
                #otherwise you can guess again. if you can guess again, then add one more to the total guesses
                else:
                    to_return.state = GuessState.GUESS_AGAIN
                    to_return.letter_state = self.get_the_letter_state(guess, self.active_word)
                    self.total_guesses += 1

        else:
            to_return.state = GuessState.INVALID_WORD

        
        return to_return

    def get_the_letter_state(self, guess:str, active:str)->List[LetterState]:
        guess = str(guess)
        active = str(active)
        to_return:List[LetterState] = []
        for g in range(len(guess)):
            to_add:LetterState = LetterState.NOT_FOUND
            for a in range(len(active)):
                if guess[g] == active[a]:
                    to_add = LetterState.MATCH_LETTER
            if guess[g] == active[g]:
                to_add = LetterState.MATCH_PLACE
            to_return.append(to_add)

        #create set of letters to find the unique letters in the word
        set_of_letters:set(str) = set(guess)
        for letter in set_of_letters:
            if ((guess.count(letter) > active.count(letter)) and (active.find(letter) != -1)):
                for i in range(guess.count(letter) - active.count(letter)):
                    last_index:int = guess.rfind(letter)
                    while to_return[last_index] == LetterState.MATCH_PLACE:
                        new_guess:str = guess[:last_index]
                        last_index = new_guess.rfind(letter)
                    to_return[last_index] = LetterState.NOT_FOUND

        return to_return
      


    # Hint Pseudocode if you are stuck:
    # Create a GuessResult Object
    # Update attributes of your object as you check the following:
        # State of the game (e.g. if the word is valid, the user has won, or they are out of turns)
        # State of the letters in the guess (exact match, somewhere in the word, or not found)