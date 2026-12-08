#!/usr/bin/env python3

import os, sys
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '../../build/python')))
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '../../build/python/Debug')))
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '../../build/python/Release')))

import chatlib

s = chatlib.Session()
e1 = s.enum_test1(chatlib.Session.EnumType1.ONE, chatlib.Session.EnumType2.ONE)
e2 = s.enum_test2(chatlib.Session.EnumType1.TWO, chatlib.Session.EnumType2.TWO)
s.test_enum(chatlib.Session.Color.RED)
