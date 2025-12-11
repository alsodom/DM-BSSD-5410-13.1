#from https://rosettacode.org/wiki/Markov_chain_text_generator#Procedural


import random, sys
from collections import Counter


def makerule(data, context):
    '''Make a rule dict for given data.'''
    rule = {}
    words = data  #.split(' ')
    index = context


    #for every Nth char, where N is size context +1
    for word in words[index:]:
        print("word:", word) #inspect what a word is (should be on char)
        #key will be the letters befor the current/char
        key = words[index - context:index]
        #key = '' .join(words[index-context:index])
        print("key:", key) #inspect key
        if key in rule:
            rule[key].append(word)
        else:
            rule[key] = [word]
        index += 1

    return rule





def makestring(rule, length):
    '''Use a given rule to make a string.'''
    #grab a random key from the dictionary to star the generation text
    oldwords = random.choice(list(rule.keys())).split('')  #
    string = '' .join(oldwords) + ''
    #print("oldwords:", oldwords)

    #string = oldwords #' '.join(oldwords)# + ' '

    for i in range(length):
        try:
            #key = ' '.join(oldwords)
            key = oldwords
            print("key:", key)  #inspect key
            #randomly choose a rule completion

            newword = random.choice(rule[key])
            string += newword #+ ' '

            #for word in range(len(oldwords)):
            #    oldwords[word] = oldwords[(word + 1) % len(oldwords)]
            #oldwords[-1] = newword
            oldwords = oldwords[1:] + [newword]
            #print("onw:", oldwords)


        except KeyError:
           # print("err")
            return string
    return string


if __name__ == '__main__':
    with open("alice_oz.txt", encoding='utf8') as f:
    #data = "anne banana threw a spanna at the planna"
    data = "hi hi boy bye buy buoy boy bye"
      #  data = f.read()



    #rule = makerule(data, 8)
    #print(rule)
    string = makestring(rule, 300)
    print(string)
