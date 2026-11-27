import unittest

from adb_utils import parse_adb_cell_info, parse_netmonster_ui


def make_ui_xml(lines):
    nodes = []
    for index, value in enumerate(lines):
        y = index * 30
        nodes.append(
            f'<node text="{value}" content-desc="" bounds="[0,{y}][500,{y + 20}]" />'
        )
    return "<hierarchy>" + "".join(nodes) + "</hierarchy>"


class ParseAdbCellInfoTests(unittest.TestCase):
    def test_registered_lte_cell_and_missing_tac_cid(self):
        sample = (
            "CellInfoLte:{mRegistered=YES mCellConnectionStatus=0 "
            "CellIdentityLte:{mPci=339 mEarfcn=1602 mBands=[3] "
            "mBandwidth=20000 mMcc=250 mMnc=02 "
            "mAlphaLong=MegaFon mAdditionalPlmns={} mCsgInfo=null}}"
        )
        result = parse_adb_cell_info(sample)
        self.assertEqual(result["radio_type"], "LTE")
        self.assertEqual(result["mcc"], 250)
        self.assertEqual(result["mnc"], 2)
        self.assertIsNone(result["lac"])
        self.assertIsNone(result["cid"])

    def test_registered_cell_is_chosen_over_neighbor(self):
        sample = (
            "CellInfoLte:{mRegistered=NO "
            "CellIdentityLte:{mPci=218 mMcc=250 mMnc=02 "
            "mTac=1111 mCi=2222}} "
            "CellInfoLte:{mRegistered=YES "
            "CellIdentityLte:{mPci=339 mMcc=250 mMnc=02 "
            "mTac=9082 mCi=27322910}}"
        )
        result = parse_adb_cell_info(sample)
        self.assertEqual(result["lac"], 9082)
        self.assertEqual(result["cid"], 27322910)

    def test_wcdma_identifiers(self):
        sample = (
            "CellInfoWcdma:{mRegistered=YES "
            "CellIdentityWcdma:{mMcc=250 mMnc=02 "
            "mLac=9058 mCid=32956}}"
        )
        result = parse_adb_cell_info(sample)
        self.assertEqual(result["radio_type"], "UMTS")
        self.assertEqual(result["lac"], 9058)
        self.assertEqual(result["cid"], 32956)

    def test_no_identity_raises_clear_error(self):
        with self.assertRaisesRegex(ValueError, "CellIdentity"):
            parse_adb_cell_info("no cell identity available")


class ParseNetMonsterUiTests(unittest.TestCase):
    def test_complete_lte_card(self):
        xml = make_ui_xml([
            "NetMonster", "MegaFon", "250 02", "LTE",
            "TAC 9082", "CI 27323010"
        ])
        result = parse_netmonster_ui(xml)
        self.assertEqual(result, {
            "radio_type": "LTE",
            "mcc": 250,
            "mnc": 2,
            "lac": 9082,
            "cid": 27323010,
        })

    def test_lte_ci_is_reconstructed_from_enb_and_local_cid(self):
        xml = make_ui_xml([
            "NetMonster", "MegaFon", "250 02", "LTE",
            "TAC 9082", "eNb:CID 106730:130"
        ])
        result = parse_netmonster_ui(xml)
        self.assertEqual(result["cid"], 27323010)

    def test_lte_card_is_selected_without_mixing_operator_fields(self):
        xml = make_ui_xml([
            "NetMonster",
            "Beeline", "250 99", "GSM", "LAC 26881", "CID 29673",
            "MegaFon", "250 02", "LTE", "TAC 9082", "CI 27323010"
        ])
        result = parse_netmonster_ui(xml)
        self.assertEqual(result["radio_type"], "LTE")
        self.assertEqual(result["mnc"], 2)
        self.assertEqual(result["lac"], 9082)
        self.assertEqual(result["cid"], 27323010)

    def test_incomplete_lte_does_not_take_gsm_identifiers(self):
        xml = make_ui_xml([
            "NetMonster",
            "Beeline", "250 99", "GSM", "LAC 26881", "CID 29673",
            "MegaFon", "250 02", "LTE", "PCI 339", "EARFCN 1602"
        ])
        with self.assertRaisesRegex(ValueError, "TAC/LAC.*CID/CI"):
            parse_netmonster_ui(xml)

    def test_invalid_xml_raises_clear_error(self):
        with self.assertRaisesRegex(ValueError, "прочитать экран"):
            parse_netmonster_ui("<hierarchy><node>")

    def test_missing_radio_header_raises_clear_error(self):
        xml = make_ui_xml(["NetMonster", "MegaFon", "250 02", "PCI 339"])
        with self.assertRaisesRegex(ValueError, "заголовок"):
            parse_netmonster_ui(xml)


if __name__ == "__main__":
    unittest.main()
