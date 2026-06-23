from Korean.koreanReader import *
from MangolMir.mangolReader import *
from Japanese.japaneseReader import *
from plotter import *

def clearOutput():
    with open("Data/output.txt", "w") as file:
        pass

def runLanguage(data, name):
    res = data
    with open("Data/output.txt", "a") as file:
        file.write(name + "\n")
        for i in range(4):
            file.write(' '.join([str(j) for j in res[i]]) + '\n')
    file.close()

def getData(clearData=True, Japanese=True, Korean=True, MangolMir=True, printData=False):
    if clearData:
        clearOutput()
    if Japanese:
        runLanguage(japaneseFiles(printData), 'Japanese')
    if Korean:
        runLanguage(koreanFiles(printData), 'Korean')
    if MangolMir:
        runLanguage(mangolFiles(printData), 'Mangol Mir')

def readData():
    japanese = ([0], [0], [0], [0])
    korean = ([0], [0], [0], [0])
    mangolMir = ([0], [0], [0], [0])

    with open("Data/output.txt", "r") as file:
        lines = [line.strip() for line in file.readlines()]
        for i in range(0, len(lines), 5):
            vcr = [float(num) for num in lines[i + 1].split(' ')]
            ccr = [float(num) for num in lines[i + 2].split(' ')]
            os = [float(num) for num in lines[i + 3].split(' ')]
            cs = [float(num) for num in lines[i + 4].split(' ')]
            if lines[i] == 'Japanese':
                japanese = (vcr, ccr, os, cs)
            if lines[i] == 'Korean':
                korean = (vcr, ccr, os, cs)
            if lines[i] == 'Mangol Mir':
                mangolMir = (vcr, ccr, os, cs)
    
    file.close()
    return japanese, korean, mangolMir

if __name__ == '__main__':
    
    getData(printData=True)

    data = readData()
    japanese = data[0]
    korean = data[1]
    mangolMir = data[2]

    metrics = ['Vowel to Consonant Ratio', 'Consonant Cluster to Consonant Ratio', 'Overall Sonorancy', 'Consonant Sonorancy']

    for metric in range(4):
        jap = japanese[metric]
        kor = korean[metric]
        mir = mangolMir[metric]
        name = metrics[metric]

        if metric == 0:
            dataPlotter(name, max(2, max(jap), max(kor), max(mir)), 0.1, jap, kor, mir)
        if metric == 1:
            dataPlotter(name, 1, 0.05, jap, kor, mir)
        if metric == 2:
            dataPlotter(name, 6, 0.2, jap, kor, mir)
        if metric == 3:
            dataPlotter(name, 5, 0.2, jap, kor, mir)