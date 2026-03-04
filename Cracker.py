import hashlib
from urllib.request import urlopen

############# append the below code ################

def readwordlist(url):
    try:
        wordlistfile = urlopen(url).read()
    except Exception as e:
        print("Hey there was some error while reading the wordlist, error:", e)
        exit()
    return wordlistfile 

def hash(password):
    result = hashlib.sha1(password.encode())
    return result.hexdigest()

def bruteforce(guesspasswordlist, actual_password_hash):
    for guess_password in guesspasswordlist:
        if hash(guess_password) == actual_password_hash:
            print("Hey! your password is:", guess_password, 
                  "\n please change this, it was really  easy to guess it(:")
            #if the password is found then it will terminate the script here
            exit()

############# append the below code ################

url = 'https://raw.githubusercontent.com/berzerk0/Probable-Wordlists/master/Real-Passwords/Top12Thousand-probable-v2.txt'  #the database 
actual_password = 'henry'                #Here you put your password to see if it was easy or not
actual_password_hash = hash(actual_password)

wordlist = readwordlist(url).decode('UTF-8')
guesspasswordlist = wordlist.split('\n')

#running the brute force attack
bruteforce(guesspasswordlist, actual_password_hash)

#It would be executed if your password was not there in the wordlist
print("Hey! i could't this password, it was not in my wordlist, this is good news! you win (;")