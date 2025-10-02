import sys
import time
from responses import get_response
from utils import slow_print

def get_header(nor_prefix=True):
    if nor_prefix:
        return """
    N   N  OOO  RRRR   EEEEEEE LL      IIIII ZZZZZ   AAA   
    NN  N O   O R   R  EE      LL       III     ZZ  AAAAA  
    N N N O   O RRRR   EEEEE   LL       III    ZZ  AA   AA 
    N  NN O   O R R    EE      LL       III   ZZ   AAAAAAA 
    N   N  OOO  R  RR  EEEEEEE LLLLLLL IIIII ZZZZZ AA   AA 
    """
    else:
        return """
        EEEEEEE LL      IIIII ZZZZZ   AAA   
        EE      LL       III     ZZ  AAAAA  
        EEEEE   LL       III    ZZ  AA   AA 
        EE      LL       III   ZZ   AAAAAAA 
        EEEEEEE LLLLLLL IIIII ZZZZZ AA   AA                                  
                """

def print_header(nor_prefix=True):
    """
    Prints the ELIZA header in ASCII art style.
    """
    
    print('\n\n\n\n\n\n'+get_header(nor_prefix)+'\n\n')

def main():
    print_header(nor_prefix=True)
    time.sleep(3)
    print("ELIZA: ", end="")
    slow_print("Hei, jeg er ELIZA. En simulert psykolog.")
    
    while True:
        user_input = input("Du: ")
        if user_input.lower() == "ha det":
            print("ELIZA: Farvel! Ha en fin dag!")
            break
        
        response = get_response(user_input)
        print("ELIZA: ", end="")
        time.sleep(1.23)
        slow_print(response)

if __name__ == "__main__":
    main()
    #https://en.wikipedia.org/wiki/ELIZA#:~:text=modern%20Emacs%20implementations.-,Pseudocode,-%5Bedit%5D
