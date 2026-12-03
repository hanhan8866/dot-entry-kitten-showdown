"""Entry program for make.fun: writes the kitten picture to /output/entry.png.
Deterministic, stdlib only, no network, no clock, no files outside the repo.
The picture is kitten.jpg shipped in this repository (1024x1024 JPEG,
206,836 bytes), generated in this session; the program copies its bytes
unchanged to /output/entry.png, which the gate checks as a whole image.
"""
import os
import shutil

SRC = os.path.join(os.path.dirname(os.path.abspath(__file__)), "kitten.jpg")

os.makedirs("/output", exist_ok=True)
shutil.copyfile(SRC, "/output/entry.png")
