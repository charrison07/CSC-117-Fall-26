import hashlib

def main():
    hashing()

def hashing():



    # GET MESSAGE
    message = input("Enter the message to hash: ")
    
    # HASH MESSAGE
    hashed_message = hashlib.sha256(message.encode()).hexdigest()
    
    # OUTPUT HASHED MESSAGE
    print("Hashed: ", hashed_message)







main()


'''
SAMPLE OUTPUT

Enter the message to hash: This is the clock song
Hashed:  edc91007e1124dd314738386e145f6af73e959804d9d493f8d584aa8fe093273

Enter the message to hash: a
Hashed:  ca978112ca1bbdcafac231b39a23dc4da786eff8147c4e72b9807785afee48bb
'''