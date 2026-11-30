import unittest

import steampi
from steampi.tests.fake_data import FAKE_STEAMSPY_DATABASE


class TestTextDistancesMethods(unittest.TestCase):
    def test_compute_all_game_name_distances(self) -> None:
        input_text = 'Crash Bandicoot'
        text_distances = steampi.compute_all_game_name_distances(
            input_text,
            steamspy_database=FAKE_STEAMSPY_DATABASE,
        )

        assert len(text_distances) > 0

    def test_find_most_similar_game_names_with_levenshtein(self) -> None:
        input_text = 'Crash Bandicoot'
        sorted_app_ids, text_distances = steampi.find_most_similar_game_names(
            input_text,
            FAKE_STEAMSPY_DATABASE,
            use_levenshtein_distance=True,
        )

        assert len(sorted_app_ids) > 0
        assert sorted_app_ids[0] == '999'
        assert text_distances['999'] == 0

    def test_find_most_similar_game_names_with_diff_lib(self) -> None:
        num_games_to_print = 10

        input_text = 'Crash Bandicoot'
        cutoff = 0.5
        sorted_app_ids, _ = steampi.find_most_similar_game_names(
            input_text,
            FAKE_STEAMSPY_DATABASE,
            use_levenshtein_distance=False,
            n=num_games_to_print,
            cutoff=cutoff,
            verbose=True,
        )

        assert len(sorted_app_ids) > 0
        assert sorted_app_ids[0] == '999'


if __name__ == '__main__':
    unittest.main()
