# Input declaration tests

| # | input declaration  | error | identifier | Type |          Notes        |
|---|--------------------|-------|------------|------|-----------------------|
| 0 | $x is Int          |  no   | $x         | int  |                       |
| 1 | $x Int             |  yes  |            |      |                       |
| 2 | $x is              |  yes  |            |      |                       |
| 3 | is Int             |  yes  |            |      |                       |
| 4 | x is Int           |  yes  |            |      |                       |
| 5 | Int                |  yes  |            |      |                       |
| 6 | $x $y is Int       |  yes  |            |      |                       |
| 7 | $x is Int $y is Int|  no   | $x         | int  |assert $y doesn't exist|
| 8 | $x is Int $y       |  no   | $x         | int  |assert $y doesn't exist|

# List of declarations tests

| # |        input list           | error | identifiers | types |                   Notes           |
|---|-----------------------------|-------|-------------|-------|-----------------------------------|
| 0 | ( $x is Int )               |  no   |  $x         | int   |                                   |
| 1 | ( $x is Int $y is Int )     |  no   |  $x, $y     |int,int|                                   |
| 2 | ( $x is $y is Int )         |  yes  |             |       |                                   |
| 3 | ( $x $y is Int )            |  yes  |             |       |                                   |
| 4 | ( $x is Int y is Int )      |  yes  |             |       |                                   |
| 5 | ( $x is Int $y )            |  yes  |             |       |                                   |
| 6 | ( $x is Int $y is Int ) $z  |  no   |  $x, $y     |int,int| assert $z doesn't exists.         |

# Input section tests

| # |          input section           | error | identifiers | types |                   Notes           |
|---|----------------------------------|-------|-------------|-------|-----------------------------------|
| 0 | input $x is Int                  |  no   | $x          | int   |                                   |
| 1 | input ( $x is Int $y is Int )    |  no   | $x, $y      |int,int|                                   |
| 2 | input $x is Int $y is Int        |  no   | $x          | int   | assert $y doesn't exist           |
| 3 | input ( $x is Int $y is Int) $z  |  no   | $x, $y      |int,int| assert $z doesn't exist           |
| 4 | ( $x is Int  $y is Int )         |  yes  |             |       |                                   |
| 5 | $x is Int                        |  yes  |             |       |                                   |