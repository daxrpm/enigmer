# -*- coding: utf-8 -*-

"""
enigmer_folder - Runs in all the subfolders

Usage:
    enigmer_folder.py <folder> <password>
    enigmer_folder.py -h|--help
    enigmer_folder.py --version

Options:
    -h,--help               show help.
"""

"""
Python 3
10 / 10 / 2025
@author: z_tjona

"I find that I don't understand things unless I try to program them."
-Donald E. Knuth

"Either mathematics is too big for the human mind or the human mind is more than a machine."
-Kurt Godël
"""


# ----------------------------- logging --------------------------
import logging
from sys import stdout
from datetime import datetime

logging.basicConfig(
    level=logging.INFO,
    format="[%(asctime)s][%(levelname)s] %(message)s",
    stream=stdout,
    datefmt="%m-%d %H:%M:%S",
)
logging.info(datetime.now())


# ----------------------------- #### --------------------------
from docopt import docopt
import wexpect
import os

if __name__ == "__main__":
    args = docopt(
        doc=__doc__,
        version="1",
    )
    folder = args["<folder>"]
    password = args["<password>"]

    for f in os.listdir(folder):
        f_i = os.path.join(folder, f)
        if os.path.isdir(f_i):
            print(f"Entering folder: {f_i}")
            # run enigmer in the folder
        child = wexpect.spawn(f'enigmer.exe "{f_i}"')
        child.expect("Ingrese su contraseña:")
        child.sendline(password)
        child.expect("Reingrese la misma contraseña:")
        child.sendline(password)
        print(child.read())
