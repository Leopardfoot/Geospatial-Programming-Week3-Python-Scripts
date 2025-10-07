#Exercise 6.3
def first(word):
    return word[0]

def last(word):
    return word[-1]

def middle(word):
    return word[1:-1]

def is_palindrome(s):
    if not isinstance(s, str):
        print('Must be a string.')
        return False
    else:
        if len(s) > 1 and first(s) != last(s):
            print(s)
            return False
        elif len(s) > 1 and first(s) == last(s):
            mid = middle(s)
            # print(mid)
            '''n = True
            if len(mid) <= 1:
                n = False
                return True'''
            return is_palindrome(mid)
        else:
            return True
