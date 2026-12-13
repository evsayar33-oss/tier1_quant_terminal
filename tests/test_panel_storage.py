import gzip,tempfile,unittest
from pathlib import Path
import pandas as pd
from panel_storage import write_panel

class TestPanelStorage(unittest.TestCase):
    def test_exact_csv_and_deterministic_reuse(self):
        panel=pd.DataFrame({"asset":["XAU","NQ","BTC"]*100,"value":[1.25,-2.5,0.]*100})
        with tempfile.TemporaryDirectory() as d:
            p=Path(d)/"panel.csv.gz";q=Path(d)/"other.csv.gz"
            a=write_panel(panel,p);b=write_panel(panel,q)
            self.assertEqual(p.read_bytes(),q.read_bytes())
            self.assertEqual(gzip.decompress(p.read_bytes()),panel.to_csv(index=False).encode())
            self.assertEqual(a["sha256"],b["sha256"])
            self.assertLess(a["compressed_bytes"],a["logical_csv_bytes"])
            mtime=p.stat().st_mtime_ns
            self.assertTrue(write_panel(panel,p)["unchanged_payload_reused"])
            self.assertEqual(p.stat().st_mtime_ns,mtime)
            panel.loc[0,"value"]=8.
            self.assertFalse(write_panel(panel,p)["unchanged_payload_reused"])
            self.assertEqual(gzip.decompress(p.read_bytes()),panel.to_csv(index=False).encode())

if __name__=="__main__":unittest.main()
