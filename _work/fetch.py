import sys, urllib.request, gzip, io

def fetch(url):
    req = urllib.request.Request(url, headers={
        'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0 Safari/537.36',
        'Accept-Language': 'ru,en;q=0.9',
    })
    with urllib.request.urlopen(req, timeout=60) as r:
        data = r.read()
        if r.headers.get('Content-Encoding') == 'gzip':
            data = gzip.decompress(data)
        return data

if __name__ == '__main__':
    url = sys.argv[1]
    out = sys.argv[2]
    data = fetch(url)
    open(out, 'wb').write(data)
    print(f'OK {len(data)} bytes -> {out}')
