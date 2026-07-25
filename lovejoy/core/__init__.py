"""LoveJoy Language - Core Engine

A revolutionary programming language designed to bring developers together
in genuine, meaningful ways. Every line of code is a step toward love.
"""

__version__ = "1.0.0"
__author__ = "Johnny5554"
__description__ = "In the name of love, we code."

from .engine import LoveJoyEngine
from .compiler import LoveJoyCompiler

__all__ = [
    'LoveJoyEngine',
    'LoveJoyCompiler',
]
