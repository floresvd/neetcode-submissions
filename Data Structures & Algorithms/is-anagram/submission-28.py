#first i have to create 2 dictionaries 
# then i have to iterate through the letters from the string for each dictionary
# If the current letter is in the dic then a value of 1 gets added to the
# "definition" so it holds a count of how many times that letter is in the
# string if the letter is not in the dictionary yet it gets added with a 
# value of 1...
#once both strings are iterated through they are checked for equality. if
# equal then the statement should return true , false otherwise

class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        sdict={}
        tdict={}
        for schar in s:
            if schar in sdict:
                sdict[schar] += 1
                
            else: 
                sdict[schar] = 1
        for tchar in t:
            if tchar in tdict:
                tdict[tchar] += 1
            else: 
                tdict[tchar] = 1

        return sdict == tdict