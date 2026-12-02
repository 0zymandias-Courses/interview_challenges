# -----------------------------------------------------------
# String Rotation Script
#
# (C) 2024 Ivan Gustavo Ortiz García
# GH Repository https://github.com/0zymandias-Courses/interview_challenges
# -----------------------------------------------------------

#Constants 
name = "String Rotation"; 
word = "waterbottle";
wordRotated = "aterbottlew";

def isARotatedString(word = "", wordRotated = "", wordIndex = 0, preWordIndex = 0):  
    """
      function isARotatedString works recursively 'till ensure it founds the word on the rotated word.
      Args:
          word :String:
          wordRotated :String:
          wordIndex :Integer:
          preWordIndex :Integer:
      Returns:
        None
    """
    try:
        
        indexFromWordRotated = findSubString(word[:wordIndex],wordRotated);
        if(indexFromWordRotated >- 1):
            isARotatedString(word, wordRotated, wordIndex + 1, indexFromWordRotated)
        else:
            exRotatedWord = wordRotated[preWordIndex:] + wordRotated[:preWordIndex]
            print(f"Original Word {word}");
            print(f"Index {preWordIndex}");
            print(f"WordPart1 {wordRotated[preWordIndex:]} WordPart2 {wordRotated[:preWordIndex]}");
            print(f"Ex Rotated Word {exRotatedWord}");
            if(exRotatedWord == word):
                print(f"Is {wordRotated} a Rotated Word of {word} ? True");
            else:
                print(f"Is {wordRotated} a Rotated Word of {word} ? False");
    except Exception as e: 
        print(f"Error at isARotatedString: {e}");

def findSubString(subString2lookUp = "", wordRotated = ""):
    try:
        print(f"Evaluating {subString2lookUp} on {wordRotated} = {wordRotated.find(subString2lookUp)}")
        return wordRotated.find(subString2lookUp)
    except Exception as e :
        print(f"Error at findSubString: {e}");

def main():
    try:
        print(f"Running the script: {name}");
        isARotatedString(word, wordRotated, 1);
    except Exception as e: 
        print(f"Error at Main: {e}");

if __name__ == "__main__":
    main();
