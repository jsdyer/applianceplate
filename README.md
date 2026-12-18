# Appliance Plate

[Open Appliance Plate](https://coolcode.ca/applianceplate/)

<!-- coolcode:guide -->
Search the model printed on the label, then compare a second fridge with a similar volume and freezer layout. Change the electricity price and purchase difference to see when the cheaper model changes. Select your electricity provider to compare the models side by side under the same household bill assumptions in Tariff Bench. If A is your current fridge, send the two label ratings to Repair Receipt and enter a quote there. Swap A and B to reverse their roles and the purchase price difference.
<!-- /coolcode:guide -->

Appliance Plate reads Tariff Bench’s Canadian-market ENERGY STAR refrigeration catalogue and compares published ratings at a price you choose. A small dated sample is available if the catalogue cannot load.

The main dataset is fetched from the same site at /tariffbench/data/appliances.json. Its existing monthly collector owns retrieval. The small fallback in web/sample.json comes from that catalogue and is labelled separately. To update the sample, copy reviewed records including the two defaults in web/settings.json and their original capture metadata. Adjust the defaults and matching tolerance there. Verify both model links. No search or price inputs are stored. The share fragment carries IDs and assumptions only.

## Check and publish

Run `node --test tests/*.test.mjs`, `python3 -m unittest discover -s tests` and `python3 scripts/build.py`. Serve `dist/` locally with `python3 -m http.server -d dist`. Install the browser test requirements and Playwright Chromium, then run `python3 tests/browser_smoke.py`. Push reviewed files to main. The existing Pages workflow tests and publishes the static build. No secrets or additional scheduled collector are needed.

## Comparing household bill impact

[Try two 12.1 ft³ models](https://coolcode.ca/applianceplate/?region=sk#a=2359704&b=4005825). Choose the provider and compare both under a single household baseline. The Tariff Bench links carry just the provider region and public model numbers. The separate share link includes your assumptions. Prices stay behind during the bill comparison, so use the browser's Back button to revisit them.

The [similar-model link](https://coolcode.ca/applianceplate/?region=ns#compare=2359704) from Tariff Bench selects the exact public ID as A. B has the closest capacity within the 10% filter and the same layout. A tie favours lower annual kWh and then a stable identifier. This is a starting point for comparison. Check exact product suffixes and installation dimensions. If a model is missing from the current edition or fallback sample, choose again. Verify both linked IDs after refreshing the sample and the full catalogue.

## Repair or replacement

[Start with two fridge labels](https://coolcode.ca/applianceplate/#a=2359704&b=4005825). In the December 2026 catalogue, ENERGY STAR IDs 2359704 and 4005825 use 439 and 298 kWh/year respectively. The difference is 141 kWh/year. At 15 Canadian cents per kWh this is $21.15 per year. Check dimensions, installation, actual energy use and expected remaining life.

Use **Repair or replace?** to jump to the comparison. The [Repair Receipt example](https://coolcode.ca/repairreceipt/#a=2359704&b=4005825&oldKwh=439&newKwh=298) uses A as the existing appliance and B as its replacement. The fragment contains only public IDs and rated kWh/year. Prices, provider, rate, years, searches and user inputs stay behind. Enter an actual quote and the full replacement price on the next page. Check the label values, since someone sharing a URL can change them. A missing, identical or invalid pair has no repair link.

## Expand or customize

Set `a` and `b` in `web/settings.json` to distinct public IDs present in both the catalogue and saved sample. For instance, compare 2359704 with 4518603. Set `rate` in cents per kWh, `years` from 1 to 40 and `extra` in dollars for B minus A. A `tolerance` of 0.10 means within 10% of A’s volume. The filter label follows that setting. Keep the original date and ID strings when updating the sample. Run the checks above, including the same-model, swapped-price, fallback and invalid-input cases, before publishing. Test both destinations from the published page.
