The default language in HC Engine uses the following structure :  

# Script

A script is composed of one **optional** [[input section|Default-language-structure#input-section]] followed by a succession of [[statements|Default-language-structure#statement]].

Execution of a script is done by iterating through the different [[statements|Default-language-structure#statement]] in order, each until completion.

The heading input section is actually interpreted during the building of the syntax tree to create the script parameters map.

# Input section

An input section is composed of the **input keyword** (by default, "input") followed by an [[input statement|Default-language-structure#input-statement]].

The input section and its children do not have any execution logic, and are only used for building the script parameters map.

## Input statement

An input statement can be an [[input declaration|Default-language-structure#input-declaration]] or a [[list of declarations|Default-language-structure#list-of-declarations]].

### Input declaration

An input declaration is composed of a [[variable|Default-language-structure#variable]] followed by the **typing keyword** (by default, "is") and a **Type name** (**Alphanumeric characters** representing the name of a [[exposed type|Exposed-type]]).

### List of declarations

A list of declarations is composed of a **list begin symbol** (by default, "(") followed by multiple [[declarations|Default-language-structure#declaration]], ending with a **list end symbol** (by default, ")").

# Statement

A statement can be a [[list of statements|Default-language-structure#list-of-statements]], a [[section|Default-language-structure#section]], or an [[operation|Default-language-structure#operation]].

## List of statements

A list of statements is composed of a **list begin symbol** (by default, "(") followed by multiple [[statements|Default-language-structure#statement]], ending with a **list end symbol** (by default, ")").

Execution of a list of statement is done by iterating though the different [[statements|Default-language-structure#statement]] in order, each until completion.

## Section

A section can be a [[loop|Default-language-structure#loop]] or a [[if|Default-language-structure#if]].

### Loop

A loop is composed of the **loop keyword** (by default, "loop") followed by a [[iteration definition|Default-language-structure#iteration-definition]] and a [[statement|Default-language-structure#statement]].

Execution of a loop is done by executing the [[iteration definition|Default-language-structure#iteration-definition]] until completion then the [[statement|Default-language-structure#statement]] in a loop until the definition calls for a break.  
The break occurs before executing the [[statement|Default-language-structure#statement]]

#### Iteration definition

An iteration definition can be a [[while definition|Default-language-structure#while-definition]] or a [[each definition|Default-language-structure#each-definition]].

Iteration definitions can call for a break in the loop (and need to to avoid infinite loops) through a visible boolean flag.

##### While definition

A while definition is composed of the **while keyword** (by default, "while") and an [[operation|Default-language-structure#operation]].

Execution of a while definition is done by executing the [[operation|Default-language-structure#operation]]. If the operation return true, the break is not called (flag set to false). If the operation returns false, the break is called (flag set to true). Otherwise an [[operation error|Error-management]] is thrown.

##### Each definition

A each definition is composed of a [[variable|Default-language-structure#variable]] followed by an **iteration keyword** (by default, "in") followed by an [[operation|Default-language-structure#operation]]

The each definition stores the list on which it iterates during the execution of the loop.

The execution of the each definition goes as follow :
1. If the stored list is null, execute the [[operation|Default-language-structure#operation]] and store the resulting list. Throws a [[operation error|Error-management]] if a list is not returned.
2. If the list is empty, call the break (flag set to true), set the list to null and stop the execution.
3. Assign the [[variable|Default-language-structure#variable]] to the first value in the list
4. Remove the value from the list

### If

A if is composed of the **if keyword** (by default, "if") followed by an [[operation|Default-language-structure#operation]] and a [[statement|Default-language-structure#statement]], and optionally followed by the **else keyword** (by default, "else") and a [[statement|Default-language-structure#statement]].

The execution of a if is done by executing the [[operation|Default-language-structure#operation]], then the result is tested :
* if the result is true, execute the then [[statement|Default-language-structure#statement]].
* if the result is false, execute the else [[statement|Default-language-structure#statement]].
* Otherwise, throw a [[operation error|Error-management]].

## Operation

An operation can be an [[assignation|Default-language-structure#assignation]], a [[call|Default-language-structure#call]], a [[variable|Default-language-structure#variable]] or a [[constant|Default-language-structure#constant]]

### Assignation

An assignation is composed of the **assignation keyword** (by default, "set") followed by a variable and an operation.

The execution of an assignation will read the variable name (not its value) then execute the operation, then set the value bound to the variable name n the scope to the last returned value of the operation.
An assignation will return a null when done.

### Call

A call is composed of a **call name** (by default, **alphanumerical characters** representing an [[exposed call|Exposed-call]]) followed by multiple [[operations|Default-language-structure#operation]], depending on how many arguments the call is expecting.

The execution of a call is done by fetching the [[exposed call|Exposed-call]] in the [[Execution scope|Execution-scope]], creating the parameters map, and finally invoking the [[exposed call|Exposed-call]] with the parameters. The return value is sent as a result.

If the [[Execution scope|Execution-scope]] does not contains a corresponding [[exposed call|Exposed-call]], a [[scope error|Error-management]] is thrown.
If any of the expected parameters are missing or of the wrong type, a [[operation error|Error-management]] is thrown.

### Variable

A variable is composed of a **$** sign immediately followed by **alphanumerical characters** (for example, $example).

The executions of a variable fetches it's value in the [[Execution scope|Execution-scope]], and sends it as a result.

If the [[Execution scope|Execution-scope]] does not contain a value for the variable, a [[scope error|Error-management]] is thrown.

### Constant

A constant is a word accepted by an exposed type as a textual representation of the type.