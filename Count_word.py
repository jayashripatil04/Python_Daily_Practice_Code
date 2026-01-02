# Count the frequency of each word in a sentence.

def count_frequency_of_word(s):

    mylist = s.lower().split()
    my_dict = {item:mylist.count(item) for item in mylist}
    return my_dict

s = "I love data and data loves me i"
word_frequency = count_frequency_of_word(s)
print("count_frequency_of_word :",word_frequency)