import os
import tempfile
import unittest
from unittest import mock

import requests

import steampi
from steampi.tests.fake_data import FakeResponse


class TestJsonUtilsMethods(unittest.TestCase):
    def test_get_data_path(self) -> None:
        assert steampi.get_data_path() == 'data/'

    def test_download_json_data(self) -> None:
        url = 'https://store.steampowered.com/api/appdetails?appids=440'
        with mock.patch(
            'requests.get',
            return_value=FakeResponse({'hello': 'world'}, status_code=200),
        ) as mock_get:
            data, status_code = steampi.download_json_data(url, verbose=True)
        mock_get.assert_called_once_with(url, timeout=10.0)
        assert data == {'hello': 'world'}
        assert status_code == 200

    def test_download_json_data_with_custom_timeout(self) -> None:
        url = 'https://store.steampowered.com/api/appdetails?appids=440'
        with mock.patch(
            'requests.get',
            return_value=FakeResponse({'hello': 'world'}, status_code=200),
        ) as mock_get:
            data, status_code = steampi.download_json_data(url, timeout=1.5)
        mock_get.assert_called_once_with(url, timeout=1.5)
        assert data == {'hello': 'world'}
        assert status_code == 200

    def test_download_json_data_with_faulty_status_code(self) -> None:
        url = 'https://store.steampowered.com/api/appdetails?appids=440'
        with mock.patch(
            'requests.get',
            return_value=FakeResponse(None, status_code=404),
        ):
            data, status_code = steampi.download_json_data(url, verbose=True)
        assert data is None
        assert status_code == 404

    def test_download_json_data_with_request_errors(self) -> None:
        url = 'https://store.steampowered.com/api/appdetails?appids=440'
        for error in (requests.Timeout(), requests.ConnectionError()):
            with self.subTest(error=type(error).__name__):
                with mock.patch('requests.get', side_effect=error):
                    data, status_code = steampi.download_json_data(url, verbose=False)
                assert data is None
                assert status_code is None

    def test_download_json_data_with_invalid_json(self) -> None:
        url = 'https://store.steampowered.com/api/appdetails?appids=440'
        response = mock.Mock()
        response.status_code = 200
        response.json.side_effect = ValueError('Invalid JSON')
        with mock.patch('requests.get', return_value=response):
            data, status_code = steampi.download_json_data(url, verbose=False)
        assert data is None
        assert status_code == 200

    def test_save_json_data(self) -> None:
        json_data = {'hello, world': 37, 'hello, universe': 42}
        with tempfile.TemporaryDirectory() as tmp_dir:
            json_filename = os.path.join(tmp_dir, 'unit_test.json')
            assert steampi.save_json_data(json_filename, json_data)
            assert os.path.isfile(json_filename)

    def test_load_json_data(self) -> None:
        json_data = {'hello, world': 37, 'hello, universe': 42}
        with tempfile.TemporaryDirectory() as tmp_dir:
            json_filename = os.path.join(tmp_dir, 'unit_test.json')
            steampi.save_json_data(json_filename, json_data)
            loaded_data = steampi.load_json_data(json_filename)
        assert loaded_data == json_data


if __name__ == '__main__':
    unittest.main()
