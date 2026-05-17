import argparse
import socket
import time
import sys

try:
    import websocket
except ImportError:
    print("Installing dependency: websocket-client...")
    #import os
    #os.system("pip install websocket-client")
    import subprocess, sys
    subprocess.check_call([sys.executable, "-m", "pip", "install", "websocket-client"])
    import websocket


def test_dns(host):
    print(f"[DNS] Resolving {host}...")
    try:
        ip = socket.gethostbyname(host)
        print(f"[DNS] OK -> {host} -> {ip}")
    except Exception as e:
        print(f"[DNS] FAIL -> {e}")


def test_http(host):
    import http.client

    print(f"[HTTP] Connecting to {host}...")
    try:
        conn = http.client.HTTPSConnection(host, timeout=5)
        conn.request("GET", "/")
        res = conn.getresponse()
        print(f"[HTTP] {res.status} {res.reason}")
        #conn.close()
    except Exception as e:
        print(f"[HTTP] FAIL -> {e}")
    finally:
        conn.close()


def test_websocket(url):
    print(f"[WS] Testing {url}")
    start = time.time()

    try:
        ws = websocket.create_connection(url, timeout=5)
        elapsed = time.time() - start

        print(f"[WS] ✅ Connected in {elapsed:.2f}s")

        # Send a ping (optional)
        try:
            ws.ping()
            print("[WS] Sent ping")
            ws.send("hello")
            print("[WS] Sent message")
        except Exception:
            pass

        ws.close()
        print("[WS] Connection closed cleanly")

    except websocket.WebSocketBadStatusException as e:
        print(f"[WS] ❌ Bad status: {e}")
    except Exception as e:
        elapsed = time.time() - start
        print(f"[WS] ❌ Failed after {elapsed:.2f}s")
        print(f"[WS] Error: {e}")


def main():
    parser = argparse.ArgumentParser(
        description="WS Debug Tool - Diagnose WebSocket/DNS/HTTP issues"
    )

    subparsers = parser.add_subparsers(dest="command")

    # DNS
    dns_parser = subparsers.add_parser("dns", help="Test DNS resolution")
    dns_parser.add_argument("host")

    # HTTP
    http_parser = subparsers.add_parser("http", help="Test HTTP/HTTPS")
    http_parser.add_argument("host")

    # WebSocket
    ws_parser = subparsers.add_parser("ws", help="Test WebSocket")
    ws_parser.add_argument("url")

    args = parser.parse_args()

    if args.command == "dns":
        test_dns(args.host)

    elif args.command == "http":
        test_http(args.host)

    elif args.command == "ws":
        test_websocket(args.url)

    else:
        parser.print_help()


if __name__ == "__main__":
    main()
