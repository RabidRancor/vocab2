import json




class wordList:

    '''
    Dictionary: 
    - keys = unique words (lowercase)
    - values = Dictionary:

         - keys = definition string
         - values = List:
               
               > elements = definition examples
    '''

    def __init__(self):
        self.__wordList = {}



    def addWord(self, word):

        '''
        Adds a string to the dictionary if and only if:
           - Inputs are non-empty
           - Word is unique
        '''

        word = word.strip().lower()

        if not word:
            raise ValueError("Input should not be empty")
        if word in self.__wordList:
            raise ValueError("Entry already exists for this word")
        
        self.__wordList[word] = {}
        return True
    


    def removeWord(self, word):

        '''
        Removes a word from the dictionary if and only if:
           - Inputs are non-empty
           - Word is in dictionary
        '''


        word = word.strip().lower()

        if not word:
            raise ValueError("Input should not be empty")
        if word not in self.__wordList:
            raise KeyError("Word not in dictionary")
        
        del self.__wordList[word]
        return True



    def addDefinition(self, word, definition):

        '''
        Adds a definition for an individual word if and only if:
        - Inputs are non-empty
        - Word is in dictionary
        - Definition is unique
        '''

        word = word.strip().lower()
        definition = definition.strip().lower()

        if not (word and definition):
            raise ValueError("Input should not be empty")
        if word not in self.__wordList:
            raise KeyError("Word not in dictionary")
        if definition in self.__wordList[word]:
            raise ValueError("Definition already exists for this word")
        
        self.__wordList[word][definition] = []
        return True



    def removeDefinition(self, word, definition):

        '''
        Removes a definition for an individual word if and only if:
        - Inputs are non-empty
        - Word is in dictionary
        - The definition exists for the word
        '''
        
        word = word.strip().lower()
        definition = definition.strip().lower()

        if not (word and definition):
            raise ValueError("Input should not be empty")
        if word not in self.__wordList:
            raise KeyError("Word not in dictionary")
        if definition not in self.__wordList[word]:
            raise KeyError("Definition does not exist for word")
        
        del self.__wordList[word][definition]
        return True



    def addExample(self, word, definition, example):

        '''
        Adds an example for an individual word definition if and only if:
        - Inputs are non-empty
        - Word is in dictionary
        - The definition exists for the word
        - The example is unique
        '''

        word = word.strip().lower()
        definition = definition.strip().lower()
        example = example.strip().lower()

        if not (word and definition and example):
            raise ValueError("Input should not be empty")
        if word not in self.__wordList:
            raise KeyError("Word not in dictionary")
        if definition not in self.__wordList[word]:
            raise KeyError("Definition does not exist for word")
        if example in self.__wordList[word][definition]:
            raise ValueError("Example already exists for word definition")


        self.__wordList[word][definition].append(example)
        return True

    

    def removeExample(self, word, definition, example):

        '''
        Removes an example for an individual word definition if and only if:
        - Inputs are non-empty
        - Word is in dictionary
        - The definition exists for the word
        - The example already exists for the specific word definition
        '''


        word = word.strip().lower()
        definition = definition.strip().lower()
        example = example.strip().lower()
        
        if not (word and definition and example):
            raise ValueError("Input should not be empty")
        if word not in self.__wordList:
            raise KeyError("Word not in dictionary")
        if definition not in self.__wordList[word]:
            raise KeyError("Definition does not exist for word")
        if example not in self.__wordList[word][definition]:
            raise KeyError("Example does not exist for word definition")
        

        self.__wordList[word][definition].remove(example)
        return True



    #returns the words as a list without the definitions or examples
    @property
    def words(self):
        return [uniquewords for uniquewords in self.__wordList]







class frontEnd:

    def __init__(self):
        self._currentList = None



    def options(self):
        print(f'''
              1: Start list
              2: Import from .json
              3: Export to .json
              4: Add word
              5: Add definition to word
              6: Add example to definition
              7: Delete word
              8: Show words
              9: Show definitions of word
              10: Show examples of definition
              11: Show options again
              12: Exit program''')





    #def addWord(self, word: str):



    def main(self):

        while True:

            self.options()

            #if user input is a valid integer between 1 and 6
            if (selection := input("Make a selection: ").strip()).isdigit() and int(selection) in range(1,10):

                selection = int(selection)



                if selection == 1:

                

                elif selection == 4:


                    

                elif selection == 8:



                elif selection == 11:
                    continue

                else:
                    exit()
            

            else:
                print('Invalid Input')

            
            print(f"\n{'-'*40}")
                    
                
            




if __name__ == "__main__":
    
    startUp = frontEnd()
    startUp.main()