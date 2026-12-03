import unittest
from purged_split import split

class SplitTests(unittest.TestCase):
    def setUp(self): self.samples=[{'id':'a','start':1,'label_end':3},{'id':'b','start':3,'label_end':9},{'id':'c','start':10,'label_end':12},{'id':'d','start':14,'label_end':20}]
    def test_purge_and_gap(self):
        r=split(self.samples,[{'start':10,'end':15}],1)[0]
        self.assertEqual(r['train'],['a']); self.assertEqual(r['purged'],['b']); self.assertEqual(r['test'],['c','d'])
    def test_overlap_without_gap(self):
        self.samples[1]['label_end']=10
        self.assertEqual(split(self.samples,[{'start':10,'end':15}])[0]['purged'],['b'])
    def test_end_exclusive(self):
        self.assertNotIn('d',split(self.samples,[{'start':10,'end':14}])[0]['test'])
    def test_expanding_later(self):
        r=split(self.samples,[{'start':10,'end':15},{'start':21,'end':22}])
        self.assertEqual(r[1]['train'],['a','b','c','d'])
    def test_invalid_interval(self):
        self.samples[0]['label_end']=0
        with self.assertRaises(ValueError): split(self.samples,[])
    def test_overlapping_windows(self):
        with self.assertRaises(ValueError): split([], [{'start':1,'end':3},{'start':2,'end':5}])
    def test_gap_negative(self):
        with self.assertRaises(ValueError): split([],[],-1)
    def test_duplicate_ids(self):
        with self.assertRaises(ValueError): split([self.samples[0],self.samples[0]],[])
    def test_boolean_not_timestamp(self):
        self.samples[0]['start']=True
        with self.assertRaises(ValueError): split(self.samples,[])
