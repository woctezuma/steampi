from __future__ import annotations

import datetime

import steampi.api


def get_release_date_as_str(app_id: str) -> str | None:
    app_details, _, _ = steampi.api.load_app_details(app_id)

    try:
        release_date = app_details[app_id]['data']['release_date']['date']
    except KeyError:
        try:
            release_date = app_details['release_date']['date']
        except KeyError:
            release_date = None

    return release_date


def get_release_date_as_datetime(app_id: str) -> datetime.datetime | None:
    release_date_as_str = get_release_date_as_str(app_id)

    release_date: datetime.datetime | None = None
    if release_date_as_str:
        try:
            # Reference: https://stackoverflow.com/a/6557568/
            release_date = datetime.datetime.strptime(release_date_as_str, '%d %b, %Y')
        except ValueError:
            release_date = datetime.datetime.strptime(release_date_as_str, '%b %d, %Y')

    return release_date


def get_release_year(app_id: str) -> int:
    release_date = get_release_date_as_datetime(app_id)

    release_year = release_date.year if release_date is not None else -1

    return release_year
