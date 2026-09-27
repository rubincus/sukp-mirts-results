import copy
import hashlib
import sys
from pathlib import Path
import unittest
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
import verify_solutions as v

RAW=b'm=3 n=3 knapsack size=7\nThe profit of 3 items:\n5 6 9\nThe weight of 3 elements:\n2 3 5\nRelation matrix:\n1 1 0\n0 1 0\n0 0 1\n'

class VerifierTests(unittest.TestCase):
    def setUp(self):
        self.input=v.read_instance(RAW,{0,1,2})
        self.cert=dict(instance_uid='toy',instance_sha256=v.digest(RAW),items=3,elements=3,capacity=7,profit=11,weight=5,feasible=True,selected_items_0based=[0,1],selection_sha256=v.digest(bytes([1,1,0])))
    def check(self,c=None):
        return v.verify(c or self.cert,self.input,v.digest(RAW),'toy')
    def test_shared_elements_charged_once(self):
        self.assertEqual(self.check()['weight'],5)
    def test_empty_feasible(self):
        c=dict(self.cert,selected_items_0based=[],profit=0,weight=0,selection_sha256=v.digest(bytes(3)))
        self.assertEqual(self.check(c)['profit'],0)
    def test_rejects_tampering(self):
        for changes in [dict(profit=12),dict(weight=6),dict(capacity=8),dict(instance_sha256='0'*64),dict(instance_uid='other'),dict(selection_sha256='0'*64),dict(x=[1,0,0]),dict(items=True),dict(selected_items_0based=[True,1]),dict(selected_items_0based=[0,0]),dict(selected_items_0based=[-1]),dict(selected_items_0based=[3])]:
            with self.subTest(changes=changes),self.assertRaises(ValueError):self.check(dict(self.cert,**changes))
    def test_infeasible_union(self):
        c=dict(self.cert,selected_items_0based=[0,2],profit=14,weight=10,selection_sha256=v.digest(bytes([1,0,1])))
        with self.assertRaises(ValueError):self.check(c)
    def test_rejects_malformed_matrix(self):
        for raw in [RAW.replace(b'1 1 0',b'1 2 0'),RAW.replace(b'1 1 0',b'110'),RAW+b'0\n']:
            with self.assertRaises(ValueError):v.read_instance(raw,{0})

if __name__=='__main__':unittest.main()
