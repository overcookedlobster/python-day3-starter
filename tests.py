import unittest
from io import StringIO
import sys
from unittest.mock import patch

class TestDay3Subtasks(unittest.TestCase):
    
    def run_script_with_input(self, script_name, inputs, expected_substring):
        original_stdin = sys.stdin
        original_stdout = sys.stdout
        sys.stdin = StringIO('\n'.join(map(str, inputs)))
        sys.stdout = StringIO()

        try:
            with open(script_name, 'r') as f:
                exec(f.read(), {'__name__': '__main__'})
            output = sys.stdout.getvalue().strip()
            self.assertIn(expected_substring, output, f"Expected to find '{expected_substring}' in output, but got '{output}'")
        finally:
            sys.stdin = original_stdin
            sys.stdout = original_stdout

    # Sub-Task 1: Functions
    def test_functions_greet(self):
        self.run_script_with_input("subtask1_functions.py", [], "Hello, world!")

    def test_functions_greet_user(self):
        self.run_script_with_input("subtask1_functions.py", [], "Hello, Alice!") # Assuming code is edited to call greet_user("Alice")

    def test_functions_add(self):
        self.run_script_with_input("subtask1_functions.py", [], "The sum is: 12") # Assuming add(5, 7)

    def test_functions_circle_area(self):
        self.run_script_with_input("subtask1_functions.py", [], "78.539") # 3.14159 * 5^2

    # Sub-Task 2: Rock, Paper, Scissors
    @patch('random.choice', return_value='rock')
    @patch('builtins.input', return_value='paper')
    def test_rps_player_wins(self, mock_input, mock_random):
        self.run_script_with_input("subtask2_rps_game.py", [], "You win!")

    @patch('random.choice', return_value='paper')
    @patch('builtins.input', return_value='rock')
    def test_rps_computer_wins(self, mock_input, mock_random):
        self.run_script_with_input("subtask2_rps_game.py", [], "You lose!")

    @patch('random.choice', return_value='scissors')
    @patch('builtins.input', return_value='scissors')
    def test_rps_tie(self, mock_input, mock_random):
        self.run_script_with_input("subtask2_rps_game.py", [], "It's a tie!")

    # Homework: Todo List App
    def test_todo_add_and_view(self):
        inputs = ['1', 'Buy milk', '2', '4']
        self.run_script_with_input("homework_todo_list.py", inputs, "1: Buy milk")

    def test_todo_view_empty(self):
        inputs = ['2', '4']
        self.run_script_with_input("homework_todo_list.py", inputs, "Your to-do list is empty")

    def test_todo_add_and_remove(self):
        inputs = ['1', 'Task 1', '1', 'Task 2', '3', '1', '2', '4'] # Add T1, Add T2, Remove #1, View, Quit
        self.run_script_with_input("homework_todo_list.py", inputs, "1: Task 2")

    def test_todo_remove_invalid_number(self):
        inputs = ['1', 'My only task', '3', '5', '4'] # Add task, try to remove invalid #5, Quit
        self.run_script_with_input("homework_todo_list.py", inputs, "Invalid number")

if __name__ == '__main__':
    unittest.main()

