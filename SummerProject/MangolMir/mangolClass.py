import re

class Mangol:
    vowels = ['a', 'i', 'u', 'e', 'o', 'ā']
    glides = ['y', 'w']
    liquids = ['r', 'l']
    nasals = ['n', 'm']
    fricatives = ['s', 'z', 'h', 'f', 'v']
    affricates = ['j']
    plosives = ['k', 'b', 'g']

    def __init__(self, str):
        self.str = str
        self.orig = self.str
        self.formatString()

    def formatString(self):
        self.form = self.str.lower()
        regex = re.compile('[^a-zā]')
        self.form = regex.sub('', self.form)
        string = self.form[0]
        for i in range(1, len(self.form)):
            if self.form[i] == 'h' and self.form[i - 1] not in self.vowels:
                continue
            string += self.form[i]
        self.form = string

        self.vowelCount = 0
        self.consCount = 0
        for char in self.form:
            if char in self.vowels:
                self.vowelCount += 1
            else:
                self.consCount += 1

    def format(self):
        self.str = self.form
    
    def deformat(self):
        self.str = self.orig

    def vowelConsonantRatio(self):
        if self.consCount == 0:
            return 2
        
        return self.vowelCount / self.consCount
    
    def consonantClusters(self):
        clusters = 0
        length = 0
        for letter in self.str:
            if letter not in self.vowels:
                length += 1
            else:
                if length >= 2:
                    clusters += 1
                length = 0
        if length >= 2:
            clusters += 1

        return clusters

    def clusterConsonantRatio(self):
        if self.consCount == 0:
            return 0
        
        return self.consonantClusters() / self.consCount
    
    def averageSonorancy(self):
        sonorancy = 0
        sonorancy += self.vowelCount * 6
        for letter in self.str:
            # Glides are scored 5 in the sonorancy hierarchy
            if letter in self.glides:
                sonorancy += 5
            # Liquids are scored 4 in the sonorancy hierarchy
            if letter in self.liquids:
                sonorancy += 4
            # Nasals are scored 3 in the sonorancy hierarchy
            if letter in self.nasals:
                sonorancy += 3
            # Fricatives are scored 2 in the sonorancy hierarchy
            if letter in self.fricatives:
                sonorancy += 2
            # Affricates are scored 1 in the sonorancy hierarchy
            if letter in self.affricates:
                sonorancy += 1

        if len(self.str) == 0:
            return (0, 0)

        if (len(self.str) - self.vowelCount) == 0:
            return (sonorancy / len(self.str), 0)
        
        return (sonorancy / len(self.str), (sonorancy - self.vowelCount * 6) / (len(self.str) - self.vowelCount))