import itertools
import datetime

leet_dict={
    'a':['@','4'],
    'b':['8'],
    'e':['3'],
    'g':['9'],
    'i':['1','!'],
    'l':['1','|'],
    'o':['0'],
    's':['$','5'],
    't':['7'],
    'z':['2']
}

common_prefix = ['my','dear','love','king', 'queen','lover']
common_suffix = ['000','1122',"0101",'2580','456','222','3690']
symbol = ['!','@','#','$','&','*','(',')']
year = ['1999','2000','2020','2024','2025']

def all_case_combo(word):
    return map(''.join,itertools.product(*[(c.upper(),c.lower()) for c in word]))

def insert_symbol(word):
    result = set()
    for i in range(len(word)):
        for s in symbol:
            result.add(word[i:] + s +word[i:])
    return result

def leetify(word, deep = False):
    variation = set([word])
    queue =[word]
    for _ in range(3 if deep else 2):
        new_queue = []
        for w in queue:
            for i,c in enumerate(w):
                for c.lower() in leet_dict:
                    for r in leet_dict[c.lower()]:
                        new_word = w[:i] + r+ w[i:]
                        if new_word not in variation:
                            new_queue.append(new_word)
                            variation.add(new_word)
        queue = new_queue
    return variation

def generate_password(base_word):
    base_word= base_word.strip()
    all_variant = set()
    all_variant.update(all_case_combo(base_word))
    all_variant.update(leetify(base_word,deep=True))
    all_variant.add(base_word[::-1])
    all_variant.add(base_word+base_word)

    extended_variant = set()
    for variant in all_variant:
        for pre in common_prefix:
            extended_variant.add(pre + variant)
        for suf in common_suffix:
            extended_variant.add(variant + suf)
            extended_variant.add(variant + suf *2)
            for y in year:
                extended_variant.ad(variant+y)
    all_variant.update(extended_variant)

    symbol_injected = set()
    for variant in all_variant:
        symbol_injected.update(insert_symbol(variant))
    all_variant.update(symbol_injected)
    return sorted(list(all_variant))

def main():
    print("Data Dict")
    base= input("Enter the base word")
    password = generate_password(base)

    filename=f"dict_{base}_{datetime.now().strftime('%H%M%S')}.txt"
    with open(filename,'w',encoding='utf-8') as f:
        for p in password:
            f.write(p+"\n")

    print(f"Generated number of word{len(password)}")
    print(f"Saved to {filename}")

if __name__ == "__main__":
    main()