def word_frequency(text):
    punctuation_marks = [".", ",", "!", "?", ":", ";"]
    clean_text = text.lower()
    for mark in punctuation_marks:
        clean_text = clean_text.replace(mark, "")
 
    words = clean_text.split()
 
    counts = {}
    for word in words:
        if word in counts:
            counts[word] = counts[word] + 1
        else:
            counts[word] = 1
 
    top3 = []
    counts_copy = counts.copy()
 
    for i in range(3):
        if len(counts_copy) == 0:
            break
        best_word = None
        best_count = 0
        for word in counts_copy:
            if counts_copy[word] > best_count:
                best_word = word
                best_count = counts_copy[word]
        top3.append((best_word, best_count))
        del counts_copy[best_word]
 
    print("Top 3 words:")
    for word, count in top3:
        print(f"{word} — {count} times")
 
    return top3
 
 
print()
text = """
Nepal is a beautiful country. Nepal has Mount Everest.
Everest is the highest mountain in the world. Many tourists
visit Nepal every year to see Everest and other mountains.
Nepal is known for its mountains and natural beauty.
"""
 
word_frequency(text)