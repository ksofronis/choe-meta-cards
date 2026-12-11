"""Build feed/supplementary.csv (id,image_link) for the CHOE Meta catalog.
Includes the first N ids of the rollout order (supp_count.txt) whose card still matches the live product
(photo and title in the WooCommerce feed equal the manifest). Changed products are left out, so Meta keeps the shop photo."""
import csv, json, re, html, urllib.request
SRC = 'https://choecandles.com/wp-content/uploads/wpwoof-feed/xml/facebook-catalog-feed.xml'
BASE = 'https://ksofronis.github.io/choe-meta-cards/'
raw = urllib.request.urlopen(urllib.request.Request(SRC, headers={'User-Agent': 'Mozilla/5.0'}), timeout=120).read().decode()
cur = {}
for b in re.findall(r'<item>.*?</item>', raw, re.S):
    g = lambda t: (re.search(rf'<g:{t}>(?:<!\[CDATA\[)?(.*?)(?:\]\]>)?</g:{t}>', b, re.S) or [None, ''])[1].strip()
    cur[g('id')] = (html.unescape(g('image_link')), html.unescape(g('title')))
man = json.load(open('manifest_items.json'))
order = [l.strip() for l in open('supp_order.txt') if l.strip()]
n = 0 if __import__('os').path.exists('PAUSE') else int(open('supp_count.txt').read().strip())
rows = [(i, BASE + man[i]['card']) for i in order[:n] if i in man and i in cur and cur[i] == (man[i]['image'], man[i]['title'])]
with open('feed/supplementary.csv', 'w', newline='') as f:
    w = csv.writer(f); w.writerow(['id', 'image_link']); w.writerows(rows)
print('supplementary rows', len(rows), 'of first', n, '| live products', len(cur))
