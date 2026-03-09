import os
import subprocess
from pathlib import Path
from langchain_core.tools import tool

# Sandbox: Agent darf nur in diesem Ordner arbeiten
WORKSPACE = Path(__file__).resolve().parent.parent / "workspace"
WORKSPACE.mkdir(exist_ok=True)

# Gefaehrliche Commands die geblockt werden
BLOCKED_COMMANDS = ["rm -rf", "rm -r /", "rmdir", "mkfs", "dd ", ":(){", "chmod -R", "chown -R"]


def _is_safe_path(path: str) -> bool:
    """Check if path is inside the workspace."""
    resolved = Path(path).resolve()
    return str(resolved).startswith(str(WORKSPACE))


@tool
def bash_tool(command: str) -> str:
    """Run a shell command inside the workspace and return stdout + stderr."""
    # Block dangerous commands
    for blocked in BLOCKED_COMMANDS:
        if blocked in command:
            return f"BLOCKED: '{blocked}' is not allowed."

    result = subprocess.run(
        command,
        shell=True,
        capture_output=True,
        text=True,
        timeout=30,
        cwd=str(WORKSPACE),
    )
    output = ""
    if result.stdout:
        output += result.stdout
    if result.stderr:
        output += result.stderr
    return output.strip() or "(no output)"


def _to_workspace_path(path: str) -> Path:
    """Convert any path to a safe workspace path (strip absolute parts)."""
    # Strip absolute path components — only keep the filename/relative part
    p = Path(path)
    if p.is_absolute():
        p = Path(*p.parts[1:]) if len(p.parts) > 1 else Path(p.name)
    return (WORKSPACE / p).resolve()


@tool
def read_file(file_path: str) -> str:
    """Read a file from the workspace and return its content."""
    full_path = _to_workspace_path(file_path)
    if not _is_safe_path(str(full_path)):
        return f"BLOCKED: Cannot read outside workspace ({WORKSPACE})"
    with open(full_path, "r") as f:
        return f.read()


@tool
def write_file(file_path: str, content: str) -> str:
    """Write content to a file in the workspace. Creates directories if needed."""
    full_path = _to_workspace_path(file_path)
    if not _is_safe_path(str(full_path)):
        return f"BLOCKED: Cannot write outside workspace ({WORKSPACE})"
    os.makedirs(full_path.parent, exist_ok=True)
    with open(full_path, "w") as f:
        f.write(content)
    return f"File written: {full_path}"


@tool
def list_dir(directory: str = ".") -> str:
    """List files and directories in the workspace."""
    full_path = _to_workspace_path(directory)
    if not _is_safe_path(str(full_path)):
        return f"BLOCKED: Cannot list outside workspace ({WORKSPACE})"
    entries = os.listdir(full_path)
    return "\n".join(sorted(entries)) or "(empty directory)"


all_tools = [bash_tool, read_file, write_file, list_dir]
