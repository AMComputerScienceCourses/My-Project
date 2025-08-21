"""Main application entry point.

This script imports and runs the Flask application from the core package.
"""

from core import createapp

# Create the Flask application instance
app = createapp()
