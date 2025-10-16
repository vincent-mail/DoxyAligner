#!/usr/bin/env python3
"""
Doxygen Block Comment Formatter
Formats Doxygen comments with aligned keywords and uniform line lengths.
"""

def clean_input_line(line):
    """
    Clean a line by removing existing formatting.
    Handles lines like: '/// @fn    myFunction()   */'
    Returns the clean content, or None if it's a separator/delimiter line.
    """
    line = line.strip()
    
    # Skip empty lines
    if not line:
        return None
    
    # Skip standalone separator/delimiter lines
    # Common patterns: /**, */, ///*****/, etc.
    separator_patterns = ['/**', '*/']
    if line in separator_patterns:
        return None
    
    # Skip lines that are all asterisks with delimiters
    if line.startswith('///') and line.endswith('*/'):
        content = line[3:-2].strip()
        if content and all(c == '*' for c in content):
            return None
    
    # Skip lines that are just asterisks or similar patterns
    if all(c in '/*' for c in line):
        return None
    
    # Remove common prefixes
    prefixes = ['///', '//', '/*', '*']
    for prefix in prefixes:
        if line.startswith(prefix):
            line = line[len(prefix):].strip()
            break
    
    # Remove common suffixes
    suffixes = ['*/', '*']
    for suffix in suffixes:
        if line.endswith(suffix):
            line = line[:-len(suffix)].strip()
            break
    
    return line if line else None


def format_doxygen_block(lines):
    """
    Format Doxygen block comments with aligned descriptions.
    
    Args:
        lines: List of strings containing Doxygen comment lines (formatted or unformatted)
    
    Returns:
        Formatted Doxygen block as a string
    """
    TAB_WIDTH = 4
    PREFIX = "/// "
    SUFFIX = " */"
    
    if not lines:
        return ""
    
    parsed_lines = []
    max_keyword_length = 0
    
    for line in lines:
        clean_line = clean_input_line(line)
        if not clean_line:
            continue
            
        if clean_line.startswith('@'):
            parts = clean_line.split(None, 1)
            keyword = parts[0]
            description = parts[1] if len(parts) > 1 else ""
            max_keyword_length = max(max_keyword_length, len(keyword))
            parsed_lines.append((keyword, description))
        else:
            parsed_lines.append(("", clean_line))
    
    alignment_pos = max_keyword_length + TAB_WIDTH
    
    formatted_content_lines = []
    for keyword, description in parsed_lines:
        if keyword:
            spaces_needed = alignment_pos - len(keyword)
            content = f"{keyword}{' ' * spaces_needed}{description}"
        else:
            content = description
        
        formatted_line = f"{PREFIX}{content}{SUFFIX}"
        formatted_content_lines.append(formatted_line)
    
    max_line_length = max(len(line) for line in formatted_content_lines) if formatted_content_lines else len(PREFIX) + len(SUFFIX)
    
    separator_asterisks = max_line_length - len("///") - len("*/")
    separator_line = f"///{('*' * separator_asterisks)}*/"
    
    result_lines = [separator_line]
    for line in formatted_content_lines:
        padding_needed = max_line_length - len(line)
        padded_line = line[:-len(SUFFIX)] + (' ' * padding_needed) + SUFFIX
        result_lines.append(padded_line)
    result_lines.append(separator_line)
    
    return '\n'.join(result_lines)


def main():
    """Main function to run the formatter interactively."""
    print("Doxygen Block Comment Formatter")
    print("=" * 50)
    print("Enter your Doxygen comment lines (one per line).")
    print("Can be formatted or unformatted - the script will clean and reformat.")
    print("Press Ctrl+D (Linux/Mac) or Ctrl+Z then Enter (Windows) when done.")
    print("=" * 50)
    print()
    
    lines = []
    try:
        while True:
            line = input()
            lines.append(line)
    except EOFError:
        pass
    
    if lines:
        print("\n" + "=" * 50)
        print("FORMATTED OUTPUT:")
        print("=" * 50)
        formatted = format_doxygen_block(lines)
        print(formatted)
        print("=" * 50)
    else:
        print("No input provided.")


if __name__ == "__main__":
    main()
