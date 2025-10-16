# Doxygen Block Comment Formatter

## Overview
A Python script that formats Doxygen block comments with aligned keywords and uniform line lengths.

## Purpose
This tool helps format Doxygen documentation comments by:
- Aligning descriptions based on the longest keyword
- Adding consistent spacing (keyword + 1 tab)
- Padding all lines to the same maximum length
- Creating separator lines that match the maximum length
- Handling both formatted and unformatted input

## Recent Changes
- **October 16, 2025**: Initial project creation
  - Created main formatter script with keyword parsing
  - Implemented alignment based on longest keyword + tab
  - Added uniform line padding with `*/` suffix alignment
  - Created matching separator lines with asterisks
  - Added input cleaning to handle already-formatted Doxygen blocks

## Usage
Run the script interactively:
```bash
python doxygen_formatter.py
```

Then enter Doxygen comment lines (e.g., `@fn`, `@brief`, `@param`) and press Ctrl+D when done.

## Example
Input:
```
@fn myFunction()
@brief This is a brief description
@param x The parameter x
@return Nothing
```

Output:
```
///**********************************************************/
/// @fn        myFunction()                                */
/// @brief     This is a brief description                 */
/// @param     x The parameter x                           */
/// @return    Nothing                                     */
///**********************************************************/
```

## Project Architecture
- Single Python script using standard library only
- No external dependencies required
- Interactive command-line interface
