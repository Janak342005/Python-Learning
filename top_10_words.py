try:
    with open("long-doc.txt", "r") as f:
        text = f.read()
except FileNotFoundError:
    print("File was not found")
else:
    words_appear = {}

    for word in text.split():
        word = word.lower().strip('.,!?;:"()')
        if word == "":
            continue

        if word in words_appear:
            words_appear[word] += 1
        else:
            words_appear[word] = 1

    top_ten = sorted(words_appear.items(), key=lambda pair: pair[1], reverse=True)[:10]

    for word, count in top_ten:
        print(word, count)
