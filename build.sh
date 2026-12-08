#!/bin/bash

set -e

# Build the website for GitHub Pages.
python3 src/main.py "/static-site-generator/"
