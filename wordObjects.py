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
    

    #allows me to call the class object by key
    def __getitem__(self, key):
        return self.__wordList[key]



    def _addWord(self, word):

        '''
        Adds a string to the dictionary if and only if:
           - Inputs are non-empty
           - Word is unique
        '''
        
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
        
        self.__wordList[word][definition] = []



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

        self.__wordList[word][definition].append(example)
    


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
        
        #return each definition for a given word with its i value
        return [(i, definition) for i, definition in enumerate(self.__wordList[word])]
    

    #typically, the frontend should not be accessing the wordList
    #this getter should only be used for the export to json process to access the dictionary within
    #the json dump function needed the internal dictionary to access
    @property
    def exportFormat(self):
        return self.__wordList
    

    def importList(self, importDict):
        self.__wordList = importDict
    





class frontEnd:

    '''
    Handles instance of command line tool
    '''

    def __init__(self):
        self._currentList = None


    def _makeList(self):
        '''
        Creates a list (from scratch) for the current session if there isn't already one in use
        '''

        if self._currentList:
            raise ValueError("Already a list in use")
        
        self._currentList = wordList()
        print("List successfully created")




    def _listCheck(self):

        '''
        To avoid redundancy, this method checks if the list is initialized
        '''

        if self._currentList == None:
            raise ValueError("List is not initialized")
        


    def _emptyListCheck(self):

        '''
        Simply checks if the list is falsy (None or empty dictionary)
        '''

        if not self._currentList:
            raise ValueError("List is empty")



    def _fieldCheck(self, field):

        '''
        To avoid redundancy, this method checks if the input field is not empty
        '''

        if not field.strip():
            raise ValueError("Returning to options")
        


    def _missingWordCheck(self, word):

        '''
        To reduce redundancy, this method checks if the desired word exists yet
        '''


        if word not in self._currentList:
            raise ValueError("Word not found in dictionary")
        

    
    def _missingDefinitionsCheck(self, word):

        '''
        To reduce redundancy, this method checks if the word exists and has any associated definitions
        '''
        self._missingWordCheck(word)

        if not self._currentList[word]:
            raise ValueError("Word has no definitions")
        

    #num = passed index, upper = # of definitions + 1
    def _validNumCheck(self, num, upper):

        '''
        To reduce redundancy, this method checks if the user's chosen number makes sense
        '''
        if not num.isdigit() or int(num)-1 not in range(upper):
            raise ValueError("Invalid input")
        

    #checks that the file being 
    def _formatCheck(self, jsonData):

        '''
        Makes sure the imported JSON data is compatible with data structure
        '''

        #internet seems to prefer isinstance over type, so i used it
        if not isinstance(jsonData, dict):
            raise ValueError("Imported JSON data is not a dictionary at its highest level")
        

        for word, definitions in jsonData.items():

            #entry with definitions but no word
            if not word:
                raise ValueError("Empty word field found")

            #entries where the definitions arent store as a dict
            if not isinstance(definitions, dict):
                raise ValueError(f"Definitions for {word} not stored as dictionary")

            #word with definitions found
            for definition, examples in definitions.items():
                
                #entries where examples have no definition
                if not definition and examples:
                    raise ValueError(f"Empty definition(s) for {word}")

                #examples must be stored as list
                if not isinstance(examples, list):
                    raise ValueError("Examples not stored as list")



    def _importJSON(self):
        '''
        Loads a JSON file into an internal wordList object
        '''

        self._makeList()
        
        filename = input("what is the name of the file? ").strip()
        self._fieldCheck(filename)


        #apparently, uppercase .JSON could break this, so had to send it to a lowercase version
        if not filename.lower().endswith('.json'):
            filename+='.json'

        with open(filename, 'r') as file:
            temp = json.load(file)


        self._formatCheck(temp)
        
        self._currentList.importList(temp)




    def _exportJSON(self):

        '''
        "Dumps" the list into a JSON file for storage or safe-keeping
        '''

        self._listCheck()

        filename = input("What would you like to call the file? ").strip()
        self._fieldCheck(filename)
        
        if not filename.endswith('.json'):
            filename += '.json'
        
        #had to convert the wordList to dict to allow JSON to serialize it
        with open(filename, 'w') as file:
            json.dump(self._currentList.exportFormat, file, indent=4)

        print("File successfully exported")

    


    def _addWordToList(self):

        '''
        Uses defensive programming (return statements and errors) to handle inputs from the user for which word to add
        '''

        self._listCheck()

        word = input("What word do you want to add? ")
        self._fieldCheck(word)

        word=word.strip().lower()
        if word in self._currentList:
            raise ValueError("Word already found in list")

        self._currentList._addWord(word)

        print("Word succesfully added")



    def _addDefinitionToWord(self):

        '''
        If user inputs correctly, will add a definition to the word of your choice
        '''

        self._listCheck()
        self._emptyListCheck()

        word = input("What word would you like to define for? ")
        self._fieldCheck(word)

        word = word.strip().lower()
        self._missingWordCheck(word)

        while True:

            definition = input("Type in the definition you wish to add: ")
            self._fieldCheck(definition)

            definition = definition.strip().lower()

            if definition in self._currentList[word]:
                raise ValueError("Definition already exists for this word")
            

            self._currentList._addDefinition(word,definition)
            print("Definition successfully added")



    def _addExampleToDefinition(self):

        '''
        If user inputs correctly, will add an example to the word definition of your choice
        '''

        self._listCheck()
        self._emptyListCheck()

        word = input("What word would you like to define for? ")
        self._fieldCheck(word)

        word = word.strip().lower()
        self._missingDefinitionsCheck(word)

        for index, definition in self._currentList._definitions(word):
            print(f"{index+1}: {definition}")

        choice = input("What definition does this example belong to? ").strip()
        self._validNumCheck(choice, len(self._currentList._definitions(word)))


        #if the user inputs i+1, this takes that and finds the definition string at i, and the definition is the second element of a tuple
        key = list(self._currentList._definitions(word))[int(choice)-1][1]


        while True:
            example = input("Type out your example: ")
            self._fieldCheck(example)
            example = example.strip()

            if example in self._currentList[word][key]:
                raise ValueError("Example already exists for word definition")
            
            self._currentList._addExample(word, key, example)
            print("Example successfully added")





    def _options(self):

        '''
        Prints available options for the CLI tool
        '''

        print(f'''
              To return to options, leave input field empty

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
              13: Exit program
              ''')




    def _main(self):

        howManyOptions = 13

        while True:

            self._options()

            try:
                #if user input is a valid integer between 1 and 14
                selection = input(("Make a selection: ")).strip()
                if (selection.isdigit() and int(selection) in range(1,howManyOptions+1)):

                    selection = int(selection)


                    #initialize list
                    if selection == 1:
                        self._makeList()

                    #import from json
                    elif selection == 2:
                        self._importJSON()


                    #export to json
                    elif selection == 3:
                        self._exportJSON()


                    #add word
                    elif selection == 4:
                        self._addWordToList()


                    #add definition to word
                    elif selection == 5:
                        self._addDefinitionToWord()

                    #add example to definition
                    elif selection == 6:
                        self._addExampleToDefinition()


                    #print out words
                    elif selection == 7:
                        self._listCheck()
                        
                        print('\n')
                        for word in self._currentList.words:
                            print(word)

                    
                    #print out definitions
                    elif selection == 8:
                        self._listCheck()
                        self._emptyListCheck()

                        word = input("Which word do you want defined? ")
                        self._fieldCheck(word)

                        word = word.strip().lower()
                        self._missingDefinitionsCheck(word)

                        print('\n')
                        for index,definition in self._currentList._definitions(word):
                            print(definition)



                    #elif selection == 9:



                    else:
                        exit()


                else:
                    print('Invalid Input')


            #used for printing error codes defined from within the wordList class object
            except(ValueError, FileNotFoundError) as error:
                print(error)


            print(f"\n{'-'*50}")
                    
                
            




if __name__ == "__main__":
    
    startUp = frontEnd()
    startUp._main()