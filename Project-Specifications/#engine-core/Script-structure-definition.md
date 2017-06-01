The script structure definition is aan object which allows to create a syntax tree from a source reader.
A syntax tree is a single [[Syntax tree item|Script-structure-definition#syntax-tree-items]] which represents the script itself.

# Syntax tree items

A syntax tree item should provide the following functionalities : 
* Defines the logic for executing the syntax tree node, using a [[Source reader|Source-reader]] and an [[Execution scope|Execution-scope]].
* Defines the logic to know if a keyword indicates the node.

# Syntax tree example

For example, when interpreting this script in default language :  
`loop $i in range 2 ( if is_even $i ( print $i ) )`  
We get the following syntax tree (simplified):
* script
    * loop 
        * loop:identifier = "i"
        * loop:source 
            * call
                * call:name="range"
                * call:parameters
                    * constant
                        * value = 2
        * loop:operation
            * list
                * if 
                    * if:condition
                        * call
                            * call:name = "is_even"
                            * call:parameters
                                * dollar call
                                    * identifier = "i"
                    * if:then
                        * list
                            * call
                                * call:name = "print"
                                * call:parameters
                                    * dollar call
                                        * dollar call:identifier = "i"