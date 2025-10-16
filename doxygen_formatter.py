#!/usr/bin/env python3
"""
Doxygen Block Comment Formatter
Formats Doxygen comments with aligned keywords and uniform line lengths.
"""

def format_doxygen_block(lines):
    """
    Format Doxygen block comments with aligned descriptions.
    
    Args:
        lines: List of strings containing Doxygen comment lines
    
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
        line = line.strip()
        if not line:
            continue
            
        if line.startswith('@'):
            parts = line.split(None, 1)
            keyword = parts[0]
            description = parts[1] if len(parts) > 1 else ""
            max_keyword_length = max(max_keyword_length, len(keyword))
            parsed_lines.append((keyword, description))
        else:
            parsed_lines.append(("", line))
    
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
    print("Each line should start with a keyword like @fn, @brief, @param, etc.")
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
