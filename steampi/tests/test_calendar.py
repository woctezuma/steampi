import unittest
from unittest import mock

import steampi
from steampi.tests.fake_data import FAKE_APPDETAILS

FAKE_LOADED_APP_DETAILS = FAKE_APPDETAILS['440']['data']


class TestCalendarMethods(unittest.TestCase):
    def test_get_release_date_as_str(self) -> None:
        app_id = '440'
        with mock.patch(
            'steampi.api.load_app_details',
            return_value=(FAKE_LOADED_APP_DETAILS, True, 200),
        ):
            release_date = steampi.get_release_date_as_str(app_id)
        assert release_date == '10 Oct, 2007'

    def test_get_release_date_as_datetime(self) -> None:
        app_id = '440'
        with mock.patch(
            'steampi.api.load_app_details',
            return_value=(FAKE_LOADED_APP_DETAILS, True, 200),
        ):
            release_date = steampi.get_release_date_as_datetime(app_id)
        assert release_date is not None
        assert release_date.year == 2007
        assert release_date.month == 10
        assert release_date.day == 10

    def test_get_release_date_as_datetime_with_alternative_format(self) -> None:
        app_details = {'release_date': {'date': 'Oct 10, 2007'}}
        with mock.patch(
            'steampi.api.load_app_details',
            return_value=(app_details, True, 200),
        ):
            release_date = steampi.get_release_date_as_datetime('440')
        assert release_date is not None
        assert release_date.year == 2007
        assert release_date.month == 10
        assert release_date.day == 10

    def test_unsupported_release_date(self) -> None:
        app_details = {'release_date': {'date': 'Coming soon'}}
        with mock.patch(
            'steampi.api.load_app_details',
            return_value=(app_details, True, 200),
        ):
            assert steampi.get_release_date_as_datetime('440') is None
            assert steampi.get_release_year('440') == -1

    def test_get_release_year(self) -> None:
        app_id = '440'
        with mock.patch(
            'steampi.api.load_app_details',
            return_value=(FAKE_LOADED_APP_DETAILS, True, 200),
        ):
            release_year = steampi.get_release_year(app_id)
        assert release_year == 2007


if __name__ == '__main__':
    unittest.main()
