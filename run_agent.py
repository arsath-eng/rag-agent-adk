import os
import sys
import shutil

print("DEBUG: Script started", flush=True)

# Patch os.symlink to be a no-op on Windows if it fails
original_symlink = os.symlink

def safe_symlink(src, dst, target_is_directory=False, *, dir_fd=None):
    try:
        original_symlink(src, dst, target_is_directory=target_is_directory, dir_fd=dir_fd)
    except OSError:
        # If symlink fails (e.g. Windows without admin), just copy or ignore
        try:
            if os.path.exists(dst):
                os.remove(dst)
            shutil.copy2(src, dst)
            print(f"Warning: symlink failed, copied file instead: {dst}", flush=True)
        except Exception as e:
            print(f"Warning: symlink failed and copy failed: {e}", flush=True)

os.symlink = safe_symlink

print("DEBUG: Patched os.symlink", flush=True)

# Import ADK CLI main
try:
    from google.adk.cli.cli_tools_click import main
    print("DEBUG: Imported main", flush=True)
except ImportError:
    # Fallback if path is different or not installed in site-packages correctly
    print("Error: Could not import google.adk.cli.cli_tools_click. Ensure google-adk is installed.", flush=True)
    sys.exit(1)

if __name__ == "__main__":
    # If no args provided, default to running rag_agent
    if len(sys.argv) == 1:
        sys.argv = ["adk", "run", "rag_agent"]
    
    print(f"Running agent with args: {sys.argv}", flush=True)
    main()
