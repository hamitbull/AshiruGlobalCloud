#!/bin/bash
echo "🚀 Starting Ashiru Global Cloud Backend..."
pip install -r requirements.txt
uvicorn app.main:app --host 0.0.0.0 --port 8000
