a = 2
b = 3
c ="abc"
print(a,b,c)
print(a,b,c,sep=",")
a += 2
a ==5
print(a)
print(c*(a-b))
d =c.find("b")
print(d)
print(d and b)
print(d ==True)
e = str(a) + str(b) + str(c) + str(d)
print(e)
print(e[1::2])
print(e+e[::-1])

import requests
def download_book(url):
    """
    downloads a book from a URL 
    :param url: the url for the book 
    :return: None
    """
    response = requests.get(url)
    print(response.status_code)
    #save the book
    with open("book.txt", "w") as f:
        f.write(response.text)

download_book("https://www.gutenberg.org/cache/epub/64317/pg64317.txt")

def find_3_letter_words(book_name):
    """
    find 3 letter words
    :param book_name:
    :return:
    """

