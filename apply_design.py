from pathlib import Path
import re,sys
root=Path(sys.argv[1]) if len(sys.argv)>1 else Path.cwd()
html=root/'web'/'index.html'
if not html.exists():
 raise SystemExit('Run from extracted hcltech-idp folder, or pass its path as the first argument. Missing web/index.html')
s=html.read_text(encoding='utf-8')
if 'Enterprise Developer Platform' not in s or 'obsMetrics' not in s:
 raise SystemExit('This patch expects HCLTech Enterprise IDP v4.1 Fixed. File did not match expected markers.')
backup=html.with_suffix('.html.backup')
if not backup.exists():backup.write_text(s,encoding='utf-8')
# Preserve v4 navigation, dark HCLTech visual identity, dashboard widgets, and all backend features.
# Correct any missing required DOM nodes without changing the established layout.
ids=set(re.findall(r'id="([^"]+)"',s))
required={'obsMetrics':'<div class="grid" id="obsMetrics"></div>', 'executiveGauges':'<div class="grid" id="executiveGauges"></div>', 'deployedResourceList':'<div id="deployedResourceList"></div>'}
for key,fragment in required.items():
 if key not in ids:
  marker='<section id="observability" class="hidden">'
  if marker not in s:raise SystemExit('Observability section not found; no changes applied')
  s=s.replace(marker,marker+fragment,1)
  ids.add(key)
# Restore V4 brand styling without flattening or replacing the existing UI.
style='''\n/* HCLTech v4 visual consistency restoration */\n:root{color-scheme:dark}body{background:#0b1020;color:#eaf0ff}aside{background:#11172b;border-right:1px solid #283450}main{background:#0b1020}.panel,.metric,.card{background:#171f35;border:1px solid #2b3957;border-radius:14px}.primary,nav button.active{background:linear-gradient(100deg,#ed533c,#aa397c);border-color:transparent}.logo span,.accent{color:#f05b41}button:focus-visible,input:focus-visible,select:focus-visible{outline:2px solid #ff8c73;outline-offset:2px}\n'''
if 'HCLTech v4 visual consistency restoration' not in s:s=s.replace('</style>',style+'</style>',1)
html.write_text(s,encoding='utf-8')
print('Updated',html,'Backup:',backup)
