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

    def show_hair(self):
        print("Hannah's current hairstyle:", self.current_hair)
        print("Hannah's current hair color:", self.current_color)


    def save_appearance(self):

        appearance = {
            "character": "Hannah",
            "hairstyle": self.current_hair,
            "hair_color": self.current_color
        }

        with open("hannah_hair.json", "w") as file:
            json.dump(appearance, file, indent=4)

        print("Hannah's appearance saved!")



hannah_hair = HairCustomizer()
hannah_hair.change_hair("Long Black")
hannah_hair.change_color("White")
hannah_hair.show_hair()
hannah_hair.save_appearance()


