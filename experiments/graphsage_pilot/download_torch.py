"""Resmi wheel'i HTTP aralıklarıyla indirir ve resmi SHA256'yı doğrular."""
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor, as_completed
import urllib.request, urllib.parse, re, html, hashlib, time
folder=Path(__file__).resolve().parent/'wheel_cache';folder.mkdir(exist_ok=True)
name='torch-2.7.1+cu128-cp311-cp311-win_amd64.whl'
index='https://download.pytorch.org/whl/cu128/torch/'
body=urllib.request.urlopen(index,timeout=30).read().decode()
links=[html.unescape(x) for x in re.findall(r'href="([^"]+)"',body)]
link=next(x for x in links if urllib.parse.unquote(urllib.parse.urlparse(x).path).endswith('/'+name))
url=urllib.parse.urljoin(index,link).split('#')[0]
expected=urllib.parse.parse_qs(urllib.parse.urlparse(link).fragment)['sha256'][0]
resp=urllib.request.urlopen(urllib.request.Request(url,headers={'Range':'bytes=0-0'}),timeout=30)
total=int(resp.headers['Content-Range'].split('/')[-1]);resp.close()
target=folder/name
with target.open('wb') as f:f.truncate(total)
chunk=16*1024*1024
def part(start):
    end=min(start+chunk,total)-1
    for attempt in range(3):
        try:
            with urllib.request.urlopen(urllib.request.Request(url,headers={'Range':f'bytes={start}-{end}'}),timeout=60) as r:
                assert r.status==206 and r.headers['Content-Range']==f'bytes {start}-{end}/{total}'
                data=r.read()
            assert len(data)==end-start+1
            with target.open('r+b') as f:f.seek(start);f.write(data)
            return len(data)
        except Exception:
            if attempt==2:raise
            time.sleep(2)
done=0
with ThreadPoolExecutor(max_workers=6) as pool:
    for f in as_completed([pool.submit(part,s) for s in range(0,total,chunk)]):
        done+=f.result()
        if done//chunk%20==0 or done==total:print(f'{done/total:.0%} indirildi',flush=True)
h=hashlib.sha256()
with target.open('rb') as f:
    for data in iter(lambda:f.read(1024*1024),b''):h.update(data)
assert h.hexdigest()==expected,'SHA256 eşleşmedi; paket kurulmayacak.'
print('SHA256 doğrulandı:',expected,flush=True)
