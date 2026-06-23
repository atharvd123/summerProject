import g2pk

class Hangeul:
    # Three parts of a Hangeul block, onset, nucleus, and coda
    onsets = [
        'ㄱ', 'ㄲ', 'ㄴ', 'ㄷ', 'ㄸ', 'ㄹ', 'ㅁ', 'ㅂ', 'ㅃ', 'ㅅ', 
        'ㅆ', 'ㅇ', 'ㅈ', 'ㅉ', 'ㅊ', 'ㅋ', 'ㅌ', 'ㅍ', 'ㅎ'
    ]
    nuclei = [
        'ㅏ', 'ㅐ', 'ㅑ', 'ㅒ', 'ㅓ', 'ㅔ', 'ㅕ', 'ㅖ', 'ㅗ', 'ㅘ', 
        'ㅙ', 'ㅚ', 'ㅛ', 'ㅜ', 'ㅝ', 'ㅞ', 'ㅟ', 'ㅠ', 'ㅡ', 'ㅢ', 'ㅣ'
    ]
    glides = [
        'ㅑ', 'ㅒ', 'ㅕ', 'ㅖ', 'ㅛ', 'ㅠ', 'ㅘ', 'ㅙ','ㅚ', 'ㅝ', 
        'ㅞ', 'ㅟ', 'ㅢ'
    ]
    codas = [
        '', 'ㄱ', 'ㄲ', 'ㄳ', 'ㄴ', 'ㄵ', 'ㄶ', 'ㄷ', 'ㄹ', 'ㄺ', 
        'ㄻ', 'ㄼ', 'ㄽ', 'ㄾ', 'ㄿ', 'ㅀ', 'ㅁ', 'ㅂ', 'ㅄ', 'ㅅ', 
        'ㅆ', 'ㅇ', 'ㅈ', 'ㅊ', 'ㅋ', 'ㅌ', 'ㅍ', 'ㅎ'
    ]

    # 가 'ga,' first character, is 44032
    ga = 44032

    def __init__(self, str):
        self.str = str

        # Provides a phonetic Hangeul representation
        g2p = g2pk.G2p()
        self.orig = self.str
        self.phon = g2p(self.str)

    # Returns phonetic Hangeul writing of the origina line
    def phoneticize(self):
        self.str = self.phon

    # Returns the original line
    def dePhoneticize(self):
        self.str = self.orig

    # Gets onset, nucleus, and coda for each Hangeul block and puts it into an array
    def strip(self):
        self.phonemes = []

        for char in self.str:
            character = HangeulChar(char)
            if character.strip():
                o = character.onset
                n = character.nucleus
                c = character.coda

                # No onset ㅇ
                if o != 11:
                    self.phonemes.append(self.onsets[o])
                self.phonemes.append(self.nuclei[n])
                # No coda
                if c != 0:
                    self.phonemes.append(self.codas[c])

        self.vowels = len([i for i in self.phonemes if i in self.nuclei])
        self.glide = len([i for i in self.phonemes if i in self.glides])
        self.total = len(self.phonemes) + self.glide

    # Ratio of vowels to consonants in the line
    def vowelConsonantRatio(self):
        if self.total - self.vowels == 0:
            return 2
        
        return self.vowels / (self.total - self.vowels)
    # Amount of consonant clusters
    def consonantClusters(self):
        clusters = 0
        length = 0
        for phoneme in self.phonemes:
            if phoneme not in self.nuclei:
                length += 1
            else:
                if length >= 2:
                    clusters += 1
                length = 0
        if length >= 2:
            clusters += 1

        return clusters
    
    # Ratio of consonant clusters to consonants
    def clusterConsonantRatio(self):
        if self.total - self.vowels == 0:
            return 0

        return self.consonantClusters() / (self.total - self.vowels)

    # Average sonorancy level for vowels + consonants and just consonants
    def averageSonorancy(self):
        sonorancy = 0
        sonorancy += self.vowels * 6 # Vowels are scored 6 (highest) in terms of sonorancy
        sonorancy += self.glide * 5  # Glides are scored 5 in the sonorancy hierarchy
        for char in self.phonemes:
            # Liquids are scored 4 in the sonorancy hierarchy
            if char == 'ㄹ':
                sonorancy += 4 
            # Nasals are scored 3 in the sonorancy hierarchy
            if char == 'ㄴ' or char == 'ㅁ' or char == 'ㅇ':
                sonorancy += 3
            # Fricatives are scored 2 in the sonorancy hierarchy
            if char == 'ㅅ' or char == 'ㅆ' or char == 'ㅎ':
                sonorancy += 2
            # Affricates are scored 1 in the sonorancy hierarchy
            if char == 'ㅈ' or char == 'ㅉ' or char == 'ㅊ':
                sonorancy += 1

        if len(self.str) == 0:
            return (0, 0)

        if self.total - self.vowels == 0:
            return (sonorancy / self.total, 0)

        return (sonorancy / self.total, (sonorancy - self.vowels * 6) / (self.total - self.vowels))

class HangeulChar(Hangeul):
    # Strips a Hangeul block to its three parts
    def strip(self):
        # If not a Hangeul character, stop
        if not (self.ga <= ord(self.str) <= self.ga + len(self.onsets) * len(self.nuclei) * len(self.codas) - 1):
            return False
        
        # Hangeul loops from 'ga' 44032, first by coda, then by nucleus, then by onset
        idx = ord(self.str) - self.ga
        self.onset = idx // (len(self.nuclei) * len(self.codas))
        self.nucleus = (idx % (len(self.nuclei) * len(self.codas))) // len(self.codas)
        self.coda = idx % len(self.codas)
        return True
