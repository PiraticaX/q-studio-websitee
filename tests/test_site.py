import unittest,json,re
from pathlib import Path
from html.parser import HTMLParser
R=Path(__file__).resolve().parents[1]
class Links(HTMLParser):
 def __init__(self):super().__init__();self.urls=[]
 def handle_starttag(self,tag,attrs):
  for k,v in attrs:
   if k in ['href','src'] and v:self.urls.append(v)
class SiteTests(unittest.TestCase):
 def test_catalogue_is_real_unique_and_scoped(self):
  ps=json.loads((R/'data/projects.json').read_text());self.assertEqual(len(ps),30);self.assertEqual(len({p['id'] for p in ps}),30)
  for p in ps:self.assertTrue(p['tested']);self.assertTrue(p['scope']);self.assertRegex(p['sha256'],r'^[a-f0-9]{64}$');self.assertGreater(p['variants'],0)
 def test_internal_links_and_assets_exist(self):
  for path in R.rglob('index.html'):
   if '.git' in path.parts:continue
   h=Links();h.feed(path.read_text())
   for url in h.urls:
    if url.startswith(('https:','http:','mailto:','#')):continue
    file=(R/url.lstrip('/') if url.startswith('/') else path.parent/url.split('#')[0].split('?')[0]).resolve()
    self.assertTrue(file.exists(),(path,url))
 def test_no_hidden_marketing_or_personal_storage(self):
  js=(R/'assets/site.js').read_text();self.assertNotIn('localStorage.',js);self.assertNotIn('sessionStorage.',js)
  self.assertIn("response.ok",js);self.assertIn('window.location.assign(url)',js);self.assertIn('config.formActivated',js)
  self.assertIn("location.protocol!=='https:'",js)
  for p in [R/'index.html',R/'downloads/index.html',R/'projects/index.html']:
   t=p.read_text();self.assertIn('name="phone"',t);self.assertIn('Phone number <small>optional',t);self.assertNotIn('name="phone" required',t);self.assertNotIn('type="checkbox" checked',t)
 def test_publishing_is_static_and_aws_free(self):
  workflow=(R/'.github/workflows/pages.yml').read_text();self.assertIn('actions/deploy-pages',workflow);self.assertNotIn('AWS_',workflow)
  config=json.loads((R/'data/config.json').read_text());self.assertEqual(config['contact'],'info@qiris.in');self.assertEqual(config['formEndpoint'],'https://formspree.io/f/mljnllll')
 def test_preview_limits_are_visible(self):
  t=(R/'downloads/index.html').read_text();self.assertIn('Unsigned',t);self.assertIn('qualification is pending',t)
if __name__=='__main__':unittest.main()
