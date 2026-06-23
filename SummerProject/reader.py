# Tabulates the data on the 4 metrics

def tabulate(lines):
    vcrs = []
    ccrs = []
    avgs = []
    avgs2 = []
    for line in lines:
        vcrs.append(line[0])
        ccrs.append(line[1])
        avgs.append(line[2][0])
        avgs2.append(line[2][1])

    return(vcrs, ccrs, (avgs, avgs2))

# Reads the lines and gets the data per line
def lineRead(line, printData):
    vcr = round(line.vowelConsonantRatio(), 3)
    ccr = round(line.clusterConsonantRatio(), 3)
    avgs = line.averageSonorancy()
    avg = round(avgs[0], 3)
    avg2 = round(avgs[1], 3)
    if printData:
        print(f"{'Vowel Consonant Ratio: ':<30}" + str(vcr))
        print(f"{'Consonant Cluster Ratio: ':<30}" + str(ccr))
        print(f"{'Sonorancy Score: ':<30}" + str(avg))
        print(f"{'Consonant Sonorancy Score: ':<30}" + str(avg2))
        print()
    return (vcr, ccr, (avg, avg2))

def readFile(fileName, processLine, printData, tabulator=tabulate, reader=lineRead):
    res = []
    # Reads lines of a file
    with open(fileName, 'r') as file:
        for line in file:
            # Strips line of whitespace
            l = line.strip()
            if len(l) != 0:
                if printData:
                    print(l)
                # Calls function to collect data
                res.append(reader(processLine(l), printData))
    return tabulator(res)