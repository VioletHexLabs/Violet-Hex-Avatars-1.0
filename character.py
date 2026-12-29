class Character:

    def __init__(self, name):
        self.name = name
        self.clothes = []

    def equip(self, clothing):
        self.clothes.append(clothing)
        print(self.name, "equipped", clothing)

    def show_outfit(self):
        print("\nCurrent Outfit:")
        for item in self.clothes:
            print("-", item)


hannah = Character("Hannah")

hannah.equip("Cyberpunk Jacket")
hannah.equip("Black Boots")
hannah.equip("Diamond Necklace")

hannah.show_outfit()
