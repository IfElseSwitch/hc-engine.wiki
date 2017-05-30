The script structure definition is aan object which allows to create a syntax tree from a source reader.
A syntax tree is a single [[Syntax tree item|Script-structure-definition#syntax-tree-items]] which represents the script itself.

# Syntax tree items

A syntax tree item should provide the following functionalities : 
* They point to their children nodes.
* Defines the logic for executing the syntax tree node, using an [[Execution scope|Execution-scope]].
* Defines the logic for setting up the syntax tree from a [[Source reader|Source-reader]]
