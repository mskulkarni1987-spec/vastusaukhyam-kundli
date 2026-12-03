# -*- coding: utf-8 -*-
"""
Vastusaukhyam Consultancy - Native Desktop Application (pywebview)
"""
import os
import sys
import time
import socket
import threading
import urllib.request

# Ensure internal directory is in path
base_dir = os.path.dirname(os.path.abspath(__file__))
internal_dir = os.path.join(base_dir, "Vastusaukhyam_Consultancy_PC_Software", "_internal")
if not os.path.exists(internal_dir):
    internal_dir = os.path.join(base_dir, "_internal")
if os.path.exists(internal_dir):
    sys.path.insert(0, internal_dir)
    os.chdir(internal_dir)

from crm_db import init_crm_db
from app import app
import uvicorn
import webview

def is_server_alive(port=8088):
    try:
        req = urllib.request.urlopen(f"http://127.0.0.1:{port}/api/branding", timeout=1.5)
        return req.getcode() == 200
    except Exception:
        return False

def find_open_port(start_port=8088):
    for p in range(start_port, start_port + 50):
        try:
            with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
                s.bind(('127.0.0.1', p))
                return p
        except OSError:
            if is_server_alive(p):
                return p
            continue
    return start_port

def start_backend(port):
    if is_server_alive(port):
        print(f"Backend server is already running on port {port}.")
        return None
    
    init_crm_db()
    config = uvicorn.Config(
        app,
        host="127.0.0.1",
        port=port,
        log_level="warning",
        ws="none",
        http="h11"
    )
    server = uvicorn.Server(config)
    t = threading.Thread(target=server.run, daemon=True)
    t.start()
    
    # Wait for server to come online
    for _ in range(30):
        if is_server_alive(port):
            print(f"Backend server successfully started on port {port}.")
            break
        time.sleep(0.2)
    return server

def main():
    port = find_open_port(8088)
    server = start_backend(port)
    app_url = f"http://127.0.0.1:{port}"
    
    # Create Native Desktop Software Window (pywebview)
    window = webview.create_window(
        title="वास्तुसौख्यम् कन्सलटन्सी (Vastusaukhyam Astrology)",
        url=app_url,
        width=1380,
        height=880,
        min_size=(1024, 700),
        resizable=True,
        text_select=True,
        confirm_close=True,
        background_color="#1F1B16"
    )
    
    print("Launching native desktop window...", flush=True)
    webview.start(debug=False)
    
    if server:
        server.should_exit = True

if __name__ == "__main__":
    main()
