import json
class HairCustomizer:

    def __init__(self):
        self.hairstyles = [
            "Long Black",
            "Gothic Bob",
            "Twin Tails",
            "Purple Highlights"
        ]

        self.current_hair = None

        self.colors = [
            "Black",
            "White",
            "Silver",
            "Midnight Purple",
            "White with Violet Highlights"
        ]

        self.current_color = None
        self.current_skin = "Light"
    def change_hair(self, hairstyle):

        if hairstyle in self.hairstyles:
            self.current_hair = hairstyle
            print("Hannah changed hairstyle to:", hairstyle)

        else:
            print("Hairstyle not available!")

    def change_color(self, color):

        if color in self.colors:
            self.current_color = color
            print("Hannah's hair color is now:", color)

        else:
            print("Hair color not available!")

    def change_skin(self, skin):
        self.current_skin = skin
        print(f"Hannah's skin is now: {self.current_skin}")
    def show_hair(self):
        print("Hannah's current hairstyle:", self.current_hair)
        print("Hannah's current hair color:", self.current_color)
        print(f"Hannah's current skin color: {self.current_skin}")

    def save_appearance(self):

        appearance = {
            "character": "Hannah",
            "hairstyle": self.current_hair,
            "hair_color": self.current_color,
            "skin_color": self.current_skin}

        with open("hannah_hair.json", "w") as file:
            json.dump(appearance, file, indent=4)

        print("Hannah's appearance saved!")

        print("Hannah's appearance saved!")

    def load_appearance(self):

        try:
            with open("hannah_hair.json", "r") as file:
                appearance = json.load(file)

            self.current_hair = appearance["hairstyle"]
            self.current_color = appearance["hair_color"]
            self.current_skin = appearance["skin_color"]
            print("Hannah's saved appearance loaded!")

        except FileNotFoundError:
            print("No saved appearance found. Using defaults.")


hannah_hair = HairCustomizer()
hannah_hair.load_appearance()
hannah_hair.show_hair()
