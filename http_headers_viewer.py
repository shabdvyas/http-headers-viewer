#!/usr/bin/env python3
"""
HTTP Headers Viewer - show the response headers sent by any website.

Usage:
    python3 http_headers_viewer.py https://example.com
    python3 http_headers_viewer.py https://example.com --show server,content-type
"""
import argparse
import sys
import urllib.error
import urllib.request


def fetch_headers(url, timeout=10):
    """Return (status, headers dict, error) for a URL."""
    if not url.startswith(("http://", "https://")):
        url = "https://" + url
    try:
        request = urllib.request.Request(url, method="HEAD")
        with urllib.request.urlopen(request, timeout=timeout) as response:
            return response.status, dict(response.headers), None
    except urllib.error.HTTPError as exc:
        return exc.code, dict(exc.headers), None
    except Exception as exc:  # noqa: BLE001
        return None, {}, str(exc)


def main():
    parser = argparse.ArgumentParser(description="HTTP Headers Viewer")
    parser.add_argument("urls", nargs="*", help="URL(s) to inspect")
    parser.add_argument("--show", help="Comma-separated header names to show only, e.g. server,content-type")
    args = parser.parse_args()
    urls = args.urls or ["https://example.com"]
    wanted = None
    if args.show:
        wanted = {name.strip().lower() for name in args.show.split(",")}

    for url in urls:
        print(f"\nHeaders: {url}")
        print("-" * 50)
        status, headers, error = fetch_headers(url)
        if error:
            print(f"  Error: {error}")
            continue
        print(f"  Status: {status}")
        for name in sorted(headers):
            if wanted and name.lower() not in wanted:
                continue
            print(f"  {name}: {headers[name]}")
        server = headers.get("Server") or headers.get("server")
        if server:
            print(f"\n  Server software: {server}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
