def reverse_words(sentence):

    s = sentence.split()
    return " ".join(s[::-1])

def count_vowels_consonants1(s):

#method 1 
    vowels = "aeiouAEIOU"
    find = {"vowels":0,"consonants":0}
    for i in s:
        alpha = i.isalpha()
        if alpha == True:
            if i in vowels:
                find["vowels"] += 1
            else:
                find["consonants"] += 1
    return find

def count_vowels_consonants2(s):
# method 2 comprehension
    vowels_Set = "aeiouAEIOU"
    vowels = sum(1 for i in s if i.isalpha() and i in vowels_Set)
    consonants = sum(1 for i in s if i.isalpha() and i not in vowels_Set)

    return {"vowels":vowels,"consonants":consonants}

def remove_duplicate_chars(s):

    s = s.replace(" ", "").lower()
    seen = set()
    my_list = []
    for i in s:
        if i not in seen:
            seen.add(i)
            my_list.append(i)
        
    return ''.join(my_list)

def most_frequent_char(s):

    s = s.replace(' ','').lower()
    my_dict = {}
    if not s:
        return None
    
    for ch in s:
        my_dict[ch] = my_dict.get(ch, 0)+1

    my_dict = max(my_dict, key=lambda i:my_dict[i])

    return my_dict

def are_anagrams(s1, s2):

    s1 = s1.replace(' ','').lower()
    s2 = s2.replace(' ','').lower()

    count1 = {}
    for i in s1:
        count1[i] = count1.get(i,0)+1

    count2 = {}
    for i in s2:
        count2[i] = count2.get(i,0)+1

    # match = False
    # if count1 == count2:
    #     match = True
    # return match
    return count1 == count2

def all_substrings(s):

    substr = []
    for i in range(len(s)):
        for j in range(i+1,len(s)+1):
            substr.append(s[i:j])

    return substr

s = "abcx"
s1 = "a gentleman"
s2 = "elegant man"
print(reverse_words(s))
print(count_vowels_consonants1(s))
print(count_vowels_consonants2(s))
print(remove_duplicate_chars(s1))
print(most_frequent_char(s1))
print(are_anagrams(s1, s2))
print(all_substrings(s))

