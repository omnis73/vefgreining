#!/usr/bin/env python3
"""Copy the Borncut partner meeting draft into this site and adapt it.

Usage: python3 sync_partner_meeting.py DRAFT_DIR   (folder with index.html + img/)
Strips the draft-only meta tag, swaps the preview form for the live Tally embed,
keeps the Tally form on a light card, and links the footer to borncut.com.
"""
import os, re, shutil, sys
SRC = sys.argv[1]
DST = os.path.join(os.path.dirname(os.path.abspath(__file__)), "partner-meeting-2027")
EMBED = '''<div class="tally"><iframe data-tally-src="https://tally.so/embed/Kp68yk?alignLeft=1&hideTitle=1&transparentBackground=1&dynamicHeight=1" loading="lazy" width="100%" height="900" frameborder="0" marginheight="0" marginwidth="0" title="Borncut Sales Partner Meeting 2027 – Registration"></iframe></div>
<script>var d=document,w="https://tally.so/widgets/embed.js",v=function(){"undefined"!=typeof Tally?Tally.loadEmbeds():d.querySelectorAll("iframe[data-tally-src]:not([src])").forEach((function(e){e.src=e.dataset.tallySrc}))};if("undefined"!=typeof Tally)v();else if(d.querySelector('script[src="'+w+'"]')==null){var s=d.createElement("script");s.src=w,s.onload=v,s.onerror=v,d.body.appendChild(s);}</script>'''
CSS = '''/* Tally embed: its text does not follow dark mode, so keep it on a light card */
.tally{background:#fff;color-scheme:light;border:1px solid var(--line);border-radius:14px;padding:clamp(12px,2vw,24px)}
.tally iframe{display:block}
</style>'''
s = open(os.path.join(SRC, "index.html"), encoding="utf-8").read()
s = re.sub(r'<meta name="claude:search"[^>]*>\n', '', s)
if 'data-tally-src' not in s:
    s, n = re.subn(r'<form id="reg".*?</form>', lambda m: EMBED, s, flags=re.S); assert n == 1, "preview form not found"
    i = s.rfind('<script>'); j = s.find('</script>', i) + len('</script>')
    if "getElementById('reg')" in s[i:j]: s = s[:i] + s[j:]
assert s.count('</style>') == 1; s = s.replace('</style>', CSS)
s = re.sub(r'(<div class="draft"><b>Draft for review.</b>)[^<]*',
           r'\1 Photos are from the Kirimaya brochure. The registration form below is the live Tally form.', s)
s = s.replace('<footer>Borncut A/S ·', '<footer><a href="https://www.borncut.com/" style="color:inherit">Borncut A/S · borncut.com</a> ·', 1)
s = re.sub(r'(<footer>)(<img class="flogo"[^>]*>)', r'\1<a href="https://www.borncut.com/" title="borncut.com">\2</a>', s, count=1)
os.makedirs(DST, exist_ok=True)
open(os.path.join(DST, "index.html"), "w", encoding="utf-8").write(s)
shutil.rmtree(os.path.join(DST, "img"), ignore_errors=True)
shutil.copytree(os.path.join(SRC, "img"), os.path.join(DST, "img"))
print("synced", DST)
