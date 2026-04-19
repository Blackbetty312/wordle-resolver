import re

# Polish
POLISH = re.compile(r'^[a-ząćęłńóśźż]+$')
pl_by_len = {n: set() for n in range(4, 12)}
with open('odm.txt', encoding='utf-8') as f:
    for line in f:
        for word in line.rstrip('\r\n').split(','):
            w = word.strip().lower()
            if POLISH.match(w) and 4 <= len(w) <= 11:
                pl_by_len[len(w)].add(w)

for n in range(4, 12):
    sorted_w = sorted(pl_by_len[n])
    joined = ','.join(f'"{w}"' for w in sorted_w)
    with open(f'words{n}_pl.js', 'w', encoding='utf-8') as f:
        f.write(f'WORDS_PL[{n}]=[{joined}];')
    print(f'PL {n} liter: {len(pl_by_len[n])} słów → words{n}_pl.js')

# English
ENGLISH = re.compile(r'^[a-z]+$')
en_by_len = {n: set() for n in range(4, 12)}
with open('words_alpha_en.txt', encoding='utf-8') as f:
    for line in f:
        w = line.strip().lower()
        if ENGLISH.match(w) and 4 <= len(w) <= 11:
            en_by_len[len(w)].add(w)

for n in range(4, 12):
    sorted_w = sorted(en_by_len[n])
    joined = ','.join(f'"{w}"' for w in sorted_w)
    with open(f'words{n}_en.js', 'w', encoding='utf-8') as f:
        f.write(f'WORDS_EN[{n}]=[{joined}];')
    print(f'EN {n} liter: {len(en_by_len[n])} słów → words{n}_en.js')
