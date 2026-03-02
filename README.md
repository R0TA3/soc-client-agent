# SOC Client Agent

Lightweight Python-based SOC monitoring agent.

## Features
- CPU, RAM, Disk monitoring
- Process count tracking
- Host & IP detection
- Automatic startup using systemd
- Real-time reporting to SOC server

## Tech Stack
- Python
- psutil
- requests
- systemd

## Architecture
Client Agent → SOC Server → Web Dashboard

## Usage
```bash
python3 client.py
