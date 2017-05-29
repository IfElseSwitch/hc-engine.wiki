# Project specifications

This sections describes the various mechanisms that compose the HC Engine.
The software architecture and subsequent implementations will be based on theses specifications.
The specifications will be written as implementation of previous specifications are done.

## Common requirements

All interfaces should be extendable by developers, and all of its components replaced by other implementations.

## Sections
[[Source Reader|Source-reader]]

## Error management

Since the goal of this library is to execute user code, we should expect errors in that code. So, a strategy must be put in place to allow the developer of the application to access and manage these errors.

From the library standpoint, such errors should be handled by throwing a specialized exception.

All exceptions should contain as information : 
* Source file
* Line of code executed
* Column of the keyword executed
* Error type name
* Description of the error.

The error message enclosed in the Exception should be as such :  
`HG Engine <Error type name> in <source file> at <Line>:<Column> : <Description>`

Under normal usage, the library should not throw any other errors.

### Error types

The error types are : 
* __Syntax error__ : An error thrown during building of the syntax tree.
* __Execution error__ : An error thrown during execution of the syntax tree.
    * __Operation error__ : A call has received wrong arguments.
    * __Scope error__ : Trying to access a non-existent container.