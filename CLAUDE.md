# GG Academy website (ggacademy.edu.vn) — working rules

This folder is the toolkit for the WordPress site. Full history and page/widget IDs:
`~/.claude/projects/-Users-nhan/memory/reference_gg_website.md` — read it before changing anything.

## How the site is built
- Home page 1448 = `build_home_designB.py` (edit the script, rerun). Other 8 pages' header/style = `build_pages_designB.py`.
  Locked menu = `gg_sticky.py` (rerun BOTH builders after editing it). Về GG members = `build_members.py`.
- Never hand-edit the parts these builders generate — change the builder, or the next rebuild wipes the change.
- Other content: Elementor `_elementor_data` via `wp.py` (`import wp; wp.call(METHOD, path, body)`), then
  `DELETE /wp-json/elementor/v1/cache`. Also update post_content when the text is there too (Rank Math reads it).
- Check desktop AND phone after layout changes: `tools/snap URL w h out.png` (1440 and 390 wide).

## Safety
- Back up before every change: full REST object to `~/Documents/GG website/backups/<what>_<yyyymmdd>_before_<change>.json`,
  builder copies as `<builder>_<yyyymmdd>_before_<change>.py`.
- Never delete pages, posts, media, plugins, forms or users; never change WordPress users, roles, passwords or
  application passwords; never install plugins/themes or change hosting/DNS settings.
- Never print or share passwords (Keychain only). Images of people: real photos only, never AI-edited faces.
- Style: no emoji/generic icon grids; photos with their own background get cut out (macOS Vision) and seated on a
  page-coloured shape.

## Storage (hosting is small, ~500 MB used on 30/11/2026)
- Photos: resize to max 1600 px long side, JPEG/WebP <= 200 KB, strip metadata/GPS before uploading. Linh may send
  full-size photos — shrinking is our job.
- Videos: NEVER upload to WordPress. YouTube (public or unlisted) embed only.
- Unused media cleanup 30/11/2026: 40 deleted, all 46 unused files backed up in
  ~/Documents/GG website/backups/media_unused_20261130/ (kept on site: honour photos 2437-2439, teachers 2856/2858,
  old share image 2999).

## Requests from Hoang Linh (website mod)
Website requests arrive in the Google Doc "Quản trị website"
(id 1-YtbhO_GgA4Acea1c5pp63m0XzPaGkM10V4KYsLiDaQ), watched by `doc_watch.sh` (LaunchAgent com.nhan.ggweb.docwatch).
Mr. Nhan (owner) authorised her to direct website work. Scope = this website ONLY.

- Topic Vocabulary maker: one topic = `lessons/topics/<web-name>/topic.json` + photo (copy the Food one as the template).
  `lessons/topic.py <web-name>` = check + voice + preview in lessons/preview/ (never put HTML files on the Desktop); `... publish` = put it live (only after Mr. Nhan approves).
  Look/behaviour of ALL topics = `lessons/engine/`. `lessons/publish_vocab.py` (called by topic.py) also rebuilds the tiles and MỚI badge:
  rerun it without arguments after `build_onbai.py`. `lessons/vocab_food_env/` is the old Food build, not used any more.
