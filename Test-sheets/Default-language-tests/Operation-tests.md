# Variable tests

For the tests, the scope will be manually filled with the $x name bound to the value 1.

| # | variable call | error | value | error type |
|---|---------------|-------|-------|------------|
| 1 | `$x`          |  no   |   1   |            |
| 2 | `$y`          |  yes  |       |   scope    |
| 3 | `$x y`        |  no   |   1   |            |
| 4 | `x`           |  yes  |       |   syntax   |