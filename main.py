"""Entry point for the Astral Age Sprint make.fun bounty.

Copies the pre-rendered keyframes sheet (keyframes.jpg) to the output
path make.fun expects and prints that path. Standard library only.
"""
import os
import shutil

out = os.path.join(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"), "entry.png")
shutil.copyfile(
    os.path.join(os.path.dirname(os.path.abspath(__file__)), "keyframes.jpg"),
    out,
)
print(out)
