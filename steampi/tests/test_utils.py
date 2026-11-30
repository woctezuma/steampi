import string
import unittest

import steampi
from steampi.tests.fake_data import FAKE_STEAMSPY_DATABASE


class TestUtilsMethods(unittest.TestCase):
    def test_build_lower_case_game_name_dictionary(self) -> None:
        lower_case_game_name_dictionary = (
            steampi.build_lower_case_game_name_dictionary(FAKE_STEAMSPY_DATABASE)
        )

        assert len(lower_case_game_name_dictionary) == len(FAKE_STEAMSPY_DATABASE)
        assert lower_case_game_name_dictionary['team fortress 2'] == '440'

    def test_remove_characters_from_str(self) -> None:
        input_str = 'Hello, World!'
        characters_to_remove = string.punctuation

        edited_str = steampi.remove_characters_from_str(
            input_str=input_str,
            characters_to_remove=characters_to_remove,
        )

        assert edited_str == 'Hello World'


if __name__ == '__main__':
    unittest.main()
