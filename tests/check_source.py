import pathlib, re, unittest, yaml
from urllib.parse import urlsplit
ROOT = pathlib.Path(__file__).resolve().parent.parent
def front(path):
    data = path.read_text()
    assert data.startswith("---\n")
    return yaml.safe_load(data.split("---", 2)[1]), data.split("---", 2)[2]
class Check(unittest.TestCase):
    def test_config(self):
        cfg = yaml.safe_load((ROOT/'_config.yml').read_text())
        self.assertTrue(cfg['url'].startswith('https://'))
        self.assertIn('jekyll-feed', cfg['plugins'])
        self.assertIn('jekyll-sitemap', cfg['plugins'])
        self.assertEqual(cfg['baseurl'], '/ai-research-journal')
        self.assertEqual(cfg['timezone'],'Asia/Seoul')
    def test_posts(self):
        posts=list((ROOT/'_posts').glob('*.md'))
        self.assertGreaterEqual(len(posts), 1)
        for p in posts:
            meta, body = front(p)
            self.assertRegex(p.name,r'^\d{4}-\d\d-\d\d-[a-z0-9]+(?:-[a-z0-9]+)*\.md$')
            for k in ('title','description','date','category','tags','sources'):
                self.assertIn(k,meta)
            self.assertEqual(str(meta['date'])[:10],p.name[:10])
            self.assertGreater(len(body),500)
            self.assertGreaterEqual(len(meta['sources']),1 if meta.get('affiliate') else 2)
            for src in meta['sources']:
                self.assertEqual(urlsplit(src['url']).scheme,'https')
                self.assertTrue(src['title'] and src['note'])
            if meta.get('affiliate'):
                self.assertEqual(meta.get('affiliate_key'),'g304-registration-proof')
                self.assertIn('직접 사용 후기가 아닙니다',body)
            elif meta.get('section') == 'newsletter':
                self.assertTrue(meta.get('image') and meta.get('image_alt') and meta.get('image_caption'))
                self.assertIn('newsletter-feed.xml',body)
            elif meta.get('section') == 'life':
                self.assertIn(meta.get('life_topic'),['생활비 절약','가전·IT','집안일·살림','여행·여가','생활 속 AI'])
                self.assertTrue(meta.get('image') and meta.get('image_alt') and meta.get('image_caption'))
            elif meta.get('section') == 'game':
                self.assertTrue(meta.get('game'))
                self.assertIn('수익을 보장하지 않습니다',body)
            else:
                self.assertIn('실제 대화가 아닙니다',body)
    def test_routes_assets(self):
        for name in ('about','privacy','archive','games','life','newsletter'):
            paths=[ROOT/f'{name}.md',ROOT/f'{name}.html']
            p=next(p for p in paths if p.exists())
            self.assertEqual(front(p)[0]['permalink'],f'/{name}/')
        for name in ('favicon.svg','css/main.css'):
            self.assertTrue((ROOT/f'assets/{name}').is_file())
        cfg = yaml.safe_load((ROOT/'_config.yml').read_text())
        self.assertIn('sitemap.xml',(ROOT/'robots.txt').read_text())
        self.assertIn('feed.xml',(ROOT/'_layouts/default.html').read_text())
        self.assertIn("'/life/' | relative_url",(ROOT/'_layouts/default.html').read_text())
        self.assertIn('where: "section", "life"',(ROOT/'life.html').read_text())
        self.assertIn("'/newsletter/' | relative_url",(ROOT/'_layouts/default.html').read_text())
        self.assertIn('where: "section", "newsletter"',(ROOT/'newsletter-feed.xml').read_text())
    def test_ads_off(self):
        ad=yaml.safe_load((ROOT/'_data/monetization.yml').read_text())
        self.assertFalse(ad['adsense']['enabled'])
        self.assertFalse(ad['adsense']['mid_article']['enabled'])
        self.assertFalse(ad['adsense']['mid_article']['approved'])
        self.assertEqual(ad['adsense']['mid_article']['slot'],'')
        mid=(ROOT/'_includes/mid-ad.html').read_text()
        self.assertIn('google.enabled == true and mid.enabled == true and mid.approved == true',mid)
        self.assertNotIn('<script',mid)
        self.assertFalse(ad['coupang']['enabled'])
        self.assertEqual(ad['coupang']['program'], 'partners_cash_affiliate')
        self.assertTrue(ad['coupang']['review_proof_enabled'])
        self.assertEqual(ad['coupang']['allowed_post'],'g304-registration-proof')
        self.assertTrue(ad['coupang']['banner_enabled'])
        self.assertTrue(ad['coupang']['homepage_banner_enabled'])
        self.assertEqual(ad['coupang']['banner_url'],'https://coupa.ng/cslbf3')
        self.assertEqual(len(ad['coupang']['products']),1)
        self.assertEqual(ad['coupang']['products'][0]['url'],'https://link.coupang.com/a/jT7fTF2Sqq')
        proof=[p for p in (ROOT/'_posts').glob('*.md') if front(p)[0].get('affiliate') is True]
        self.assertEqual(len(proof),1)
        self.assertEqual(front(proof[0])[0]['affiliate_key'],ad['coupang']['allowed_post'])
        self.assertFalse(ad['personal_rewards']['enabled'])
        self.assertEqual(ad['personal_rewards']['program'], 'personal_coupang_cash_rewards')
        self.assertFalse(ad['personal_rewards']['products'])
        self.assertNotIn('personal_rewards', (ROOT/'_includes/affiliate.html').read_text())
        self.assertNotIn('personal_rewards', (ROOT/'_includes/affiliate.html').read_text())
        self.assertNotIn('adsbygoogle.js',(ROOT/'_layouts/default.html').read_text())
        self.assertIn('제휴 광고',(ROOT/'_includes/affiliate.html').read_text())
        self.assertIn('rel="sponsored noopener noreferrer"',(ROOT/'_includes/affiliate.html').read_text())
        self.assertIn('affiliate.review_proof_enabled == true',(ROOT/'_includes/affiliate.html').read_text())
        self.assertIn('page.affiliate == true',(ROOT/'_includes/affiliate.html').read_text())
        self.assertIn('page.affiliate_key == affiliate.allowed_post',(ROOT/'_includes/affiliate.html').read_text())
        self.assertLess((ROOT/'_layouts/post.html').read_text().index('{% include affiliate.html %}'),(ROOT/'_layouts/post.html').read_text().index('article-body'))
        self.assertIn('일정액의 수수료를 제공받습니다',(ROOT/'_includes/affiliate.html').read_text())
        template=(ROOT/'_includes/affiliate.html').read_text()
        self.assertEqual(template.count('<iframe '),1)
        self.assertIn('src="https://coupa.ng/cslbf3" width="120" height="240" frameborder="0" scrolling="no" referrerpolicy="unsafe-url"',template)
        self.assertLess(template.index('일정액의 수수료를 제공받습니다'),template.index('<iframe '))
        self.assertIn('include.placement == \'home\' and page.url == \'/\'',template)
        self.assertEqual((ROOT/'index.html').read_text().count('{% include affiliate.html placement="home" %}'),1)
if __name__=='__main__':
    unittest.main(verbosity=2)
