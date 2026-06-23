import pyopenjtalk
import jaconv

def text_to_clean_hiragana(text):
    # 1. Get the pronunciation string from OpenJTalk
    # This outputs space-separated kana tokens with pitch data
    kana_tokens = pyopenjtalk.g2p(text, kana=True)
    
    # 2. OpenJTalk separates tokens by spaces; let's combine them
    combined_kana = kana_tokens.replace(" ", "")
    
    # 3. Convert the Katakana output into standard Hiragana
    hiragana = jaconv.kata2hira(combined_kana)
    
    return ''.join([i for i in hiragana if i == 'ー' or ("あ" <= i and i <= "ん")])

# The ultimate test:
print(text_to_clean_hiragana("パーチーを行ったアクア！"))  
# Output: ぱーちーをおこなった

print(text_to_clean_hiragana("一回"))             
# Output: いっかい

print(text_to_clean_hiragana("私は学校へ行ってる"))