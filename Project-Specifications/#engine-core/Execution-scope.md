The execution scope is an object managing all values that can be accessed from script.
It provides links to [[exposed types|Exposed-type]], [[exposed calls|Exposed-call]] and other values. Each link is bound to a name represented as a string.
If we are trying to access a name which isn't in the scope, a [[scope error|Error-management]] is thrown.

It also allows the creation of a sub-scope, a scope which can access the current scope and store additional data.

Finally, we should be able to know if a name exists in the scope, and the value linked to a name is of the correct type.