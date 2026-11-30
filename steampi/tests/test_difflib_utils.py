import unittest

import steampi
from steampi.tests.fake_data import FAKE_STEAMSPY_DATABASE


class TestDifflibUtilsMethods(unittest.TestCase):
    def test_build_lower_case_game_name_dictionary(self) -> None:
        lower_case_game_name_dictionary = (
            steampi.build_lower_case_game_name_dictionary(FAKE_STEAMSPY_DATABASE)
        )

        assert len(lower_case_game_name_dictionary) > 0

    def test_compute_all_game_name_distances_with_diff_lib(self) -> None:
        input_text = 'Crash Bandicoot'
        cutoff = 0.5
        text_distances = steampi.compute_all_game_name_distances_with_diff_lib(
            input_text,
            steamspy_database=FAKE_STEAMSPY_DATABASE,
            cutoff=cutoff,
            verbose=True,
        )

        assert len(text_distances) > 0
        assert text_distances['999'] == 0.0


if __name__ == '__main__':
    unittest.main()
