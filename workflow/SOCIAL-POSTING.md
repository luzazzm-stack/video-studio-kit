# Captions, cover and posting (Instagram Reels + TikTok) from a phone

## 1. Find the keywords from real search data
Search inside Instagram and TikTok is driven by the caption text, on-screen text and speech. Use the apps' **own autocomplete** as data:
1. Connect the phone: `python KIT/scripts/phone/phone.py find`. Wireless debugging ports change; if the paired phone refuses, run
   `phone.py scan <phone-ip>` to find its new port, then `adb connect IP:PORT`. Never restart the adb server.
2. Open the app's search screen; find the field centre with `phone.py SERIAL ui`.
3. `python KIT/scripts/phone/suggest.py SERIAL 300 116 tiktok.json "sourdough bread" "bakery near me" "how to bake" "easy bread" …`
   (Instagram field ≈ 320,99). Use 12–16 seeds: core topic, company/agency, planning, cost/budget, best/beginner/solo, the top products.
4. Keep phrases that appear in **both** apps. Note that suggestions lean to the phone's country.

## 2. Write the captions (show the user, wait for OK)
- First line = the top phrase ("Sourdough bread: bake your first loaf this weekend.").
- Then 2–3 short lines with the other phrases worded naturally, the key facts, and the CTA + URL ("link in bio").
- Exactly 5 hashtags (Instagram's limit): the topic, the company type, the top product, a second product, the place/travel tag.
- TikTok: a shorter single paragraph, same keywords, "Link in bio", 5 hashtags.
- ASCII only for phone typing (use "-" instead of "·", no emoji). Optional Instagram alt text describing the video with the keywords.

## 3. Cover
Design 3-4 fresh options from the video's own look (see WORKFLOW step 13). The user picks one; it is used for both apps.

## 4. Post from the phone (ADB)
```
python phone.py SERIAL push final.mp4 /sdcard/DCIM/Camera/<name>.mp4     # also pushes into the gallery index
python phone.py SERIAL push cover.jpg /sdcard/DCIM/Camera/<name>_cover.jpg
```
Pickers sort by date, so pushed files (touched) appear first in Recents.
- **Instagram:** + → REEL → pick the video → Next → Next → "Edit cover" → "Add from camera roll" → the cover → Done → tap the caption,
  `python type_text.py SERIAL caption.txt` → read it back with `phone.py SERIAL ui` → location (e.g. "Lisbon, Portugal") → Share.
  Wait until "Sharing to Reels…" disappears, then open the profile and confirm.
- **TikTok:** Create → gallery thumbnail (bottom-left) → select the video (watch "Select multiple") → Next → Edit cover (the
  uploaded cover image can be chosen) → Save → description: type the caption, then the hashtags → Content disclosure → "Disclose
  commercial content" → **Your brand** (label "Promotional content") → Save → Continue → Post. Confirm on the profile.
- The phone keyboard may auto-capitalise words while typing (e.g. "Sourdough Bread"). Search ignores case; mention it to the user.

Only post after the user has OK'd the video, the cover and both captions. Report what was posted, where, and anything odd.
