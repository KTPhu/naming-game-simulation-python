from collections import Counter
import random
import numpy as np

from simulation import count_number_of_unique_words, get_ring_neighbors

def create_random_word(length, alphabet):
    return ''.join(random.choices(alphabet, k=length)) #makes inventory of words

def create_random_word_recommendation(length, alphabet, p, current_words):
    freq = Counter(current_words) # Count frequency of each element

    elements = list(freq.keys()) # Get unique elements and corresponding weights
    weights = list (freq.values())

    word = random.choices(elements, weights=weights, k=1)[0] # randomizes words

    if np.random.uniform(0,1) >= p:
        word = create_random_word(length,alphabet) # choose word among existing words

    return word

def get_ring_neighbors(idx, N):
    return [(idx - 1) % N, (idx + 1) % N] # Make sures that the agent has two neighbors, one on the left and one on the right, in a ring topology.

def select_speaker_hearer(N, topology): 
    speaker_idx = random.randrange(N)
    if topology == "ring":
        hearer_idx = random.choice(get_ring_neighbors(speaker_idx, N))
    else:  # well-mixed
        candidates = list(range(N))
        candidates.remove(speaker_idx)
        hearer_idx = random.choice(candidates)
    return speaker_idx, hearer_idx #deteremines the hearer and the speaker pair

def naming_game_step(agents_list, length, alphabet, p, topology):#
    speaker_idx, hearer_idx = select_speaker_hearer(len(agents_list), topology)
    speaker_words = agents_list[speaker_idx]
    hearer_words = agents_list[hearer_idx]

    if len(speaker_words) == 0:
        word = create_random_word(length, alphabet)
        speaker_words.append(word)
    else:
        word = random.choice(speaker_words)

    trigger_count = 0

    if word in hearer_words:
        # Successful communication
        agents_list[speaker_idx] = [word]
        agents_list[hearer_idx] = [word]

        for number in range (len(agents_list)):
            if len(agents_list[number]) == 1:
                trigger_count += 1

    else:
        # Unsuccessful communication
        hearer_words.append(word) # outcomes of the game
    
    