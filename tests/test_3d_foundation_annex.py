"""Static metadata regression checks; no engine, network or model execution."""
import json
from pathlib import Path
import unittest

ROOT=Path(__file__).resolve().parents[1]

class FoundationAnnexTests(unittest.TestCase):
    def setUp(self):
        self.data=json.loads((ROOT/'3d-foundation.lock.json').read_text(encoding='utf-8'))
        self.rows=self.data['items']
        self.by_id={r['id']:r for r in self.rows}
    def test_all_twenty(self):
        self.assertEqual([r['number'] for r in self.rows],list(range(1,21)))
        self.assertEqual(len(self.by_id),20)
        self.assertEqual(len({r['repo'].lower() for r in self.rows}),20)
    def test_fixed_documentation_links(self):
        for row in self.rows:
            self.assertRegex(row['commit'],r'^[0-9a-f]{40}$')
            self.assertEqual(row['url'],'https://github.com/'+row['repo'])
            self.assertTrue(row['readme'].lower().endswith('.md'))
            for path in [row['readme'],*row['license_paths']]:
                self.assertNotIn('..',path.split('/'))
            if row.get('setup_doc'):
                self.assertRegex(row['setup_doc_blob'],r'^[0-9a-f]{40}$')
    def test_overlap_markers(self):
        self.assertEqual([r['number'] for r in self.rows if r['overlap_reference']],[1,2,3,4])
    def test_no_execution_or_weight_fetch_claims(self):
        for row in self.rows:
            self.assertEqual(row['verification'],'documentation-and-public-metadata-only')
            self.assertTrue(row['asset_rights'].startswith('Not independently cleared'))
            for model in row['weight_metadata']:
                self.assertRegex(model['sha'],r'^[0-9a-f]{40}$')
                self.assertTrue(model['url'].startswith('https://huggingface.co/'))
                self.assertIn('no weights fetched',model['evidence'])
    def test_custom_and_mixed_licenses(self):
        self.assertIn('proprietary',self.by_id['claude-code']['code_license_review'])
        self.assertIn('custom',self.by_id['hunyuan3d-2']['code_license_review'])
        self.assertIn('SAM License',self.by_id['sam3d-objects']['code_license_review'])
        self.assertIn('GPL-3.0-or-later',self.by_id['blender-mcp']['code_license_review'])
    def test_hardware_requirements(self):
        self.assertIn('>=24GB',self.by_id['trellis2']['requirements_en'])
        self.assertIn('>=32GB',self.by_id['sam3d-objects']['requirements_en'])
        self.assertIn('manually gated',self.by_id['sam3d-objects']['requirements_en'])
        self.assertIn('6GB',self.by_id['triposr']['requirements_en'])
        self.assertIn('not Mac ARM',self.by_id['infinigen']['requirements_en'])
    def test_weights_metadata_not_code_license_assumption(self):
        self.assertEqual(self.by_id['trellis2']['weight_metadata'][0]['license'],'mit')
        self.assertEqual(self.by_id['sam3d-objects']['weight_metadata'][0]['gated'],'manual')
        self.assertEqual(self.by_id['hunyuan3d-2']['weight_metadata'][0]['license'],'other')
        rmbg=next(m for m in self.by_id['partcrafter']['weight_metadata'] if m['id']=='briaai/RMBG-1.4')
        self.assertEqual(rmbg['license'],'other')
    def test_base_catalog_unchanged_count(self):
        self.assertEqual(len(json.loads((ROOT/'sources.lock.json').read_text(encoding='utf-8'))['items']),8)
    def test_readme_links_and_annex(self):
        for name in ['README.md','README.ja.md']:
            self.assertIn('docs/3D_FOUNDATION.md',(ROOT/name).read_text(encoding='utf-8'))
        text=(ROOT/'docs/3D_FOUNDATION.md').read_text(encoding='utf-8')
        self.assertIn('No tool installation, model download',text)
        self.assertIn('16GB VRAM',text)
        self.assertIn('Beauty and Clay',text)

if __name__=='__main__':unittest.main()
