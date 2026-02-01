class flashcard:
    def __init__(self, word , meaning):
        self.word = word
        self.meaning = meaning
    def __str__(self):
        return self.word+ '('+self.meaning+')'
flash = []
print("Welcome to the flashcard application")

while(True):
    word = input("Enter your name you want to the flashcard:")
    meaning = input("Enter the meaning of the word:")

    flash.append(flashcard(word,meaning))
    option = int(input("Enter a 0 if you want a another flashcard , otherwie 1 :"))
    if(option):
        break
    print("\nYour flashcards")

    for i in flash:
        print(">", i)