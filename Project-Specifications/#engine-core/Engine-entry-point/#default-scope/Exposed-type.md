An exposed type is a visible **object type** marked to be usable from script.

When marking a type as exposed, we can change its name in scripts, and override the actual type exposed, in case the marking needs to apply to unreachable objects (such as default library objects).

Also, when exposing a type, we can define a function that tries to turn a string word as an instance of the type. This will be used to read constants.