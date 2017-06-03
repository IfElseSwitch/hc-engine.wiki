# Variable tests

For the tests, the scope will be manually filled with the $x name bound to the value 1.

| # | variable call | error | value | error type |
|---|---------------|-------|-------|------------|
| 1 | `$x`          |  no   |   1   |            |
| 2 | `$y`          |  yes  |       |   scope    |
| 3 | `$x y`        |  no   |   1   |            |
| 4 | `x`           |  yes  |       |   syntax   |

# Call tests

For the tests, the scope must contain: 
* A call named testcall which takes no arguments and returns the string "OK";
* A call named testargs which takes one int argument and returns the given argument;
* A variable named $x bound to the value 1.
* A type named Int with a Constant reader which can read constants formed of decimal characters.
* A type named String with a Constant reader which can read constants formed by a " character, alphanumerical characters (including whitespaces), and another " character.

| # | call          | error | value | error type |
|---|---------------|-------|-------|------------|
| 0 | `testcall`    | no    | "OK"  |            |
| 1 | `testargs $x` | no    |   1   |            |
| 2 | `testwrong`   | yes   |       |  scope     |
| 3 | `testcall $x` | no    | "OK"  |            |
| 4 | `testargs`    | yes   |       |  syntax    |
| 5 | `testargs 2`  | no    |   2   |            |
| 5 |`testargs "OK"`| no    |   2   |  operation |

# Constant tests

For the tests, the scope must contain:

* A type named Int with a Constant reader which can read constants formed of decimal characters.
* A type named String with a Constant reader which can read constants formed by a " character, alphanumerical characters (including whitespaces), and another " character.

| # | constant call | error | value | error type |
|---|---------------|-------|-------|------------|
| 0 | `1`           | no    | 1     |            |
| 1 | `"the cat"`   | no    |the cat|            |
| 2 | `[wrong]`     | yes   |       | syntax     |   

# Assignation tests

For the tests, the scope must contain:

* A type named Int with a Constant reader which can read constants formed of decimal characters.
* A variable named $x bound to the value 1.

| # | assignation call | error | in scope | not in scope | error type |
|---|------------------|-------|----------|--------------|------------|
| 0 | `set $x 2`       | no    | $x=2     | $y           |            |
| 1 | `set $y 1`       | no    | $x, $y=1 | $z           |            |
| 2 | `set 2 $y`       | yes   |          |              | syntax     |