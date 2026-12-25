
def chkVowel(ch):
    if (ch in ['a','e','i','o','u','A','E','I','O','U']):
        return True
    else:
        return False

def main():
    char = input("Enter Character :")

    Result = chkVowel(char)
    if(Result == True):
        print("Vowel")
    else:
        print("Consonant")

if __name__ == "__main__":
    main()