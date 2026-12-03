# -*- coding: utf-8 -*-
"""
Cloud / Mobile Web Server Entry Point for Vastusaukhyam Consultancy
Run with: python server.py  (or uvicorn server:app --host 0.0.0.0 --port $PORT)
"""
import os
import sys
import uvicorn

base_dir = os.path.dirname(os.path.abspath(__file__))
internal_dir = os.path.join(base_dir, "Vastusaukhyam_Consultancy_PC_Software", "_internal")
if os.path.exists(internal_dir):
    sys.path.insert(0, internal_dir)
    os.chdir(internal_dir)

from crm_db import init_crm_db
from app import app

init_crm_db()

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 8088))
    uvicorn.run(app, host="0.0.0.0", port=port, ws="none", http="h11")
