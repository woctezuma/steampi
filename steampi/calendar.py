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

    if release_date_as_str:
        for date_format in ('%d %b, %Y', '%b %d, %Y'):
            try:
                return datetime.datetime.strptime(release_date_as_str, date_format)
            except ValueError:
                pass

    return None


def get_release_year(app_id: str) -> int:
    release_date = get_release_date_as_datetime(app_id)

    release_year = release_date.year if release_date is not None else -1

    return release_year
