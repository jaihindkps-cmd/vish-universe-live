# vish-universe-live
ऐप "विश यूनिवर्स" का रोज़ ताज़ा होने वाला डेटा (`live.json`)। इसे हाथ से न बदलें।

- हर रात 12:05 बजे (IST) GitHub Actions (`Daily live.json`) इसे नए दिन के लिए अपने-आप बनाता है: आज का पर्व, आने वाले पर्व, विचार और शुभकामनाएँ।
- पर्वों की तारीखें और संदेश `scripts/festivals.json` में हैं। चंद्र-तिथि वाले पर्व (होली, दीपावली आदि) हर साल पंचांग से मिलाकर यहाँ जोड़ें — बाकी सब अपने-आप चलता है।
- हाथ से चलाना: Actions → Daily live.json → Run workflow, या `python3 scripts/make_live.py`।

© 2026 Kshiteesh Singh। सर्वाधिकार सुरक्षित।
