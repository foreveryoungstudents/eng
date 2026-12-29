# Forever Young Students — offline-first
Run: open index.html directly (works offline, progress saved) OR host the folder on any static server/GitHub Pages (installable PWA, full offline cache).
Edit data in data-src/*.json, then: python3 tools/build.py (regenerates data/*.js and sw.js; bumps cache version).
Nothing loads from the internet: fonts are in assets/fonts, data is in data/*.js, scripts are classic (no fetch/modules).
Teacher report: My Mistakes -> Report (text, copy to any messenger; FY.log(...) records each answer).
My Own: ported 1:1 from the original "Английский ++" level 1 (js/vocab-app.js, css/vocab.css, js/vocab-html.js): topics, cards, TTS, pronunciation check, add/bulk import/search/favorites/export. Words: data/level-1.js; student additions live in IndexedDB and survive reloads.
Hand-edited data files: data/aliases.js (pronunciation aliases; add entries as described inside), data-src/topic-icons.json (topic -> icon, rendered as line SVG).
Notes: speech synthesis uses device voices (offline if voices are installed); speech recognition usually needs internet — keep a text fallback.
Grammar editor -> shared base: in the app "✎ Редактировать" -> "Сохранить копию правок" -> python3 tools/merge_edits.py grammar-edits.json (updates data-src/grammar.json, runs build.py) -> publish the folder -> on devices press "Сбросить мои правки на этом устройстве".
