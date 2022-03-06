from pathlib import Path
from flowscan.scan import find_references

def test_find_references_simple():
    sample = """
import os
from sys import path
require('lodash')
use crate::foo
"""
    refs = find_references(sample)
    assert 'os' in refs and 'sys' in ' '.join(refs)
