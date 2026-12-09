# Seasonal decorations (home page 1448)

## Christmas 2026 (live since 01/12/2026)
Santa hats on the 2 Reading buttons (IELTS top-left, TOEIC top-right), small "Merry Christmas / Giáng Sinh An Lành!"
marquee under the main one, light snowfall on the page, dark Christmas-Eve header with falling snow.

REMOVE after Christmas (reverses only the Xmas bits, keeps any later edits):
    cd ~/bin/ggweb && patch -R build_home_designB.py seasonal/xmas2026.patch && python3 build_home_designB.py
If the patch no longer applies cleanly: delete the "CHRISTMAS 2026" CSS block, HAT / XMAS_MQ / SNOW_JS and
the hsky div by hand, or (if nothing else changed) copy build_home_NORMAL_before_xmas2026.py over the builder.
Reuse next year: patch build_home_designB.py seasonal/xmas2026.patch (forward).

Files: build_home_NORMAL_before_xmas2026.py (plain), build_home_XMAS2026.py (decorated), xmas2026.patch (the difference).

## Tết (to do)
User will ask for similar decor for Tết — build it the same way: separate patch in this folder.

## Christmas 2026 on the OTHER pages (06/12/2026)
Same night-sky banner + Christmas line on all pages built by build_pages_designB.py (incl. Ôn bài cũ).
REMOVE: cd ~/bin/ggweb && patch -R build_pages_designB.py seasonal/xmas2026_pages.patch && python3 build_pages_designB.py && python3 build_onbai.py
Files: build_pages_NORMAL_before_xmas2026.py, build_pages_XMAS2026.py, xmas2026_pages.patch.
