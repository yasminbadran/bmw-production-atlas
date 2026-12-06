"""PythonAnywhere WSGI file.

Paste the contents of this file into the web app's WSGI configuration file
(Web tab > WSGI configuration file), then change USERNAME and the folder name.
"""
import sys

PROJECT = "/home/USERNAME/BMW_Production_Dashboard"   # folder where you uploaded the project
if PROJECT not in sys.path:
    sys.path.insert(0, PROJECT)

from app import app as application  # noqa: E402  (Flask exposes the WSGI callable)
