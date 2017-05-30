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
    if shortpath.startswith("."):
        return
    i = lastSeparator(shortpath)
    dirname = shortpath
    if i > -1:
        dirname = shortpath[i + 1:]
    if dirname == "":
        dirname = "Home"
    link = dirname
    if (dirname.startswith("#")):
        link = shortpath.replace("\\", "")
    foot = current + "[[" + dirname.replace("-", " ").replace("#", "").title() + "|" + link + "]]"
    with open(path + "\_Footer.md", "w") as footer:
        footer.write("__Navigation__\n")
        footer.write(foot)
    listdir = os.listdir(path)
    prefix = shortpath + "\\"
    if len(shortpath) == 0:
        prefix = ""
    for f in listdir:
        if os.path.isdir(prefix + f):
            _make(prefix + f, foot + " > ")


def make():
    _make(sys.path[0], "")
