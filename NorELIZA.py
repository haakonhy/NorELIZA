import sys
import time
from responses import get_response
from utils import slow_print

def print_header(nor_prefix=True):
    """
    Prints the ELIZA header in ASCII art style.
    """
    if nor_prefix:
        header = """
				N   N  OOO  RRRR   EEEEEEE LL      IIIII ZZZZZ   AAA   
				NN  N O   O R   R  EE      LL       III     ZZ  AAAAA  
				N N N O   O RRRR   EEEEE   LL       III    ZZ  AA   AA 
				N  NN O   O R R    EE      LL       III   ZZ   AAAAAAA 
				N   N  OOO  R  RR  EEEEEEE LLLLLLL IIIII ZZZZZ AA   AA 
                
                """
    else:
        header = """
                EEEEEEE LL      IIIII ZZZZZ   AAA   
                EE      LL       III     ZZ  AAAAA  
                EEEEE   LL       III    ZZ  AA   AA 
                EE      LL       III   ZZ   AAAAAAA 
                EEEEEEE LLLLLLL IIIII ZZZZZ AA   AA 
                                                    
                """
    print(header)

def main():
    print()
    print_header(nor_prefix=True)
    time.sleep(1)
    print("ELIZA: ", end="")
    slow_print("Hei, jeg er NorELIZA. Kom til meg med dine problemer.")
    
    while True:
        user_input = input("Du: ")
        if user_input.lower() == "ha det":
            print("ELIZA: Farvel! Ha en fin dag!")
            break
        
        response = get_response(user_input)
        print("ELIZA: ", end="")
        slow_print(response)

if __name__ == "__main__":
    main()