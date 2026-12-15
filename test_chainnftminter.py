# test_chainnftminter.py
"""
Tests for ChainNFTMinter module.
"""

import unittest
from chainnftminter import ChainNFTMinter

class TestChainNFTMinter(unittest.TestCase):
    """Test cases for ChainNFTMinter class."""
    
    def test_initialization(self):
        """Test class initialization."""
        instance = ChainNFTMinter()
        self.assertIsInstance(instance, ChainNFTMinter)
        
    def test_run_method(self):
        """Test the run method."""
        instance = ChainNFTMinter()
        self.assertTrue(instance.run())

if __name__ == "__main__":
    unittest.main()
