import unittest

import steampi
from steampi.tests.fake_data import FAKE_STEAMSPY_DATABASE


class TestLevenshteinUtilsMethods(unittest.TestCase):
    def test_compute_all_game_name_distances_with_levenshtein(self) -> None:
        input_text = 'Crash Bandicoot'
        text_distances = steampi.compute_all_game_name_distances_with_levenshtein(
            input_text,
            steamspy_database=FAKE_STEAMSPY_DATABASE,
        )

        assert len(text_distances) == len(FAKE_STEAMSPY_DATABASE)
        assert text_distances['999'] == 0


if __name__ == '__main__':
    unittest.main()
