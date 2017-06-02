# If tests

For the tests, the scope must contain:
* A type named Bool that can read words *true* and *false* as their equivalent in boolean values.
* A type named Int that can read words formed of numeric characters
* A call named testcall which takes no arguments and returns the string "OK";
* A call named testargs which takes one int argument and returns the given argument;

| # | script                                 | error | exec trace | error type |
|---|----------------------------------------|-------|------------|------------|
| 0 |  `if true testcall`                    |  no   | true, "OK" |            |
| 1 |  `if false testcall`                   |  no   | false      |            |
| 2 |  `if false testcall else testargs 2`   |  no   | false, 2, 2|            |
| 3 | `if false testargs "OK" else testcall` |  no   | false, "OK"|            |
| 4 | `if testcall testargs 2`               |  yes  |            | operation  |
| 5 | `if false testargs $z else testcall`   |  no   | false, "OK"|            |
| 6 | `if false testwrong else testcall`     |  yes  |            | syntax     |

# Loop tests

For the tests, the scope must contain:
* A type named Int that can read words formed of numeric characters.
* A call named testargs which takes one int argument and returns the given argument.
* A call named range which takes one int argument and returns a list of all integers i such as 0 <= i < arg. The list is ordered from 0 to arg.
* A call named let which takes one variable name and a value, and assign the value to the name in the current scope.
* A call named add which takes two int arguments and return the sum of the arguments.
* A call named inf which takes two int arguments and returns true if the first is inferior (strict) to the second
* A variable named $x bound to the value 0.

| # | script                                             | error | exec trace                                   |error type|
|---|----------------------------------------------------|-------|----------------------------------------------|----------|
| 0 | `loop $i in range 2 testarg $i`                    | no    | 2, [0,...,1], null, true, "$i", 0, 0, null, true, "$i", 1, 1, false      |          |
| 1 | `loop while false testargs $z`                     | no    | false, false                                |          |
| 2 | `loop while inf $x 2 ( testarg $x let $x add $x 1 )`| no    | "$i", 0, 2, true, true, "$i", 0, 0, "$i", 0, 1, 1, null, "$i", 1, 2, true, true, "$i", 1, 1, "$i", 1, 1, 2, null, "$i", 2, 2, false, false|        |