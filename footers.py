# -*- coding: utf-8 -*-
"""
Created on Mon May 29 20:10:37 2017

@author: Stanislas "IfElseSwitch" Mur
"""

import os
import errno
import sys
from sidebar import lastSeparator


def _make(path, current):
    try:
        os.remove(path + "\_Footer.md")
    except OSError as e:
        if e.errno != errno.ENOENT:
            raise
    shortpath = path.replace(sys.path[0], "")
    i = lastSeparator(shortpath)
    dirname = shortpath
    if i > -1:
        dirname = shortpath[i + 1:]
    if dirname == "":
        dirname = "Home"
    foot = current + "[[" + dirname.replace("-", " ") + "|" + dirname + "]]"
    with open(path + "\_Footer.md", "w") as footer:
        footer.write("__Navigation__\n")
        footer.write(foot)
    listdir = os.listdir(path)
    for f in listdir:
        if os.path.isdir(f):
            _make(f, foot + " > ")


def make():
    _make(sys.path[0], "")
