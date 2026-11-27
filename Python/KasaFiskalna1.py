#base = open("base.db", "w") # rawx read/append/write/create

class Base:
    FileName = "base.db"
    ItemNames = []
    ItemPrices = []
    def addToBase(name, price):
        ItemNames.append(name)
        ItemNames.append(price)
    def clear(name, price):
        ItemNames = []
        ItemPrices = []
    def showItems():
        for i in range(0, len(ItemNames)):
            print(f'{i+1} : {ItemNames[i]} \t {ItemPrices[i]} zł')

db = Base()
db.addToBase("dupa", )