# Traffic source macro reference

Compare the spelling, delimiters and purpose of 199 fields across 40 traffic source presets. [Download the offline HTML](https://github.com/peter126156/traffic-source-macros/releases/latest/download/argus-macros.html) and open it in a browser, even offline. No account, build, analytics, API key or campaign URL is required.

- [Try three worked examples](examples.md)
- [Use the current tool online](https://argustrack.net/tools.html#source-macros)
- [CSV with source guide for every row](argus-source-macros.csv)
- [Machine-readable mappings](fields.json)

## What the data shows

Of 40 Argus Track presets, 30 list both an external ID and a price, six list only the ID alongside reporting dimensions, one lists only the price alongside dimensions and three list dimensions only. There are 36 external ID fields but 21 different literal ID placeholders. The remaining 163 rows cover 31 cost fields and 132 reporting dimensions.

These counts describe a snapshot of Argus Track defaults on 18 December 2026. They do not measure adoption, platform support or reliability. RichAds represents the Push preset. An omitted mapping does not imply the vendor lacks that capability.

## Check your setup

1. Choose the same ad format in the source account. Compare incoming key and source placeholder exactly, including case, brackets and punctuation.
2. For one approved test click, check that the click log contains an expanded value. Do not paste identifiers or keys into public issues.
3. Confirm the price unit. At a $3 CPM, 1,000 impressions cost $3. If they generate 30 paid visits, the effective cost is $0.10 per visit. Dividing by 1,000 alone gives the cost per impression.
4. Reconcile campaign IDs and reporting dates before attributing a difference to a tracker.

## Reproduce the counts

Run `python3 check.py` with Python 3.9 or later. The script reads only the bundled files, validates every CSV row against the JSON and prints the totals. Each JSON object contains name, slug and fields. Each field is an ordered triple of incoming key, source placeholder and role. The CSV preserves the link to the corresponding published setup guide.

## Suggested citation

Argus Track, [Traffic source macro reference](https://argustrack.net/tools.html#source-macros), 18 December 2026 snapshot. The dataset is maintained by the product team. No endorsement from the platforms listed is implied.

## Can two sources share a click ID but use different prices?

Yes. Among the 30 presets with both fields there are 435 unordered pairs. Of the 28 pairs with identical ID placeholders, 22 have different cost placeholders. For example, MGID and DaoAd both use `{click_id}` but their price fields use `{click_price}` and `{cpc}` respectively. Check the cost field independently when cloning a tracking URL.

Run `python3 check.py` to reproduce this comparison. Each pair is counted once, with case and delimiters preserved. Sources recur across pairs, so these counts cannot estimate failure rates. See the [method and source table](https://argustrack.net/guide-macro-study.html#pairs) or [Vietnamese edition](https://argustrack.net/guide-macro-study-vi.html#pairs).
