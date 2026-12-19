from __future__ import annotations

from typing import Any

from steampi.difflib_utils import compute_all_game_name_distances_with_diff_lib
from steampi.levenshtein_utils import compute_all_game_name_distances_with_levenshtein


def compute_all_game_name_distances(
    input_game_name: str,
    steamspy_database: dict | None = None,
    use_levenshtein_distance: bool = True,
    n: int = 3,
    junk_str: str = '',
    cutoff: float = 0.6,
    verbose: bool = False,
) -> dict[Any, float]:
    if n <= 0:
        raise ValueError(f'n must be > 0: {n!r}')

    if use_levenshtein_distance:
        # Levenshtein distance
        text_distances = compute_all_game_name_distances_with_levenshtein(
            input_game_name,
            steamspy_database,
        )
    else:
        # The longest contiguous matching subsequence
        # Reference: https://docs.python.org/3/library/difflib.html
        text_distances = compute_all_game_name_distances_with_diff_lib(
            input_game_name,
            steamspy_database,
            n=n,
            junk_str=junk_str,
            cutoff=cutoff,
            verbose=verbose,
        )

    sorted_app_ids = sorted(
        text_distances.keys(),
        key=lambda app_id: text_distances[app_id],
    )[:n]

    return {app_id: text_distances[app_id] for app_id in sorted_app_ids}


def find_most_similar_game_names(
    input_game_name: str,
    steamspy_database: dict | None = None,
    use_levenshtein_distance: bool = True,
    n: int = 3,
    junk_str: str = '',
    cutoff: float = 0.6,
    verbose: bool = False,
) -> tuple[list[Any], dict[Any, float]]:
    text_distances = compute_all_game_name_distances(
        input_game_name,
        steamspy_database=steamspy_database,
        use_levenshtein_distance=use_levenshtein_distance,
        n=n,
        junk_str=junk_str,
        cutoff=cutoff,
        verbose=verbose,
    )

    sorted_app_ids = sorted(
        text_distances.keys(),
        key=lambda app_id: text_distances[app_id],
    )

    return sorted_app_ids, text_distances
