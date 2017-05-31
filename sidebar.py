# -*- coding: utf-8 -*-
"""
Created on Mon May 29 17:56:04 2017

@author: Stanislas "IfElseSwitch" Mur
"""

import os
import errno
import sys


def lastSeparator(path):
    return max(path.rfind("/"), path.rfind("\\"))


def _resolve(filepath, filename):
    i = lastSeparator(filepath)
    if i == -1:
        return (filename, None)
    dirname = filepath[:i]
    j = lastSeparator(dirname)
    if j == -1:
        parent = dirname
    else:
        parent = dirname[j+1:]
    if parent.startswith("#"):
        parent = dirname[:j] + parent
    if (filename.startswith("#")):
        return (parent + filename, parent)
    return (filename, parent)


def resolve(filepath, filename):
    name, parent = _resolve(filepath, filename)
    displayname = filename.replace("-", " ").replace("#", "").title()
    return name, displayname, parent


def _resolveDependencies(name, displayname, files):
    dependents = [
        _resolveDependencies(cname, cdisplayname, files)
        for cname, cdisplayname, cparent in files
        if cparent == name
    ]
    return name, displayname, dependents


def resolveDependencies(files):
    return [
        _resolveDependencies(name, displayname, files)
        for name, displayname, parent in files
        if parent is None
    ]

def pageCondition(name):
    return name.endswith(".md") and not name == "_Sidebar.md" and not name == "_Footer.md" and not name == "_Header.md"

def refCondition(name):
    return name.startswith("#") and not pageCondition(name)

def buildFileTree():
    files = [
        resolve(
            os.path.join(root, name).replace(sys.path[0], "", 1)[1:],
            name.replace(".md", "", 1)
        )
        for root, dirs, files in os.walk(sys.path[0])
        for name in list(set().union(files, dirs))
        if pageCondition(name) or refCondition(name)
    ]
    return resolveDependencies(files)


def outputFile(output, name, displayname, dependents, currentdepth):
    output.write("    " * currentdepth)
    output.write("* [[")
    output.write(displayname)
    output.write("|")
    output.write(name)
    output.write("]]\n")
    for dname, ddisplayname, ddependents in dependents:
        outputFile(output, dname, ddisplayname, ddependents, currentdepth + 1)


def make():
    try:
        os.remove("_Sidebar.md")
    except OSError as e:
        if e.errno != errno.ENOENT:
            raise
    tree = buildFileTree()
    with open("_Sidebar.md", "w") as sidebar:
        sidebar.write("__Wiki Summary__\n")
        for n, dn, ds in tree:
            outputFile(sidebar, n, dn, ds, 0)
