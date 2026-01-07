# learn how do we actually read and modify the file from a script
# remove all the trailing white spaces blanks !,$,% etc
# split the text into words in a list
# analyse which word has what frequency
# result the data in a new txt file 

# step 1 which is do the file I/O ops

def getText():
    # loads the text from the file
    try:
        with open('nlp.txt', 'r') as file:
            content = file.read()
            return content
    except FileNotFoundError:
        print("file not found")
    except Exception as e:
        print(f"an error occured: {e}")


            


def perform_operation(text):
    # does all the operation the file
    unwanted_chars = '@#!%$&^*()'
    unwanted_words = {"the","this","as","is","a","but","also"}

    for char in unwanted_chars:
        text = text.replace(char,"")

    word_list = text.split()
    filtered_words = [word.lower() for word in word_list if word.lower() not in unwanted_words]
    snatized_sentence = " ".join(filtered_words)

    return snatized_sentence





        

def modify_file(sanitized):
    # does the modification to the actual text file
    try:
        with open ('nlp.txt', 'w') as file:
            file.write(sanitized)
        print("successfully modified the content")
    except Exception as e:
        print(f"an error occured {e}")


        
        
def analysis(sanatize):
    frequency = {}
    word_list = sanatize.split()

    for word in word_list:
        if word not in frequency:
            frequency[word] = 1
        else:
            frequency[word] += 1
    
    try:
        with open ('analysis.txt', 'w') as file:
            for word, count in frequency.items():
                file.write(f"{word}: {count}")
        print("successfully modified analysis")
    except Exception as e:
        print(f"unexpected exception got caught {e}")


    return frequency




def run():
    outtext = getText()
    print(outtext)
    sanitized = perform_operation(outtext)
    print(sanitized)
    modify_file(sanitized)
    freq = analysis(sanitized)
    print(freq)


run()






