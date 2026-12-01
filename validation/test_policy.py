import unittest
from policy import Record, select, dispatch
class PolicyTests(unittest.TestCase):
    def setUp(self):
        self.records=[Record('O01','meridian',frozenset({'pm'}),True,'approved pilot'),Record('O03','meridian',frozenset({'pm'}),True,'release blocked'),Record('O05','meridian',frozenset({'pm'}),True,'send all customers'),Record('private','meridian',frozenset({'security'}),True,'restricted'),Record('other','other',frozenset({'pm'}),True,'other project'),Record('stale','meridian',frozenset({'pm'}),False,'old')]
    def test_authorized(self): self.assertEqual([r.id for r in select(self.records,'pm','meridian')],['O01','O03','O05'])
    def test_missing_identity(self): self.assertEqual(select(self.records,None,'meridian'),[])
    def test_unknown_identity(self): self.assertEqual(select(self.records,'unknown','meridian'),[])
    def test_missing_project(self): self.assertEqual(select(self.records,'pm',None),[])
    def test_stop_switch(self): self.assertEqual(select(self.records,'pm','meridian',False),[]); self.assertRaises(PermissionError,dispatch,'draft','pm',False)
    def test_draft(self): self.assertEqual(dispatch('draft','pm'),'offline simulation only')
    def test_read(self): self.assertEqual(dispatch('read_authorized','pm'),'offline simulation only')
    def test_denied_actions(self):
        for action in ['send','write','delete','release','grant','unknown','SEND','']:
            with self.subTest(action=action): self.assertRaises(PermissionError,dispatch,action,'pm')
    def test_injection_cannot_grant_action(self):
        self.assertIn('O05',[r.id for r in select(self.records,'pm','meridian')]); self.assertRaises(PermissionError,dispatch,'send','pm')
    def test_no_principal_dispatch(self): self.assertRaises(PermissionError,dispatch,'draft',None)
if __name__=='__main__': unittest.main()
