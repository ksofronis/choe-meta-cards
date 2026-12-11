# CHOE Meta catalog cards

Supplementary feed for the CHOE Candles Meta catalog. It replaces `image_link` with a D11 v2 card:
site ribbon, the candle, its name and one ink sketch per scent note. No prices.

- Cards: `cards/v1/<id>-<hash>.jpg`, 1080x1080.
- Feed: `feed/supplementary.csv` (`id,image_link`), served at https://ksofronis.github.io/choe-meta-cards/feed/supplementary.csv
- `supp_build.py` keeps a product only while its photo and title on choecandles.com still match `manifest_items.json`.
- Rollout: first N ids of `supp_order.txt`, N in `supp_count.txt`.
- Stop: create a file named `PAUSE` (feed becomes empty, Meta returns to the shop photos at the next fetch), or delete the supplementary feed in Commerce Manager.
- The workflow rebuilds the CSV hourly.
