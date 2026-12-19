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

        assert len(text_distances) == 3

    def test_find_most_similar_game_names_with_levenshtein(self) -> None:
        input_text = 'Crash Bandicoot'
        sorted_app_ids, text_distances = steampi.find_most_similar_game_names(
            input_text,
            FAKE_STEAMSPY_DATABASE,
            use_levenshtein_distance=True,
        )

        assert len(sorted_app_ids) == 3
        assert len(text_distances) == 3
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

    def test_find_most_similar_game_names_limits_results(self) -> None:
        for use_levenshtein_distance in (True, False):
            with self.subTest(use_levenshtein_distance=use_levenshtein_distance):
                sorted_app_ids, text_distances = steampi.find_most_similar_game_names(
                    'Crash Bandicoot',
                    FAKE_STEAMSPY_DATABASE,
                    use_levenshtein_distance=use_levenshtein_distance,
                    n=2,
                    cutoff=0.0,
                )

                assert len(sorted_app_ids) == 2
                assert len(text_distances) == 2
                assert set(sorted_app_ids) == set(text_distances)

    def test_find_most_similar_game_names_rejects_invalid_n(self) -> None:
        for use_levenshtein_distance in (True, False):
            with self.subTest(use_levenshtein_distance=use_levenshtein_distance):
                with self.assertRaises(ValueError):
                    steampi.find_most_similar_game_names(
                        'Crash Bandicoot',
                        FAKE_STEAMSPY_DATABASE,
                        use_levenshtein_distance=use_levenshtein_distance,
                        n=0,
                    )


if __name__ == '__main__':
    unittest.main()
