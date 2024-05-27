# -*- coding: utf-8 -*-
__author__ = 'Tglman <tglman@tglman.com>'
import unittest
import os

os.environ['DEBUG'] = "0"
os.environ['DEBUG_VERBOSE'] = "0"

import pyorient


class OrientLinkTestCase(unittest.TestCase):
    """ Orient Link Case """

    def test_simple_parse(self):
        
        link = pyorient.OrientRecordLink("10:0")
        
        assert link.clusterID == "10" 
        assert link.recordPosition == "0" 

    def test_simple_hash(self):
        
        link = pyorient.OrientRecordLink("#10:20")
        
        assert link.clusterID == "10" 
        assert link.recordPosition == "20" 
