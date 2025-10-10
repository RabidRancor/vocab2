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


    #only added iteration ability so i could export to JSON
    def __iter__(self):
        return iter(self.__wordList)
    

    #good for evaluating the truthiness/falsiness of the wordList
    def __bool__(self):
        return bool(self.__wordList)



    def _addWord(self, word):

        '''
        Adds a string to the dictionary if and only if:
           - Inputs are non-empty
           - Word is unique
        '''

        word = word.strip().lower()

        if word in self.__wordList:
            raise ValueError("Entry already exists for this word")
        
        self.__wordList[word] = {}
        return True
    


    def _removeWord(self, word):

        '''
        Removes a word from the dictionary if and only if:
           - Inputs are non-empty
           - Word is in dictionary
        '''


        word = word.strip().lower()

        if not word:
            raise ValueError("Input should not be empty")
        if word not in self.__wordList:
            raise ValueError("Word not in dictionary")
        
        del self.__wordList[word]
        return True



    def _addDefinition(self, word, definition):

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
            raise ValueError("Word not in dictionary")
        if definition in self.__wordList[word]:
            raise ValueError("Definition already exists for this word")
        
        self.__wordList[word][definition] = []
        return True



    def _removeDefinition(self, word, definition):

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
            raise ValueError("Word not in dictionary")
        if definition not in self.__wordList[word]:
            raise ValueError("Definition does not exist for word")
        
        del self.__wordList[word][definition]
        return True



    def _addExample(self, word, definition, example):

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
            raise ValueError("Word not in dictionary")
        if definition not in self.__wordList[word]:
            raise ValueError("Definition does not exist for word")
        if example in self.__wordList[word][definition]:
            raise ValueError("Example already exists for word definition")


        self.__wordList[word][definition].append(example)
        return True

    

    def _removeExample(self, word, definition, example):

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
            raise ValueError("Word not in dictionary")
        if definition not in self.__wordList[word]:
            raise KeyError("Definition does not exist for word")
        if example not in self.__wordList[word][definition]:
            raise ValueError("Example does not exist for word definition")
        

        self.__wordList[word][definition].remove(example)
        return True



    #returns the words as a list without the definitions or examples
    @property
    def words(self):
        return [uniquewords for uniquewords in self.__wordList]
    
    
    #returns the definitions for a specific word as a numbered list
    def _definitions(self, word):
        word = word.strip().lower()

        if not self.__wordList:
            raise ValueError("List is currently empty")
        if not word:
            raise ValueError("Input should not be empty")
        if word not in self.__wordList:
            raise ValueError("Word not in dictionary")
        
        #return each definition for a given word with its i value
        return [(i, definition) for i, definition in enumerate(self.__wordList[word])]
    

    #typically, the frontend should not be accessing the wordList
    #this getter should only be used for the export to json process to access the dictionary within
    #the json dump function needed the internal dictionary to access
    @property
    def exportFormat(self):
        return self.__wordList
    





class frontEnd:

    '''
    Handles instance of command line tool
    '''

    def __init__(self):
        self._currentList = None


    def _makeList(self):
        '''
        If there isn't a list already in use, creates a new instance and passes it to the frontEnd to use
        '''

        if self._currentList:
            raise ValueError("Already a list in use")
        
        return wordList()



    def _listCheck(self):

        '''
        To avoid redundancy, this method checks if the list is initialized
        '''

        if self._currentList == None:
            raise ValueError("List is not initialized")



    def _wordCheck(self, word):

        '''
        To avoid redundancy, this method checks if the list is initialized and word is not empty
        '''

        self._listCheck()

        if not word.strip():
            raise ValueError("Word field must not be empty")
        


    def _definitionCheck(self, word, definition):

        '''To avoid, redundancy, this method checks if list is initialized, word is non-empty, and definition is non-empty'''

        self._listCheck()
        self._wordCheck(word)

        if not definition.strip():
            raise ValueError("Definition field must not be empty")



    def _exportJSON(self, filename, data):

        '''
        "Dumps" the list into a JSON file for storage or safe-keeping
        '''


        filename=filename.strip()
        if not filename:
            raise ValueError("Empty file name")
        
        if not data:
            raise ValueError("No list to export")
        
        if not filename.endswith('.json'):
            filename += '.json'
        
        #had to convert the wordList to dict to allow JSON to serialize it
        with open(filename, 'w') as file:
            json.dump(data.exportFormat, file, indent=4)

        return True
    




    def _options(self):

        '''
        Prints available options for the CLI tool
        '''

        print(f'''
              1: Start list
              2: Import from .json
              3: Export to .json
              4: Add word
              5: Add definition to word
              6: Add example to definition
              7: Show words
              8: Show definitions of word
              9: Show examples of definition
              10: Delete word
              11: Delete definition
              12: Delete example
              13: Show options again
              14: Exit program
              ''')




    def _main(self):

        howManyOptions = 14

        while True:

            self._options()

            try:
                #if user input is a valid integer between 1 and 14
                selection = input(("Make a selection: ")).strip()
                if (selection.isdigit() and int(selection) in range(1,howManyOptions+1)):

                    selection = int(selection)


                    #initialize list
                    if selection == 1:
                        self._currentList = self._makeList()
                        print("List successfully created")


                    #export to json
                    elif selection == 3:
                        self._listCheck()

                        filename = input("What would you like to call the file? ")
                        if self._exportJSON(filename, self._currentList):
                            print("List successfully exported")


                    #add word
                    elif selection == 4:
                        
                        if self._currentList == None:
                            raise ValueError("List is not initialized")

                        word = input("What word do you want to add? ")

                        self._wordCheck(word)

                        if self._currentList._addWord(word):
                            print(f"{word} succesfully added")


                    #add definition to word
                    elif selection == 5:
                        self._listCheck()

                        word = input("What word would you like to define for")


                    #print out words
                    elif selection == 7:
                        self._listCheck()
                        
                        for word in self._currentList.words:
                            print(word)


                    #print out definitions of word
                    elif selection == 9:
                        self._listCheck()

                        word = input("What word does the definition belong to? ")

                        output = self._currentList._definitions(word)

                        for index, definition in output:
                            print(f"{index+1}: {definition}")


                    elif selection == 11:
                        continue


                    else:
                        exit()


                else:
                    print('Invalid Input')


            #used for printing error codes defined from within the wordList class object
            except(ValueError) as error:
                print(error)


            print(f"\n{'-'*40}")
                    
                
            




if __name__ == "__main__":
    
    startUp = frontEnd()
    startUp._main()