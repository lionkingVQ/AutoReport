#!/bin/bash
pkill -f "social-scheduler/server.py" 2>/dev/null
cd "$(dirname "$0")"
python3 server.py
