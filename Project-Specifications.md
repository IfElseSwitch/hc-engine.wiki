This sections describes the various mechanisms that compose the HC Engine.
The software architecture and subsequent implementations will be based on theses specifications.
The specifications will be written as implementation of previous specifications are done.

# Common requirements

All interfaces should be extendable by developers, and all of its components replaced by other implementations.

# Engine Core

These are the mecanisms that are integral to the HC Engine.
They describe the overall strategy of reading and executing user code.

* [[Error management|Error-management]]
* [[Source reader|Source-reader]]
* [[Script structure definition|Script-structure-definition]]
* [[Script inner representation|Script-inner-representation]]
* [[Script execution|Script-execution]]

# Default Language

The HC Engine should be shipped with a default interpretable language.  
All of this language's keywords can be changed without changing the behaviour of the keyword.
Also, all language functionnality can be replaced by other implementations, or the language replaced entirely.

* [[Default language structure|Default-language-structure]]
* [[Optionnal language features|Optionnal-language-features]]