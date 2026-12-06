########################################################
# Task A9_T7
# Developer Seyedalireza hedayati
# Date 2026-11-30
########################################################

########################################################
# Task A9_T7
# Developer Seyedalireza hedayati
# Date 2026-12-05
########################################################

import sys
import os

def showHelp():
    print("Invalid amount of arguments!")
    print("Usage: python A9_T7.py src_file dst_file")

def copyFile(PSrcFile, PDstFile):
    Proceed = True

    if os.path.exists(PDstFile):
        answer = input("Destination file exists. Overwrite(y/n)?: ")
        if answer.lower() != "y":
            Proceed = False

    if Proceed:
        try:
            with open(PSrcFile, "r") as src:
                with open(PDstFile, "w") as dst:
                    dst.write(src.read())

            print('Source file "{}"'.format(PSrcFile))
            print('Destination file "{}"'.format(PDstFile))
            print('Copying file "{}" to "{}".'.format(PSrcFile, PDstFile))

        except OSError as error:
            print("File operation failed:", error)
            sys.exit(-1)

def main():
    print("Program starting.")

    if len(sys.argv) == 3:
        SrcFile = sys.argv[1]
        DstFile = sys.argv[2]
        copyFile(SrcFile, DstFile)
    else:
        showHelp()

    print("Program ending.")

main()
