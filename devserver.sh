#!/bin/sh
. .venv/bin/activate
mesop --port "${PORT:-32123}" main.py
