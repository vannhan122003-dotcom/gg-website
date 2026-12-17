"""Local PRIVATE preview of the VI | EN switch: saved copies of the live pages + gg_lang.py. Nothing is uploaded."""
import os, re, sys, gg_lang
SRC = sys.argv[1]; OUT = os.path.expanduser("~/Documents/GG website/templates/VI-EN preview"); os.makedirs(OUT, exist_ok=True)
name = {i: (p.strip("/") or "index") + ".html" for i, p in gg_lang.PAGES.items()}
for i, p in gg_lang.PAGES.items():
    h = open(f"{SRC}/{i}.html").read()
    print(i, name[i], "missing:", gg_lang.missing(h))
    h = re.sub(r"<script[^>]*>(?:(?!</script>).)*?(?:googletagmanager|gtag\()(?:(?!</script>).)*?</script>", "", h, flags=re.S)
    h = re.sub(r'<script[^>]*googletagmanager[^>]*></script>', "", h)
    for j, q in sorted(gg_lang.PAGES.items(), key=lambda x: -len(x[1])):
        h = re.sub(r'href="https://ggacademy\.edu\.vn/' + re.escape(q) + r'(#[^"]*)?"', lambda m: f'href="{name[j]}{m.group(1) or ""}"', h)
    h = re.sub(r'(src|href|action)="/(?!/)', r'\1="https://ggacademy.edu.vn/', h)
    h = re.sub(r'''(src|href)=(["'])//''', r'\1=\2https://', h)   # these links do not work from a local file
    k = h.index('id="ggs"'); k = h.index("</script>", k) + 9
    stop = "<script>document.addEventListener('submit',function(e){e.preventDefault();e.stopImmediatePropagation();alert('Preview only: the form is not sent.')},true)</script>"
    h = h[:k] + gg_lang.LANG + stop + h[k:]
    open(f"{OUT}/{name[i]}", "w").write(h)
