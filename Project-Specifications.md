# Project specifications

This sections describes the various mechanisms that compose the HC Engine.
The software architecture and subsequent implementations will be based on theses specifications.
The specifications will be written as implementation of previous specifications are done.

## Data objects specifications

This section is empty for now.

## Business objects specifications

### Source reader

The source reader is an object bound to a source code, represented as a character string.

The source reader will *lazily* read through the source code *one keyword at a time*.
A keyword is a word composed of consecutive non-white-space characters.

All white-spaces characters are considered the same and consecutive white-spaces are ignored. 
White-spaces only separate keywords.
There is an exception however, in case of reading a string constant (text surrounded by " ), all characters will be considered.

At any moment, we can access the last read keyword, and make the reader read the next keyword.
We should also be able to easily determine if the source has been completely read.
Finally, we should be able to know which line of the source is being read, as well as the column of the last word read.

#### Foreseen limitations

With theses specifications, languages using tabulations as delimiters (ie Python) cannot be interpreted. 
Also, this forces to separate some symbols with white spaces, such as parentheses.
But as the goal is to create a way to offer *minimal* customization of a software's behavior to the end user, theses limitations should not hinder the library's use.