
import os
import sys
from pathlib import Path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from Japanese.hiraganaClass import *
from reader import *

# Processes each Hangeul line
def lineProcessor(string):
    line = Hiragana(string)
    line.phoneticize()
    line.romanize()
    return line

# Gets overall results for one text file
def japaneseResults(fileName, printData):
    res = readFile(fileName=fileName, processLine=lineProcessor, printData=printData)
    if printData:
        print(f"{'Vowel Consonant Ratios: ':<30}" + str(res[0]))
        print(f"{'Consonant Cluster Ratios: ':<30}" + str(res[1]))
        print(f"{'Sonorancy Scores: ':<30}" + str(res[2][0]))
        print(f"{'Consonant Sonorancy Scores: ':<30}" + str(res[2][1]))
        print()
    return res

# Gets results for all text files
def japaneseFiles(printData):
    dir_path = Path('./Japanese/Songs')

    all1 = []
    all2 = []
    all3 = []
    all4 = []

    for file_path in dir_path.iterdir():
        print(f"Reading: {file_path.name}\n")
        res1, res2, res3 = japaneseResults(fileName=file_path, printData=printData)    
        all1 += res1
        all2 += res2
        all3 += res3[0]
        all4 += res3[1]
    
    if printData:
        print(f"{'All Vowel Consonant Ratios: ':<30}" + str(all1))
        print(f"{'All Consonant Cluster Ratios: ':<30}" + str(all2))
        print(f"{'All Sonorancy Scores: ':<30}" + str(all3))
        print(f"{'All Consonant Sonorancy Scores: ':<30}" + str(all4))
        print()

    return (all1, all2, all3, all4)