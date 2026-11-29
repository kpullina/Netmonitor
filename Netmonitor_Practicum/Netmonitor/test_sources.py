import tempfile, unittest
from pathlib import Path
from gsm_si3 import decode, read
from response_file import read as response
from core import Directory
from main import analyze_frame
ROOT=Path(__file__).resolve().parent
class Sources(unittest.TestCase):
    def test_published(self):
        self.assertEqual(read(ROOT/'examples/published.si3'),('G','262','03',9127,5417))
    def test_short_other_and_invalid_digits(self):
        data=bytes.fromhex((ROOT/'examples/published.si3').read_text())
        for b in [data[:-1],b'\x06\x1a'+data[2:],data[:4]+b'\xff'+data[5:]]:
            with self.assertRaises(ValueError):decode(b)
        self.assertEqual(decode(b'\x49'+data),decode(data))
    def test_three_digit_mnc(self):
        data=bytearray.fromhex((ROOT/'examples/published.si3').read_text());data[4:7]=bytes.fromhex('13 00 62')
        self.assertEqual(decode(data)[1:3],('310','260'))
    def test_lookup_identity_is_scoped(self):
        d=Directory(':memory:');d.import_file(ROOT/'data/yartsevo.csv')
        self.assertIn('55.065278',analyze_frame(d,ROOT/'examples/yartsevo_test.si3'))
        d.db.execute("UPDATE cells SET mnc='098'")
        self.assertIn('отсутствуют',analyze_frame(d,ROOT/'examples/yartsevo_test.si3'));d.db.close()
    def test_response_contract(self):
        self.assertEqual(response(ROOT/'examples/schema_test.json')[0]['cid'],34)
        with tempfile.TemporaryDirectory() as tmp:
            p=Path(tmp)/'empty.json';p.write_text('{"networks":[]}')
            self.assertEqual(response(p),[])
            p.write_text('{"networks":[{"cells":[],"mcc":250,"mnc":1}]}')
            with self.assertRaisesRegex(ValueError,'plmnId'):response(p)
