#from https://rosettacode.org/wiki/Markov_chain_text_generator#Procedural
#did some modification for HW purposes

import random, sys
from collections import Counter
import math

def countrules(rules_dict):
    stats = {} #empty stats dict
    for key in rules_dict.keys():
        #count each list of options per key
        stats[key] = Counter(rules_dict[key])
    return stats

def highest_choice(counter, temp):
    #sort counter with highest freq choice first
    opt = counter.most_common()
    #return highest freq option
    idx = math.floor((len(opt) - 1) * max(0.0, min(1.0, float(temp))))
    return opt[idx][0]

def makerule(data, context):
    '''Make a rule dict for given data.'''
    rule = {}
    words = data.split()
    index = context

    for word in words[index:]:
        key = ' '.join(words[index - context:index])
        if key in rule:
            rule[key].append(word)
        else:
            rule[key] = [word]
        index += 1

    return rule

def makestring(rule, length, temp):
    '''Use a given rule to make a string.'''
    oldwords = random.choice(list(rule.keys())).split(' ')  # random starting words
    string = ' '.join(oldwords) + ' '

    for i in range(length):
        try:
            key = ' '.join(oldwords)
            #newword = random.choice(rule[key])
            newword = highest_choice(rule[key], temp)
            string += newword + ' '
           # for word in range(len(oldwords)):
            #    oldwords[word] = oldwords[(word + 1) % len(oldwords)]
            #oldwords[-1] = newword
            oldwords = oldwords[1:] + [newword]
        except KeyError:
            return string
    return string

def readdata(path):
    with open(path, encoding='utf8') as f:
        return f.read()

def combine_texts():
    n = int(input("How many texts do you want to combine? ").strip() or "1")
    corpus_parts = []
    for i in range(n):
        p = input(f"Enter filename for text #{i+1}: ").strip()
        corpus_parts.append(readdata(p))
    return "\n\n".join(corpus_parts)

