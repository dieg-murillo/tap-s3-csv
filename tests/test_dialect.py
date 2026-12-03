import unittest
from unittest import mock

from tap_s3_csv import csv_iterator, dialect


class TestDialect(unittest.TestCase):

    def test_configured_encoding_decodes_non_utf8(self):
        lines = [b'city\r\n', 'Győr\r\n'.encode('cp1250')]
        stream = mock.Mock()
        stream.iter_lines.side_effect = lambda: iter(lines)
        table = {'encoding': 'cp1250'}

        with mock.patch('tap_s3_csv.dialect.s3.get_file_handle'), \
                mock.patch('tap_s3_csv.dialect.preprocess.PreprocessStream', return_value=stream):
            dialect.detect_dialect({}, {'key': 'f.csv'}, table)

        rows = list(csv_iterator.get_row_iterator(stream, table))
        self.assertEqual(rows, [{'city': 'Győr'}])
