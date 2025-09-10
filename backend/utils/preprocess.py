def preprocess(text):
    # Convert text to lowercase to normalize words
    text = text.lower()
    
    # Define common stopwords to remove from tokens
    stopwords = [
        "a", "an", "the", "and", "or", "but", "if", "while", "with", "of", "at", "by", 
        "for", "on", "in", "to", "from", "up", "down", "out", "over", "under", "again", 
        "further", "then", "once", "here", "there", "when", "where", "why", "how", "all", 
        "any", "both", "each", "few", "more", "most", "other", "some", "such", "no", "nor", 
        "not", "only", "own", "same", "so", "than", "too", "very", "can", "will", "just", 
        "don", "should", "now", "is", "am", "are", "was", "were", "be", "been", "being", 
        "have", "has", "had", "do", "does", "did", "having"
    ]
    
    # Define punctuation characters to split tokens
    punctuation = [
        ".", ",", ";", ":", "!", "?", "'", '"', "(", ")", "[", "]", "{", "}", "<", ">", 
        "/", "\\", "|", "@", "#", "$", "%", "^", "&", "*", "~", "`", "+", "-", "=", "_"
    ]

    # Initialize list to store tokens and positions
    tokens = []
    current_word = ""
    positions = []  # store position of each token
    pos_counter = 0

    # Iterate through each character in the text
    for char in text:
        if char in punctuation or char.isspace():
            # If current word is not empty, add it to tokens list
            if current_word != "":
                tokens.append(current_word)
                positions.append(pos_counter)
                pos_counter += 1
                current_word = ""
        else:
            # Append character to the current word
            current_word += char

    # Add the last token if it exists
    if current_word != "":
        tokens.append(current_word)
        positions.append(pos_counter)

    # Remove stopwords from tokens
    tokens_filtered = []
    positions_filtered = []
    for i, token in enumerate(tokens):
        if token not in stopwords:
            tokens_filtered.append(token)
            positions_filtered.append(positions[i])

    # Optional: simple stemming function
    def stem(word):
        # Remove common suffixes like 'ing', 'ed', 's'
        if word.endswith("ing") or word.endswith("ed"):
            return word[:-3]
        elif word.endswith("s") and len(word) > 3:
            return word[:-1]
        else:
            return word

    # Apply stemming to filtered tokens
    tokens_stemmed = [stem(token) for token in tokens_filtered]

    # Return the processed tokens and their positions
    return tokens_stemmed, positions_filtered


text = "Python is amazing! I am learning Python coding."
tokens, positions = preprocess(text)
print(tokens)
print(positions)
