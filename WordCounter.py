# Start Program

marks = [i for i in ",!?';\\/:.(){}-[]_\""]

def ask_user():
    """
    Asks the user whether they want to input text manually or load it from a file. Returns the text as a string. Includes error handling for invalid choices and missing files.
    """
    user_choice = input("- Do you want to input text manually or read from file choice (m or t)? ").lower()
    while True:
        if user_choice == "m":
            text = input("- Please Enter your text: ")
            return text
        elif user_choice =="t":
            while True:
                try:
                    with open(input("- Please Enter your file path: "),"r") as file:
                        return file.read()
                except FileNotFoundError:
                    print("-----Invalid File Path-----")
        else:
            user_choice = input("-----Invalid Choice-----\n- Please Enter (m) for Manual or (t) for Text: ")

# Clean the text
def text_clean(full_text):
    """
    Cleans the text by converting it to lowercase and removing repeated spaces & newlines. Returns a cleaned version of the text.
    """
    # Convert All Text to lowercase
    text = "".join(i for i in full_text).lower().strip()
    text_cleaning = ""
    # Remove Extra Spaces
    for index,letter in enumerate(text):
        if not ((letter == " " and letter == text[index + 1]) or
        (text[index] == "\n" and text[index + 1] == " ") or 
        (letter == "\n" and text[index + 1] == "\n")):
            text_cleaning += letter
    return text_cleaning

def clean_marks(full_text):
    """
    Removes punctuation marks using a predefined list. Returns text without punctuation.
    """
    # Remove punctuation marks
    text = "".join(i for i in full_text if i not in marks)
    return text

def sentence_count(full_text):
    """
    Counts how many sentences exist in the text by checking for `.`, `!`, `?`. Also normalizes "..." into a single period.
    """
    count = 0
    if "..." in full_text:
        full_text = full_text.replace("...",".")
    for sentence in full_text:
        if sentence in [".","!","?"]:
            count += 1
    return count

# #! Most repeated word using Dictionary method
# def most_word(full_text):
#     """
#     Finds the most repeated word using a dictionary-based frequency counter. Returns a formatted string containing the word and number of repetitions.
#     """
#     words = full_text.split()
#     freq = {}

#     for w in words:
#         freq[w] = freq.get(w, 0) + 1

#     most = max(freq, key=freq.get)
#     return f"{most.capitalize()}, Repeated {freq[most]} Times."

#! Most repeated word using list method
def most_word(full_text):
    """
    Finds the most repeated word using a list counter. Returns a formatted string containing the word and number of repetitions.
    """
    count = []
    counter = 0
    word = ""
    for i in full_text.split():
        if i not in count:
            count.append(i)
        elif i in count:
            if counter < full_text.count(i):
                counter = full_text.split().count(i)
                word = i
    return f"{word.capitalize()}, Repeated {counter} Times."

def main():
    """
    Coordinates the entire text-analysis process. Calls all other functions and calculates:

    * Sentences
    * Words
    * Characters
    * Most repeated word

    Then returns a formatted final report.
    """

    user_return = ask_user()
    text_cleaning = text_clean(clean_marks(user_return))
    #- split into sentences -> sentence_list
    sentence_counting = sentence_count(user_return)
    most_word_count = most_word(text_cleaning)
    # - split into words -> word_list
    text_split = text_cleaning.split()
    # count words
    words = len(text_split)
    # count characters
    characters = len("".join(text_split))

    return f"Sentences Count = {sentence_counting}\nWord Count = {words}\nCharacters Count = {characters}\nMost Word is: {most_word_count}"

if __name__ == "__main__":
    print(main())
# End Program