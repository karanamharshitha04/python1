#string length
def string_length(s):
    count = 0
    for _ in s:
        count += 1
    return count
print(string_length("hello"))
#anagrams
def is_anagram(s1, s2):
    return sorted(s1) == sorted(s2)
print(is_anagram("listen", "silent"))
#non repeating character
def first_non_repeating(s):
    for i in range(len(s)):
        if s.count(s[i]) == 1:
            return s[i]
    return None
print(first_non_repeating("aabbcde"))
#reverse of each word
def reverse_words(sentence):
    return " ".join(word[::-1] for word in sentence.split())
print(reverse_words("Hello World"))  
#string contains only digits
def only_digits(s):
    for i in s:
        if i<'0'or i>'9':
            return False
    return True
print(only_digits("12345")) 
print(only_digits("12 45")) 
#even index
def even_index_chars(s):
    for i in range(0, len(s), 2):
        print(s[i], end=" ")
even_index_chars("python") 
#two strings differ
def one_char_diff(s1, s2):
    if len(s1) != len(s2):
        return False
    count = 0
    for i in range(len(s1)):
        if s1[i] != s2[i]:
            count += 1
        if count > 1:
            return False
    return count == 1
print(one_char_diff("cat", "cut")) 
print(one_char_diff("cat", "dog"))   
#most frequent character
def most_frequent_char(s):
    return max(s, key=s.count)
print(most_frequent_char("aabbbcc"))
#two strings rotation
def are_rotations(s1, s2):
    if len(s1) != len(s2):
        return False
    return s2 in (s1 + s1)
print(are_rotations("abcd", "cdab")) 
print(are_rotations("abcd", "acbd")) 
#montonic
def is_monotonic(nums):
    return nums == sorted(nums) or nums == sorted(nums, reverse=True)
print(is_monotonic([1,2,3])) 
#maximum difference
def max_difference(nums):
    return max(nums) - min(nums)
print(max_difference([7,1,5,3,6,4]))
#permutations
from itertools import permutations
def get_permutations(s):
    return ["".join(p) for p in permutations(s)]
print(get_permutations("ab"))
#longest substring
def longest_unique(s):
    max_len = 0
    for i in range(len(s)):
        seen = ""
        for j in range(i, len(s)):
            if s[j] in seen:
                break
            seen += s[j]
        max_len = max(max_len, len(seen))
    return max_len
print(longest_unique("abcabcbb"))
#longest palindrome
def longest_palindrome(s):
    res = ""
    for i in range(len(s)):
        for j in range(i, len(s)):
            temp = s[i:j+1]
            if temp == temp[::-1] and len(temp) > len(res):
                res = temp
    return res
print(longest_palindrome("babad"))
#group anagrams
def group_anagrams(words):
    result = {}
    for w in words:
        key = "".join(sorted(w))
        if key not in result:
            result[key] = []
        result[key].append(w)
    return list(result.values())
print(group_anagrams(["eat","tea","tan","ate"]))
