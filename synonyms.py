t'''Semantic Similarity: starter code

Author: Michael Guerzhoy. Last modified: Nov. 20, 2023.
'''

import math


def norm(vec):
    '''Return the norm of a vector stored as a dictionary, as
    described in the handout for Project 3.
    '''
    sum_of_squares = 0.0
    for x in vec:
        sum_of_squares += vec[x] * vec[x]
    return math.sqrt(sum_of_squares)


def cosine_similarity(vec1, vec2): ##
    dot_product = 0
    for x in vec1:
        if x in vec2:
            dot_product += vec1[x] * vec2[x]
    return dot_product / (norm(vec1) * norm(vec2))


def build_semantic_descriptors(sentences): ## this breaks sentancescs (paragrpahs) into a sentence per wprd
    main_dictionary = {}  # the big dictionary
    for sentence in sentences:
        # Make our own list of the words in this sentence, take away repeats.
        unique = []
        for word in sentence: #On
            if word not in unique:  # only add it the first time, no duplicate words
                unique.append(word)

        for word in unique:
            if word not in main_dictionary: #0n^2 (i: 1, when ;4)
                main_dictionary[word] = {}
            for i in unique:
                if i != word:  # a word doesn't count as appearing with itself
                    if i in main_dictionary[word]:  # counted together before? add 1
                        main_dictionary[word][i] += 1
                    else:
                        main_dictionary[word][i] = 1  # first time, start at 1
    return main_dictionary


def build_semantic_descriptors_from_files(filenames):
    '''Return a dictionary of the semantic descriptors of all the words in
    the files named in the list filenames, treating the files as a single
    text.
    '''
    # 1. Read every file into one big string.
    text = ""
    for filename in filenames:
        f = open(filename, "r", encoding="latin1")
        text = text + f.read() + " "
        f.close()

    # 2. Make everything lowercase, so "Man" and "man" are the same word.
    text = text.lower()

    # 3. Make every sentence end with ".", so we only split on one thing.
    text = text.replace("!", ".")
    text = text.replace("?", ".")

    # 4. Punctuation that doesn't end a sentence just becomes a space.
    # "--" must go before "-".
    text = text.replace("--", " ")
    text = text.replace(",", " ")
    text = text.replace("-", " ")
    text = text.replace(":", " ")
    text = text.replace(";", " ")


    # 5. Split into sentences, then each sentence into words.
    sentences = []
    for i in text.split("."): # spilt setences and we using period becasue we changed everything into a period above
        words = i.split() # words spilt by the space by sentence
        if len(words) > 0:  # skip empty sentences
            sentences.append(words)
    return build_semantic_descriptors(sentences)


def most_similar_word(word, choices, semantic_descriptors, similarity_fn):
    '''Return the element of choices with the largest semantic similarity
    to word, using semantic_descriptors and similarity_fn. A similarity
    that cannot be computed counts as -1. Ties go to the smallest index.
    '''

    best_choice = choices[0]
    best_score = float('-inf') # sets best score to be negative infinity so it's smaller than any real score, for the love of the game :)

    for choice in choices:
        if word in semantic_descriptors and \
           choice in semantic_descriptors and \
           len(semantic_descriptors[word]) > 0 and \
           len(semantic_descriptors[choice]) > 0:
               score = similarity_fn(semantic_descriptors[word], semantic_descriptors[choice]) #only the heavens above know how this works
        else:
            score = -1 # can't compare e.g. "xyz"
        if score > best_score:
            best_score = score
            best_choice = choice

    return best_choice


def run_similarity_test(filename, semantic_descriptors, similarity_fn):

    '''Return the percentage (0.0 to 100.0) of questions in the file
    filename that most_similar_word answers correctly, using
    semantic_descriptors and similarity_fn.
    '''
    correct = 0
    total = 0
    f = open(filename, "r", encoding = "latin1")
    for line in f: # cause one line is one question
        parts = line.split()
        if len(parts) < 3: #why
            continue
        word = parts[0]
        answer = parts[1]
        choices = parts[2:]

        guess = most_similar_word(word, choices, semantic_descriptors, similarity_fn) # have the most similar answer to the question
        if guess == answer: # Marks the answers
            correct += 1 # adds one to the correct answer
        total += 1
    f.close()
    return correct/ total * 100