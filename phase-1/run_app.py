#!/usr/bin/env python3
"""
Temporary startup script for the Todo Console Application.
"""

import sys
import os

# Add the phase-1 directory to the Python path
phase1_dir = os.path.dirname(os.path.abspath(__file__))
if phase1_dir not in sys.path:
    sys.path.insert(0, phase1_dir)

# Now run the main application
exec(open(os.path.join(phase1_dir, 'src', 'main.py')).read())