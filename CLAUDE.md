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

## Requests from Hoang Linh (website mod)
Website requests arrive in the Google Doc "Quản trị website"
(id 1-YtbhO_GgA4Acea1c5pp63m0XzPaGkM10V4KYsLiDaQ), watched by `doc_watch.sh` (LaunchAgent com.nhan.ggweb.docwatch).
Mr. Nhan (owner) authorised her to direct website work. Scope = this website ONLY.
