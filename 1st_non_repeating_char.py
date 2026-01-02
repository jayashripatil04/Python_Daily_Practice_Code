# Find the first non-repeating character in a string.

def find_non_repeating_char(string):

        count = {}

        for i in string:
            count[i] = count.get(i,0)+1 

        min = 1

        #iterating over dictionary items, not the original string order.
        # Even though Python 3.7+ preserves insertion order, 
        # interviewers expect you to explicitly preserve string order, not rely on dict behavior.
        # for key,value in count.items():
        #     if value == min:
        #          return key
        #          break

        #Iterate over the original string to find the first char with count = 1
        for ch in string:
            if count[ch] == 1:
                return ch
            
        return None
                    

Input= "aabb"
print(find_non_repeating_char(Input))