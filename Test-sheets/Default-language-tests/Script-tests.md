For the tests, the scope must contain:
* A type named Int that can read words formed of numeric characters.
* A call named testargs which takes one int argument and returns the given argument.
* A call named testcall which takes no arguments and returns the string "OK";
* A call named inf which takes two int arguments and returns true if the first is inferior (strict) to the second

During the tests, the following script will be executed with various arguments::

    input ( 
        $x is Int
    )
    if inf $x 2 (
        testcall
    )
    else (
        testargs $x
    )

| # | arguments          | error | lastValue | 
|---|--------------------|-------|-----------|
| 0 | ($x, 1)            | no    | "OK"      |
| 1 | ($x, 2)            | no    | 2         |
| 2 | ($y, 1)            | yes   |           |
| 3 | ($x, true)         | yes   |           |
| 4 | ($x, 1), ($y, true)| no    | "OK"      |