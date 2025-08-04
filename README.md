# MCP Exercise Project

This project contains a Model Context Protocol (MCP) server implementation and a utility for advanced directory listing.

## Files

### `my_mcp_server.py`
A simple MCP server implementation using FastMCP that provides a "say hello" functionality.

**Features:**
- MCP server with stdio transport
- `say_hello` tool that greets users by name
- Built with FastMCP framework

**Usage:**
```bash
python my_mcp_server.py
```

The server will start and listen for MCP requests via stdio transport.

**Available Tools:**
- `say_hello(name: str)` - Returns a greeting message for the specified name

### `adv_list_dir.py`
An advanced directory listing utility that provides detailed information about directory contents.

**Features:**
- Lists files and directories with detailed metadata
- Shows file size, type (file/directory), and last modified timestamp
- Uses modern Python `pathlib` for robust file handling
- Handles error cases (directory not found, not a directory)

**Usage:**
```bash
python adv_list_dir.py
```

The script will prompt you to enter a directory path and then display detailed information about its contents.

**Output Format:**
Each entry includes:
- `name`: File or directory name
- `size`: Size in bytes
- `type`: Either "file" or "directory"
- `last_modified`: Timestamp in YYYY-MM-DD HH:MM:SS format

## Requirements

- Python 3.7+
- MCP library (for the MCP server)
  ```bash
  pip install mcp
  ```

## Installation

1. Clone or download this project
2. Install dependencies:
   ```bash
   pip install mcp
   ```
3. Run either script as needed

## Examples

### MCP Server Example
When connected to the MCP server, you can use the `say_hello` tool:
```
say_hello("Alice") → "Hello, Alice! Welcome to MCP."
```

### Directory Listing Example
```
Enter directory path: C:\Users\Documents
{'name': 'file1.txt', 'size': 1024, 'type': 'file', 'last_modified': '2025-08-04 10:30:15'}
{'name': 'subfolder', 'size': 0, 'type': 'directory', 'last_modified': '2025-08-03 14:20:00'}
```

## License

This project is for educational purposes.
