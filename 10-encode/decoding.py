import base64
from fileinput import filename 

# FILE NAME - decoding.py

# NAME - 
# DATE - 
# DESCRIPTION - 


import base64
def main():
    decode_data()

def decode_data():
    # OPEN FILE


    filename = input("File name? ")
    with open(filename, "rb") as file:
     data = file.read()
    
    # GET DATA
   
    decoded_data = base64.b64decode(data)
    print(decoded_data) 
    
    # OUTPUT DECODED DATA

main()

