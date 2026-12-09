# HTTP Headers Viewer

![Python](https://img.shields.io/badge/Python-3.8%2B-blue)
![License](https://img.shields.io/badge/License-MIT-green)
![Platform](https://img.shields.io/badge/Platform-Windows%20%7C%20macOS%20%7C%20Linux-lightgrey)

Display the HTTP response headers of any website — server software, content type, caching, security headers and more.

## Features

- Shows every response header, sorted alphabetically
- Filter to only the headers you care about with `--show`
- Highlights the Server header (what software the site runs)
- Works with HTTP and HTTPS, handles error pages too

## How to Run

```bash
python3 http_headers_viewer.py
```

```
python3 http_headers_viewer.py https://example.com
python3 http_headers_viewer.py https://example.com --show server,content-type
```

No installation needed — Python standard library only, no extra packages, no API keys.

## Example Output

```
Headers: https://example.com
--------------------------------------------------
  Status: 200
  Content-Type: text/html; charset=UTF-8
  Server: ExampleServer/1.0
```

## Author

**Shabd Vyas** — Junior AI Engineer

- GitHub: [github.com/shabdvyas](https://github.com/shabdvyas)
- Portfolio: [shabdvyas.in](https://shabdvyas.in)
