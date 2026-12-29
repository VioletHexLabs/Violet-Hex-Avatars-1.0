
import json
from pathlib import Path


class CharacterBody:

    def __init__(self):

        # Character identity
        self.name = "Hannah"
        self.height = 1.7018
        self.build = "Slim"
        self.style = "Anime-inspired human"

        # Body measurements in metres
        self.body = {

            "head_height": 0.235,
            "neck_length": 0.095,

            "shoulder_width": 0.38,
            "chest_width": 0.31,
            "waist_width": 0.27,
            "hip_width": 0.36,

            "torso_length": 0.51,

            "upper_arm_length": 0.30,
            "forearm_length": 0.27,

            "upper_leg_length": 0.42,
            "lower_leg_length": 0.41,

            "hand_length": 0.17,
            "foot_length": 0.24
        }

        # Hand specifications
        self.hands = {
            "fingers_per_hand": 5,
            "thumbs_per_hand": 1,
            "finger_joints": 3,
            "thumb_joints": 2,
            "separate_fingernails": True,
            "animation_ready": True
        }

        # Foot specifications
        self.feet = {
            "toes_per_foot": 5,
            "separate_toes": True
        }

        # Appearance
        self.skin_color = "#70452F"

    def export_blueprint(self):

        blueprint = {

            "name": self.name,
            "height_m": self.height,
            "build": self.build,
            "style": self.style,

            "units": "metres",

            "body": self.body,
            "hands": self.hands,
            "feet": self.feet,

            "skin_color": self.skin_color
        }

        file_path = Path(__file__).with_name(
            "hannah_body.json"
        )

        with open(file_path, "w") as file:

            json.dump(
                blueprint,
                file,
                indent=4
            )

        print("Hannah Body Blueprint v2.0")
        print("--------------------------")
        print("Name:", self.name)
        print("Height:", self.height, "metres")
        print("Build:", self.build)
        print("Body measurements:", len(self.body))
        print("Fingers per hand:", self.hands["fingers_per_hand"])
        print("Toes per foot:", self.feet["toes_per_foot"])
        print("Blueprint saved:", file_path.name)


hannah = CharacterBody()
hannah.export_blueprint()

