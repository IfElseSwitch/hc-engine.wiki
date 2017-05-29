# Project specifications

This sections describes the various mechanisms that compose the HC Engine.
The software architecture and subsequent implementations will be based on theses specifications.
The specifications will be written as implementation of previous specifications are done.

## Common requirements

All interfaces should be extendable by developers, and all of its components replaced by other implementations.

## Data objects specifications

This section is empty for now.

## Business objects specifications

### Source reader

The source reader is an object bound to a source code, represented as a character string.

The source reader will *lazily* read through the source code *one keyword at a time*.  
A keyword is a word composed of consecutive non-white-space characters.

All white-spaces characters are considered the same and consecutive white-spaces are ignored. 
White-spaces only separate keywords.  
There is an exception however, in case of reading a string constant (text surrounded by " ), all characters will be considered.

At any moment, we can access the last read keyword, and make the reader read the next keyword.  
We should also be able to easily determine if the source has been completely read.  
Finally, we should be able to know which line of the source is being read, as well as the column of the last word read.

#### Foreseen limitations

With theses specifications, languages using tabulations as delimiters (i.e. Python) cannot be interpreted. 
Also, this forces to separate some symbols with white spaces, such as parentheses.
But as the goal is to create a way to offer *minimal* customization of a software's behavior to the end user, theses limitations should not hinder the library's use.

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