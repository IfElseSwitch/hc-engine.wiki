The HC Engine entry point is an Engine object that can be instantiated by the developer.

The engine object provides the following features to developers :
* Load a script from a string as a [[Script|Engine-entry-point#script-object]] object
* Allows access to and modification of the [[Script structure definition|Script-structure-definition]]

When instantiated, the engine creates a default [[Execution scope|Execution-scope]] containing all the [[exposed types|Exposed-type]] and [[exposed calls|Exposed-call]]. That default scope will be associated to each [[Script|Engine-entry-point#script-object]] loaded.

# Script object

A script object is the access provided to developers to loaded scripts.

It provides the following features :
* Access to the expected parameters map, a map binding a string key (name of the parameter) to its expected parameter type.
* Creation of the ScriptExecution when provided a parameter map, a map binding a string key (name of the parameter) to its value.

Script objects have access to the default [[Execution scope]] created by the engine, and uses a sub-scope of it for the execution.  
When starting the execution, the sub-scope is filled with the parameters given that correspond to the expected parameters.
If any of the expected parameters are missing or the given value is of a wrong type, an [[operation error|Error-management]] is thrown.

# Creation of the default scope

To facilitate developer modifications and extensions, the process to create the default scope will be done by another object, a Scope factory.
The default scope factory will try to find any [[exposed types|Exposed-type]] and [[exposed calls|Exposed-call]] it can in the developer's project and add them to the scope.