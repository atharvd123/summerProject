import pyopenjtalk
import jaconv
import re

class Hiragana:
    vowels = ['a', 'i', 'u', 'e', 'o', 'ā']
    glides = ['y', 'w']
    liquids = ['r']
    nasals = ['n', 'm']
    fricatives = ['s', 'z', 'h']
    affricates = ['c', 'j']
    plosives = ['k', 'g', 'b', 'p', 't', 'd', 'q']


    def __init__(self, str):
        self.str = str
        self.orig = self.str
        self.phon = self.str
        self.makePhonetic()

    def makePhonetic(self):
        self.phon = re.sub(r'[a-zA-Z]', '', self.phon)

        kana_tokens = pyopenjtalk.g2p(self.phon, kana=True)
        combined_kana = kana_tokens.replace(" ", "")
        hiragana = jaconv.kata2hira(combined_kana)
        self.phon = ''.join([i for i in hiragana if i == 'ー' or ("あ" <= i and i <= "ん")])

    # Returns phonetic Hangeul writing of the origina line
    def phoneticize(self):
        self.str = self.phon

    # Returns the original line
    def dePhoneticize(self):
        self.str = self.orig

    def romanize(self):
        yoon = {
            'きゃ': 'kya', 'きゅ': 'kyu', 'きょ': 'kyo',
            'ぎゃ': 'gya', 'ぎゅ': 'gyu', 'ぎょ': 'gyo',
            'しゃ': 'sa', 'しゅ': 'su', 'しょ': 'so',
            'じゃ': 'ja', 'じゅ': 'ju', 'じょ': 'jo',
            'ちゃ': 'ca', 'ちゅ': 'cu', 'ちょ': 'co',
            'ぢゃ': 'ja', 'ぢゅ': 'ju', 'ぢょ': 'jo',
            'にゃ': 'nya', 'にゅ': 'nyu', 'にょ': 'nyo',
            'ひゃ': 'hya', 'ひゅ': 'hyu', 'ひょ': 'hyo',
            'びゃ': 'bya', 'びゅ': 'byu', 'びょ': 'byo',
            'ぴゃ': 'pya', 'ぴゅ': 'pyu', 'ぴょ': 'pyo',
            'みゃ': 'mya', 'みゅ': 'myu', 'みょ': 'myo',
            'りゃ': 'rya', 'りゅ': 'ryu', 'りょ': 'ryo',
        }

        kana_map = {
            'あ': 'a', 'い': 'i', 'う': 'u', 'え': 'e', 'お': 'o',
            'か': 'ka', 'き': 'ki', 'く': 'ku', 'け': 'ke', 'こ': 'ko',
            'さ': 'sa', 'し': 'si', 'す': 'su', 'せ': 'se', 'そ': 'so',
            'た': 'ta', 'ち': 'ci', 'つ': 'tsu', 'て': 'te', 'と': 'to',
            'な': 'na', 'に': 'ni', 'ぬ': 'nu', 'ね': 'ne', 'の': 'no',
            'は': 'ha', 'ひ': 'hi', 'ふ': 'hu', 'へ': 'he', 'ほ': 'ho',
            'ま': 'ma', 'み': 'mi', 'む': 'mu', 'め': 'me', 'も': 'mo',
            'や': 'ya', 'ゆ': 'yu', 'よ': 'yo',
            'ら': 'ra', 'り': 'ri', 'る': 'ru', 'れ': 're', 'ろ': 'ro',
            'わ': 'wa', 'ゐ': 'wi', 'ゑ': 'we', 'を': 'o',
            'ん': 'n',
            # Voiced / Semi-voiced
            'が': 'ga', 'ぎ': 'gi', 'ぐ': 'gu', 'げ': 'ge', 'ご': 'go',
            'ざ': 'za', 'じ': 'ji', 'ず': 'zu', 'ぜ': 'ze', 'ぞ': 'zo',
            'だ': 'da', 'ぢ': 'ji', 'づ': 'zu', 'で': 'de', 'ど': 'do',
            'ば': 'ba', 'び': 'bi', 'ぶ': 'bu', 'べ': 'be', 'ぼ': 'bo',
            'ぱ': 'pa', 'ぴ': 'pi', 'ぷ': 'pu', 'ぺ': 'pe', 'ぽ': 'po',
        }
        romaji = ""
        i = 0
        while i < len(self.str):
            # Yoon (glide)
            if i + 1 < len(self.str) and self.str[i:i+2] in yoon:
                romaji += yoon[self.str[i:i+2]]
                i += 2
            # Plain kana
            elif self.str[i] in kana_map:
                romaji += kana_map[self.str[i]]
                i += 1
            # Sokuon っ
            elif self.str[i] == 'っ':
                romaji += 'q'  # Represents the doubled consonant
                i += 1
            # Chōonpu ー doubles the previous vowel
            elif self.str[i] == 'ー':
                if romaji and romaji[-1] in 'aeiou':
                    romaji += romaji[-1]
                i += 1
            # Any other character
            else:
                i += 1

        res = ""
        for i in range(len(romaji)):
            if romaji[i] != 'q':
                res += romaji[i]
            else:
                if i == len(romaji) - 1:
                    res += 'q'
                else:
                    res += romaji[i + 1]

        self.str = res
    
    def vowelConsonantRatio(self):
        self.vowelCount = 0
        self.consCount = 0
        for char in self.str:
            if char in self.vowels:
                self.vowelCount += 1
            else:
                self.consCount += 1
        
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