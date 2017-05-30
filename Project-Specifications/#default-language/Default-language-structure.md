The default language in HC Engine uses the following structure :  

# Script

A script is composed of one **optional** [[input section|Default-language-structure#input-section]] followed by a succession of [[statements|Default-language-structure#statement]].

# Input section

An input section is composed of the **input keyword** (by default, "input") followed by an [[input statement|Default-language-structure#input-statement]].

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

## Section

A section can be a [[loop|Default-language-structure#loop]] or a [[if|Default-language-structure#if]].

### Loop

A loop is composed of the **loop keyword** (by default, "loop") followed by a [[iteration definition|Default-language-structure#iteration-definition]] and a [[statements|Default-language-structure#statement]].

#### Iteration definition

An iteration definition can be a [[while definition|Default-language-structure#while-definition]] or a [[each definition|Default-language-structure#each-definition]].

##### While definition

A while definition is composed of the **while keyword** (by default, "while") and an [[operation|Default-language-structure#operation]].

##### Each definition

A each definition is composed of a [[variable|Default-language-structure#variable]] followed by an **iteration keyword** (by default, "in") followed by an [[operation|Default-language-structure#operation]]

### If

A if is composed of the **if keyword** (by default, "if") followed by an [[operation|Default-language-structure#operation]] and a [[statement|Default-language-structure#statement]], and optionally followed by the **else keyword** (by default, "else") and a [[statement|Default-language-structure#statement]].

## Operation

An operation can be a [[call|Default-language-structure#call]] or a [[variable|Default-language-structure#variable]]

### Call

A call is composed of a **call name** (by default, **alphanumerical characters** representing an [[exposed call|Exposed-call]]) followed by multiple [[operations|Default-language-structure#operation]], depending on how many arguments the call is expecting.

### Variable

A variable is composed of a **$** sign immediately followed by **alphanumerical characters** (for example, $example).