# Three checks before buying traffic

These examples use invented values. Confirm macros for the specific format in your platform account. No live requests are necessary.

## Spot an unexpanded placeholder

With the MGID preset, a template can contain `widget_id={widget_id}&teaser_id={teaser_id}`. In the click log a test might show `widget_id=41&teaser_id=92`. Seeing the literal `{teaser_id}` in that log points to a substitution problem. Check the source format before changing report grouping.

## Preserve punctuation

In the Adsterra preset, the external ID placeholder is `##SUB_ID_SHORT##`. An unexpanded hash can start a URL fragment in a browser. Compare the expanded URL in the source preview before navigating. A tracking request might otherwise lose the remaining query parameters. Avoid URL builders that silently change literal tokens.

## Compare like units

For a hypothetical campaign with 30,000 impressions at $1.80 CPM and 450 visits:

- Spend is 30,000 divided by 1,000 multiplied by $1.80, or $54.
- Cost per visit is $54 divided by 450, or $0.12.
- A bid cap of $1.80 is not evidence of $1.80 spent on every visit.

Check the reporting period, billing event and currency before comparing a cost field to a source invoice. [More worked examples](https://argustrack.net/docs/traffic-sources/integrations.html)
