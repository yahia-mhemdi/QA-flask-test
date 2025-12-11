import pytest
import sys
import os

# Add parent directory to path
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from app import add


def test_add_positive_numbers():
    """Test adding two positive numbers"""
    assert add(2, 3) == 5


def test_add_negative_numbers():
    """Test adding negative numbers"""
    assert add(-2, -3) == -5


def test_add_mixed_numbers():
    """Test adding mixed positive and negative"""
    assert add(5, -3) == 2


def test_add_with_zero():
    """Test adding with zero"""
    assert add(0, 5) == 5


def test_add_large_numbers():
    """Test adding large numbers"""
    assert add(1000000, 2000000) == 3000000


def test_add_decimals():
    """Test adding floating point numbers"""
    assert add(1.5, 2.5) == 4.0
