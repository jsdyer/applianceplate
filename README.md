# Appliance Plate

[Open Appliance Plate](https://coolcode.ca/applianceplate/)

<!-- coolcode:guide -->
Search the model printed on the label, then compare a second fridge with a similar volume and freezer layout. Change the electricity price and purchase difference to see when the cheaper model changes. Open either model in Tariff Bench for a household estimate.
<!-- /coolcode:guide -->

Appliance Plate reads Tariff Bench’s Canadian-market ENERGY STAR refrigeration catalogue and compares published ratings at a price you choose. A small dated sample is available if the catalogue cannot load.

The main dataset is fetched from the same site at /tariffbench/data/appliances.json. Its existing monthly collector owns retrieval. The small fallback in web/sample.json comes from that catalogue and is labelled separately. To update the sample, copy reviewed records including the two defaults in web/settings.json and their original capture metadata. Adjust the defaults and matching tolerance there. Verify both model links. No search or price inputs are stored. The share fragment carries IDs and assumptions only.

## Check and publish

Run `node --test tests/*.test.mjs`, `python3 -m unittest discover -s tests` and `python3 scripts/build.py`. Serve `dist/` locally with `python3 -m http.server -d dist`. Install the browser test requirements and Playwright Chromium, then run `python3 tests/browser_smoke.py`. Push reviewed files to main. The existing Pages workflow tests and publishes the static build. No secrets or additional scheduled collector are needed.
