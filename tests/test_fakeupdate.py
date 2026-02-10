import unittest,sys,os
sys.path.insert(0,os.path.join(os.path.dirname(__file__),"..","src"))
from nullsec_payload_fakeupdate.core import FakeUpdateDetector

class TestFake(unittest.TestCase):
    def test_fake(self):
        f=FakeUpdateDetector()
        r=f.analyze_page("URGENT UPDATE REQUIRED! Click here to update your browser now!")
        self.assertEqual(r["verdict"],"MALICIOUS")
    def test_clean(self):
        f=FakeUpdateDetector()
        r=f.analyze_page("Welcome to our website. Enjoy browsing!")
        self.assertEqual(r["verdict"],"CLEAN")

if __name__=="__main__": unittest.main()
