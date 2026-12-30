import copy
import unittest
from unittest.mock import patch
import workbench as w

class CatalogTests(unittest.TestCase):
    def setUp(self): self.d=w.load()
    def test_exact_eight(self): self.assertEqual(set(x['id'] for x in self.d['items']),set(w.ROLES))
    def test_all_pinned(self): self.assertTrue(all(w.validsha(x['commit']) for x in self.d['items']))
    def test_two_releases(self): self.assertEqual(sum(x['latest_stable_release'] is not None for x in self.d['items']),2)
    def test_invalid_count(self):
        self.d['items'].pop()
        with self.assertRaises(w.ReviewError): w.validate(self.d)
    def test_duplicate(self):
        self.d['items'][1]=self.d['items'][0].copy()
        with self.assertRaises(w.ReviewError): w.validate(self.d)
    def test_invalid_url(self):
        self.d['items'][0]['url']='http://evil.invalid'
        with self.assertRaises(w.ReviewError): w.validate(self.d)
    def test_path_traversal(self):
        self.d['items'][0]['readme']='../README.md'
        with self.assertRaises(w.ReviewError): w.validate(self.d)
    def test_invalid_sha(self):
        self.d['items'][0]['commit']='main'
        with self.assertRaises(w.ReviewError): w.validate(self.d)
    def test_inflated_verification(self):
        self.d['items'][0]['verification']='tested'
        with self.assertRaises(w.ReviewError): w.validate(self.d)
    def test_invalid_release(self):
        self.d['items'][0]['latest_stable_release']['commit']='main'
        with self.assertRaises(w.ReviewError): w.validate(self.d)
    def test_bad_date(self):
        self.d['checked_at_utc']='yesterday'
        with self.assertRaises(w.ReviewError): w.validate(self.d)

class PlannerTests(unittest.TestCase):
    def setUp(self): self.d=w.load()
    def test_each_profile(self):
        for p,ids in w.PROFILES.items(): self.assertEqual([r['id'] for r in w.plan(self.d,p)['candidates']],ids)
    def test_local_character(self):
        self.assertEqual(w.plan(self.d,'character',True)['candidates'][0]['status'],'blocked-pending-local-only-proof')
    def test_local_icon(self):
        self.assertEqual(w.plan(self.d,'presentation',True)['candidates'][1]['status'],'blocked-pending-local-only-proof')
    def test_local_room(self):
        self.assertEqual(w.plan(self.d,'environment',True)['candidates'][0]['status'],'blocked-pending-local-only-proof')
    def test_gate_counts(self):
        for p in w.PROFILES:
            self.assertTrue(all(len(r['gates'])>=4 for r in w.plan(self.d,p)['candidates']))
    def test_no_mutation(self):
        before=copy.deepcopy(self.d); w.plan(self.d,'object')
        self.assertEqual(before,self.d)
    def test_sketch_direction(self):
        self.assertIn('3D model',w.plan(self.d,'presentation')['candidates'][0]['scope'])
    def test_unknown_profile(self):
        with self.assertRaises(w.ReviewError): w.plan(self.d,'everything')
    def test_no_network(self):
        with patch('socket.socket',side_effect=AssertionError),patch('subprocess.Popen',side_effect=AssertionError):
            self.assertEqual(w.plan(w.load(),'environment')['mode'],'planning-only')
if __name__=='__main__': unittest.main()
