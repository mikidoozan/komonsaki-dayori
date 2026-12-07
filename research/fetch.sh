#!/bin/bash
# usage: fetch.sh name url
n=$1; u=$2
curl -sL -A 'Mozilla/5.0' --max-time 60 -o "$n.raw" -w "$n %{http_code} %{content_type} %{size_download} %{url_effective}\n" "$u"
if head -c 5 "$n.raw" | grep -q '%PDF'; then pdftotext -layout "$n.raw" "$n.txt"; else
python3 - "$n" <<'P'
import re,html,sys
n=sys.argv[1]
b=open(n+'.raw','rb').read()
for enc in ('utf-8','shift_jis','euc_jp'):
    try: t=b.decode(enc);break
    except: t=b.decode('utf-8','ignore')
t=re.sub(r'<(script|style)[\s\S]*?</\1>','',t)
t=re.sub(r'<br\s*/?>|</p>|</li>|</tr>|</h\d>|</div>','\n',t)
t=re.sub(r'<[^>]+>','',t);t=html.unescape(t)
t=re.sub(r'[ \t]+',' ',t);t=re.sub(r'\n\s*\n+','\n',t)
open(n+'.txt','w').write(t)
P
fi
