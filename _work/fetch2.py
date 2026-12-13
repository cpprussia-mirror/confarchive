import sys, json, re
import urllib.request, gzip

UA = 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36'

class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        return None

def fetch_raw(url, cookie=None, max_redirects=5):
    cur = url
    for _ in range(max_redirects):
        req = urllib.request.Request(cur, headers={
            'User-Agent': UA,
            'Accept-Language': 'ru,en;q=0.9',
        })
        if cookie:
            req.add_header('Cookie', cookie)
        opener = urllib.request.build_opener(NoRedirect)
        try:
            with opener.open(req, timeout=60) as r:
                data = r.read()
                if r.headers.get('Content-Encoding') == 'gzip':
                    data = gzip.decompress(data)
                return data.decode('utf-8', 'replace'), r.status, cur
        except urllib.error.HTTPError as e:
            if e.code in (301, 302, 303, 307, 308):
                loc = e.headers.get('Location')
                if not loc:
                    raise
                if loc.startswith('/'):
                    from urllib.parse import urljoin
                    loc = urljoin(cur, loc)
                cur = loc
                continue
            raise

if __name__ == '__main__':
    url, out = sys.argv[1], sys.argv[2]
    h, status, final = fetch_raw(url)
    open(out, 'w', encoding='utf-8').write(h)
    print('status', status, 'len', len(h), 'final', final)
