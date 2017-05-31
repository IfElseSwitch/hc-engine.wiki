The execution of scripts should be controllable by the developer.
As such, the execution will be handled by a Script execution object which :
* Can be prompted to execute one operation and retrieve its return value
* Allows to easily execute operations on a loop, similar to `foreach(object o in execution) ...`
* Indicates if the script is alive (the last operation has not been executed yet)

All [[Syntax tree items|Script-structure-definition#syntax-tree-items]] will create a Script execution object when applying their execution logic. 
The root syntax tree item will create the Script execution object that will be directly handled by the developer.

When prompted to execute one operation, the execution will move forward the execution of any child execution (Script execution objects created by children Syntax tree items) until the next operation.

For example, when executing this script in default language :  
`loop $i in range 2 ( if is_even $i ( print $i ) )`  
We get the following sequence of operations:

| # |Operation |Return|  
|---|----------|------|  
| 0 | range 10 |{0,1} |  
| 1 |   $i=0   | null |  
| 2 |is_even $i| true |  
| 3 | print $i | null |  
| 4 |   $i=1   | null |  
| 5 |is_even $i|false |  