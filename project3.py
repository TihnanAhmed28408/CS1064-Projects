'''
Project 3 - Reading Ease - Fall 2024  
Author: Tihnan Azfar Ahmed 906

This program analyzes a given text file, computes various readability statistics, and allows the user to find out word frequencies within the text file .

I have neither given or received unauthorized assistance on this assignment.
Signed: Tihnan Azfar Ahmed 
'''

def read_text(filename):
    ''' accepts a string parameter in the form of the file which is the input and registers the entire
     file as one single string. parameter: (text file) , returns the file in the form of a string containing all text from the file 
    '''
    with open(filename, 'r') as file:
        return file.read()

def clean_text(raw_text):
    punctuation = ",;:.!?[]()*-'\"" 
    cleaned_text = ''.join(char.lower() if char not in punctuation else '' for char in raw_text)
    return cleaned_text
    
  # function accepts raw text and removes all forms of punctuation as shown in punctuation string.function runs a conditional statement that joins all lowercase text and removes all punctuation fromtext file, parameter is the raw text from the file and returns cleaned text with no punctuation
   # accepts string representing raw text(parameter) and returns single string containing all
   # text in the file and returns a string with only text from the file 

def get_word_frequencies(word_list):
    ''' function accepts a word list and initializes empty dictionary. It then initializes
a for loop for counting each word in the list and assigns each key to the dictionary
with a corresponding value for each value. The parameter is the word list from the cleaned text and the function
returns dictionary that specifies word frequencies '''
    
    frequencies = {}
    for word in word_list:
        frequencies[word] = frequencies.get(word, 0) + 1
    return frequencies

def count_syllables(word):
    ''' the function count_syllables takes each word in the text file and converts it
to lowercase and strips all punctuation. It assigns a string of vowels and runs a
conditional loop that iterates through each charecter in the word and increments syllables variable
the function takes in parameter which is each word in text file and returns the number of syllabus which is
incremented in for loop'''
    syllables = 0
    vowels = 'aeiouy'
    word = word.lower().strip(".:;?!")
    if word[0] in vowels:
        syllables += 1
    for index in range(1, len(word)):
        if word[index] in vowels and word[index-1] not in vowels:
            syllables += 1
    if word.endswith('e'):
        syllables -= 1
    if word.endswith('le'):
        syllables += 1
    if syllables == 0:
        syllables = 1
    return syllables

# the count_all_syllabus function takes the list of words, first initializingthe variable
# total_syllables as 0 and then using a for loop to iterate over the word list
# and incrementing the total_syllables variable for each syllable count for every word
# parameter is the word list of all words in the cleaned text and it returns the total number of syllables(sum of syllables) in all the words 
def count_all_syllables(words):
    total_syllables = 0
    for word in words:
        total_syllables += count_syllables(word)
    
    return total_syllables 
        
    
def main():
    ''' This is the main program that runs and reads the file name to process from the user
and produces the output using different mathematical operators and functions
this main function displays all the required statistics, parameters: none , return value : prints the required output for this program'''
    
    print("Welcome to the Reading Ease Analyzer!\n") #print statement that welcomes the user
    
   
    filename = input("Name of file to analyze? ") # input statement that prompts user to input text file 
    
    
    raw_text = read_text(filename) # initializing the raw text variable to the return value of read text function
    
   
    cleaned_text = clean_text(raw_text) # initializing the cleaned text variable to the return variable from the clean text function
    
    
    words = cleaned_text.split() # splitting the words from the cleaned text variable, initializing value to words variable 
    
   
    word_frequencies = get_word_frequencies(words) #using the get word frequencies function to assign value to word frequencies variable 
    
   
    num_sentences = raw_text.count('.') + raw_text.count('?') + raw_text.count('!') # initializing the number of sentences using the counts of '.' '?' '!' 
    
   
    avg_words_per_sentence = len(words) / num_sentences if num_sentences else 0 # assigning variable to average words per sentence 
    
    
    total_syllables = count_all_syllables(words)  # using the return value from count all syllables function to assign to variable total syllables 
    avg_syllables_per_word = total_syllables / len(words) # using the previous value to compute the average syllables per word 
    
    
    reading_ease = 206.835 - 1.015 * avg_words_per_sentence - 84.6 * (total_syllables / len(words))
    # using reading ease equation to compute the reading ease index value 
  
    grade_level = (0.39 * avg_words_per_sentence + 11.8 * (total_syllables / len(words)) - 15.59)
     # using the grade level equation to initialize grade index value 
    print(f"\nNumber of sentences: {num_sentences}")
    print(f"Number of words: {len(words)}")
    print(f"Number of unique words: {len(word_frequencies)}")
    print(f"Average words per sentence: {avg_words_per_sentence:.1f}")
    print(f"Average syllables per word: {avg_syllables_per_word:.1f}")
    print(f"Reading-ease score: {reading_ease:.1f}")
    print(f"U.S. grade level: {grade_level:.1f}")
    
    print("\nEnter word to check (\"q\" to quit):")
    while True:
        word_to_check = input().strip().lower()
       # initializing the variable to the word to check value which strips text to lowercase 
        if word_to_check == "q":
            break
        # loop breaks if value is entered ( sentinel value) 
     
        count = word_frequencies.get(word_to_check, 0)
        word_label = "time" if count == 1 else "times" # conditional expression which
        # determines how the print statement is structured based on singular and plural convention
        
        print(f"The word \"{word_to_check}\" appears {count} {word_label}.")
        # f string to structure the print statement 
    print("\nThanks for using the Reading Ease Analyzer!")

if __name__ == '__main__':
    main()