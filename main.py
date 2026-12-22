"""The Strangest Gift Tag Under the Christmas Tree.

Writes one short fictional Christmas gift tag to entry.txt inside
MAKEFUN_OUTPUT_DIR when that environment variable is set, otherwise
to /output when it exists, otherwise to the current directory for
local testing.
"""

import os

# Revision 2 (final): "tree" alone is clear under a Christmas tree,
# "gifts" beats "presents" for brevity, and dropping "finally"
# makes the last sentence a clean, warm punchline.
TAG = "For the tree: you've held everyone else's gifts all month. This one is yours."


def output_dir():
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        return env_dir
    if os.path.isdir("/output"):
        return "/output"
    return os.getcwd()


def main():
    tag = TAG.strip()
    assert 1 <= len(tag) <= 120, "gift tag must be 1-120 characters"
    target = os.path.join(output_dir(), "entry.txt")
    with open(target, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(tag + "\n")


if __name__ == "__main__":
    main()
