'''in this module we want to identify correct ISBN values'''
def is_valid(isbn):
    '''in this function we use  for loop to determine if an ISBN value is valid using a formula'''
    isbn_number = 0
    isbn = isbn.replace("-" , "")
    count =10
    if len(isbn) ==10 and isbn[:-1].isdigit() and (isbn[-1].isdigit() or isbn[-1] == "X"):
        for letters in isbn:
            if letters =="X":
                letters = 10
            else:
                letters= int(letters)
            isbn_number = isbn_number + (letters *count)
            count -= 1
        if isbn_number % 11==0:
            return True
        return False
    return False


        
