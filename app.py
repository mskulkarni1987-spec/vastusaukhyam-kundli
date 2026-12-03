# -*- coding: utf-8 -*-
"""
Vastusaukhyam Consultancy Desktop Launcher
"""
import os
import sys

internal_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "Vastusaukhyam_Consultancy_PC_Software", "_internal")
if os.path.exists(internal_dir):
    os.chdir(internal_dir)
    sys.path.insert(0, internal_dir)
    import app
else:
    import app
