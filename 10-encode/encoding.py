import base64 

# FILE NAME - encoding.py

# NAME - 
# DATE - 
# DESCRIPTION - 

  


import base64
def main():
    encode_data()

def encode_data():
    # OPEN FILE
    
    filename = input("File name? ")
    with open(filename, "rb") as file:
     data = file.read()
    
    # GET DATA
   
    encoded_data = base64.b64encode(data)
    print(encoded_data) 
    
    # OUTPUT ENCODED DATA






main()
