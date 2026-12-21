import string

def count_word_frequency(text):
    clean_text = text.translate(str.maketrans('', '', string.punctuation)).lower()
    
    words = clean_text.split()
    
    frequency_map = {}
    for word in words:
        frequency_map[word] = frequency_map.get(word, 0) + 1
        
    sorted_frequencies = sorted(frequency_map.items(), key=lambda x: x[1], reverse=True)
    
    return sorted_frequencies

def main():
    user_input = input("Enter your text to analyze: ")
    
    if not user_input.strip():
        print("No text provided.")
        return
        
    results = count_word_frequency(user_input)
    
    print("\n--- Word Frequency Table ---")
    print(f"{'Word':<15} | {'Count'}")
    print("-" * 25)
    
    for word, count in results:
        print(f"{word:<15} | {count}")

if __name__ == "__main__":
    main()