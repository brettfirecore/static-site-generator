#!/bin/bash

set -e

# Generate the website using the local basepath.
python3 src/main.py

# Serve the generated website locally on port 8888.
cd docs && python3 -m http.server 8888

