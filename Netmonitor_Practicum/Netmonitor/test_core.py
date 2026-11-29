import tempfile
import unittest
from pathlib import Path
from core import Directory, parse

class Tests(unittest.TestCase):
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory();self.root=Path(self.tmp.name);self.d=Directory(':memory:')
    def tearDown(self):self.d.db.close();self.tmp.cleanup()
    def file(self,text):
        p=self.root/'input.clf';p.write_text(text,encoding='utf-8');return p
    def test_real_source(self):
        p=Path(__file__).parent/'data'/'25099.clf'
        self.assertEqual(self.d.import_file(p),2286)
        r=self.d.search('СОФИЙСКАЯ')[0]
        self.assertEqual((r['mcc'],r['mnc'],r['area'],r['cid']),('250','99',5143,10011))
        self.assertIsNone(r['lat']);self.assertEqual(self.d.import_file(p),0)
        self.assertEqual(len(self.d.search(limit=500,offset=2000)),286)
    def test_leading_zero(self):
        r=parse(b'000A000B25001 Example')[0]
        self.assertEqual(r[1:5],('250','01',11,10))
    def test_three_digit_mnc(self):
        r=parse(b'000A000B310260 Example')[0];self.assertEqual(r[2],'260')
    def test_atomic_bad_input(self):
        p=self.file('000A000B25001 valid\ninvalid')
        with self.assertRaisesRegex(ValueError,'Строка 2'):self.d.import_file(p)
        self.assertEqual(self.d.count(),0)
        self.assertEqual(self.d.db.execute('select count(*) from sources').fetchone()[0],0)
    def test_v3_order_and_unknown_coords(self):
        r=parse(b'//cell list exchange format v3.0//\n25001;0xA;0xB;0;0;0;0;Address;0')[0]
        self.assertEqual(r[3:7],(11,10,None,None))
    def test_csv_roundtrip(self):
        p=self.file('radio;mcc;mnc;area;cid;lat;lon;description\nL;250;01;7;105217;55.7;37.6;"Test; row"')
        self.d.import_file(p);out=self.root/'out.csv';self.d.export(out)
        r=parse(out.read_bytes())[0];self.assertEqual(r[:8],('L','250','01',7,105217,55.7,37.6,'Test; row'))
    def test_invalid_coordinate_and_lte_id(self):
        for row in ['L;250;01;7;123;nan;37;test','L;250;01;7;268435456;;;test','L;250;01;7;123;55;;test']:
            with self.assertRaises(ValueError):parse(('radio;mcc;mnc;area;cid;lat;lon;description\n'+row).encode())
    def test_literal_search(self):
        self.d.import_file(self.file('000A000B25001 Example'))
        self.assertEqual(len(self.d.search("' OR 1=1 --")),0)
        self.assertEqual(len(self.d.search('%')),0)
        self.assertEqual(len(self.d.search(mnc='01')),1)
        self.assertEqual(len(self.d.search(mnc='1')),0)
    def test_distinct_sources_preserved(self):
        self.d.import_file(self.file('000A000B25001 Example'))
        self.d.import_file(self.file('000A000B25001 Other observation'))
        self.assertEqual(self.d.count(),2)

if __name__=='__main__':unittest.main()
