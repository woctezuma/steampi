from typing import Any


class FakeResponse:
    def __init__(self, json_data: Any, status_code: int = 200):
        self._json_data = json_data
        self.status_code = status_code

    def json(self) -> Any:
        return self._json_data


FAKE_APPDETAILS = {
    '440': {
        'success': True,
        'data': {
            'name': 'Team Fortress 2',
            'release_date': {'date': '10 Oct, 2007'},
        },
    },
}

FAKE_STEAMSPY_DATABASE = {
    '440': {'name': 'Team Fortress 2'},
    '570': {'name': 'Dota 2'},
    '620': {'name': 'Portal 2'},
    '4000': {'name': "Garry's Mod"},
    '999': {'name': 'Crash Bandicoot'},
    '1234': {'name': 'Crash Bandicoot N. Sane Trilogy'},
}
