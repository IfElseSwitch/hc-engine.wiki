The HC Engine entry point is an Engine object that can be instantiated by the developer.

The engine object provides the following features to developers :
* Load a script from a string as a [[Script|Script]] object
* Allows access to and modification of the [[Script structure definition|Script-structure-definition]]

When instantiated, the engine creates a default [[Execution scope|Execution-scope]] containing all the [[exposed types|Exposed-type]] and [[exposed calls|Exposed-call]]. That default scope will be associated to each [[Script|Script]] loaded.