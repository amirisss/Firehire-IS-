# usage: python tools/localize.py <out_dir>   (app/src/main/assets for the APK, "site" for the website)
# Copies web/index.html and bundles every CDN script + Google font locally so nothing needs internet.
import re,os,sys,json,shutil,urllib.request
out=sys.argv[1] if len(sys.argv)>1 else 'app/src/main/assets'
UA='Mozilla/5.0 (Linux; Android 13) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0 Mobile Safari/537.36'
def get(u): return urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':UA}),timeout=90).read()
src=open('web/index.html',encoding='utf-8').read()
os.makedirs(out+'/libs',exist_ok=True)
for u in sorted(set(re.findall(r'src="(https://[^"]+\.js)"',src))):
    n=u.split('/')[-1];open(f'{out}/libs/{n}','wb').write(get(u));src=src.replace(u,'libs/'+n)
m=re.search(r'<link href="(https://fonts\.googleapis\.com/[^"]+)" rel="stylesheet">',src)
css=get(m.group(1)).decode()
for i,u in enumerate(sorted(set(re.findall(r'url\((https://[^)]+)\)',css)))):
    fn=f'font{i}.woff2';open(f'{out}/libs/{fn}','wb').write(get(u));css=css.replace(u,fn)
open(out+'/libs/fonts.css','w',encoding='utf-8').write(css)
src=src.replace(m.group(0),'<link href="libs/fonts.css" rel="stylesheet">')
left=re.findall(r'https://(?:cdn|fonts)[^"\')\s]+',src);assert not left,left
open(out+'/index.html','w',encoding='utf-8').write(src)
if os.path.basename(out)=='site':
    for f in ['manifest.webmanifest','icon-192.png','icon-512.png','icon-maskable-512.png','apple-touch-icon.png']:shutil.copy('web/'+f,out)
    files=['libs/'+f for f in sorted(os.listdir(out+'/libs'))]
    sw=open('web/sw.js').read().replace('/*PRE*/[]/*END*/','/*PRE*/'+json.dumps(files)+'/*END*/')
    open(out+'/sw.js','w').write(sw)
print('ok',out)
