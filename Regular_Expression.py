import re

# The below is a function we'll be using over and over again for later

# now i am creating a function which i'll use from now on all the time
def multi_re_find(patterns, phrase):
    '''
    Takes in a list of regex patterns
    Prints a list of all matches
    '''
    for pattern in patterns:
        print('Searching the pharse using the re check: %r' % pattern)
        print(re.findall(pattern, phrase))
        print('\n')

##################
#### Repetition Syntax ####        
test_phrase = "This is a string with numnbers 12334555 and a symbol #"

test_patterns = [r'\d+', # sequence of digits
                r'\D+', # sequence of non-digits
                r'\s+', # sequence of whitespace
                r'\S+', # sequence of non-whitespace
                r'\w+', # sequence of alphanumeric characters
                r'\W+', # non-alphanumeric
                ]

multi_re_find(test_patterns, test_phrase)

######################## 