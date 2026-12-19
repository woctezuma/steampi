import os
import tempfile
import unittest
from unittest import mock

import requests

import steampi
from steampi.tests.fake_data import FAKE_APPDETAILS, FakeResponse


class TestApiMethods(unittest.TestCase):
    def test_get_appdetails_url(self) -> None:
        app_id = '440'
        expected_url = 'https://store.steampowered.com/api/appdetails?appids=' + str(
            app_id,
        )
        assert steampi.get_appdetails_url(app_id) == expected_url

    def test_download_app_details(self) -> None:
        app_id = '440'
        with mock.patch(
            'requests.get',
            return_value=FakeResponse(FAKE_APPDETAILS, status_code=200),
        ):
            (app_details, is_success, status_code) = steampi.download_app_details(app_id)
        assert is_success
        assert status_code == 200
        assert app_details['release_date']['date'] == '10 Oct, 2007'

    def test_download_app_details_with_request_error(self) -> None:
        with mock.patch('requests.get', side_effect=requests.ConnectionError()):
            app_details, is_success, status_code = steampi.download_app_details('440')
        assert app_details == {}
        assert not is_success
        assert status_code is None

    def test_get_appdetails_filename(self) -> None:
        app_id = '440'
        with tempfile.TemporaryDirectory() as tmp_dir:
            data_path = os.path.join(tmp_dir, '')
            with mock.patch(
                'steampi.json_utils.get_data_path',
                return_value=data_path,
            ):
                filename = steampi.get_appdetails_filename(app_id)
            expected_filename = data_path + 'appdetails/appID_' + str(app_id) + '.json'
            assert filename == expected_filename
            assert os.path.isdir(data_path + 'appdetails')

    def test_load_app_details(self) -> None:
        app_id = '440'
        with tempfile.TemporaryDirectory() as tmp_dir:
            data_path = os.path.join(tmp_dir, '')
            with mock.patch(
                'steampi.json_utils.get_data_path',
                return_value=data_path,
            ):
                with mock.patch(
                    'requests.get',
                    return_value=FakeResponse(FAKE_APPDETAILS, status_code=200),
                ):
                    (_, is_success, _) = steampi.load_app_details(app_id)
                assert is_success

                # The second call must be served from the local cache, without any HTTP request.
                with mock.patch(
                    'requests.get',
                    side_effect=AssertionError('Unexpected HTTP request'),
                ):
                    (_, is_success_cached, status_code_cached) = steampi.load_app_details(
                        app_id,
                    )
                assert is_success_cached
                assert status_code_cached is None


if __name__ == '__main__':
    unittest.main()
