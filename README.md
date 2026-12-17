# Appliance Plate

[Open Appliance Plate](https://coolcode.ca/applianceplate/)

<!-- coolcode:guide -->
Search the model printed on the label, then compare a second fridge with a similar volume and freezer layout. Change the electricity price and purchase difference to see when the cheaper model changes. Select your electricity provider to compare the models side by side under the same household bill assumptions in Tariff Bench.
<!-- /coolcode:guide -->

Appliance Plate reads Tariff Bench’s Canadian-market ENERGY STAR refrigeration catalogue and compares published ratings at a price you choose. A small dated sample is available if the catalogue cannot load.

The main dataset is fetched from the same site at /tariffbench/data/appliances.json. Its existing monthly collector owns retrieval. The small fallback in web/sample.json comes from that catalogue and is labelled separately. To update the sample, copy reviewed records including the two defaults in web/settings.json and their original capture metadata. Adjust the defaults and matching tolerance there. Verify both model links. No search or price inputs are stored. The share fragment carries IDs and assumptions only.

## Check and publish

Run `node --test tests/*.test.mjs`, `python3 -m unittest discover -s tests` and `python3 scripts/build.py`. Serve `dist/` locally with `python3 -m http.server -d dist`. Install the browser test requirements and Playwright Chromium, then run `python3 tests/browser_smoke.py`. Push reviewed files to main. The existing Pages workflow tests and publishes the static build. No secrets or additional scheduled collector are needed.

## Comparing household bill impact

[Try two 12.1 ft³ models](https://coolcode.ca/applianceplate/?region=sk#a=2359704&b=4005825). Choose the provider and compare both under a single household baseline. The Tariff Bench links carry just the provider region and public model numbers. The separate share link includes your assumptions. Prices stay behind during the bill comparison, so use the browser's Back button to revisit them.

The [similar-model link](https://coolcode.ca/applianceplate/?region=ns#compare=2359704) from Tariff Bench selects the exact public ID as A. B has the closest capacity within the 10% filter and the same layout. A tie favours lower annual kWh and then a stable identifier. This is a starting point for comparison. Check exact product suffixes and installation dimensions. If a model is missing from the current edition or fallback sample, choose again. Verify both linked IDs after refreshing the sample and the full catalogue.
