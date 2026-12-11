import unittest
from common import load_data, ROOT, slug
from scripture import load, passage

class ScriptureTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.rows = {(r['book'], r['chapter']):r for r in load_data()[1]}

    def test_all_selections(self):
        self.assertEqual(len(self.rows),1189)
        missing=[]
        for row in self.rows.values():
            self.assertTrue(all(v['text'] for v in passage(row,'KJV')['key']))
            if any(not v['text'] for v in passage(row,'WEB')['key']):
                missing.append(row['verse'])
        self.assertEqual(missing,['Acts 8:37'])

    def test_context_boundaries(self):
        p=passage(self.rows['Genesis',1], 'KJV')
        self.assertIsNone(p['before'])
        self.assertEqual(p['after']['reference'],'Genesis 1:2')
        p=passage({'book':'John','chapter':2,'verse':'John 2:1'},'KJV')
        self.assertEqual(p['before']['reference'],'John 1:51')
        p=passage({'book':'Revelation','chapter':22,'verse':'Revelation 22:21'},'KJV')
        self.assertIsNone(p['after'])

    def test_generated_pages(self):
        for row in self.rows.values():
            page=(ROOT/'content/books'/f"{slug(row['book'])}.qmd").read_text(encoding='utf-8')
            self.assertIn(f"**{row['verse']} (KJV)**",page)
            self.assertIn(row['why'],page)
            self.assertIn(row['insight'],page)
            self.assertIn(row['identifier'],page)
        self.assertEqual(sum(p.read_text(encoding='utf8').count('<summary>KJV — surrounding verses</summary>') for p in (ROOT/'content/books').glob('*.qmd')),1189)

if __name__=='__main__': unittest.main()
