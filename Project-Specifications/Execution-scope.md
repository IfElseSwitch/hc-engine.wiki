The execution scope is an object managing all values that can be accessed from script.
It provides links to [[exposed types|Exposed-type]], [[exposed calls|Exposed-call]] and other values. Each link is bound to a name represented as a string.

It also allows the creation of a sub-scope, a scope which can access the current scope and store additional data.