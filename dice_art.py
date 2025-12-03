# ASCII art
DICE_ART = {
    1: (
        "┌─────────┐",
        "│         │",
        "│    ●    │",
        "│         │",
        "└─────────┘",
    ),
    2: (
        "┌─────────┐",
        "│  ●      │",
        "│         │",
        "│      ●  │",
        "└─────────┘",
    ),
    3: (
        "┌─────────┐",
        "│  ●      │",
        "│    ●    │",
        "│      ●  │",
        "└─────────┘",
    ),
    4: (
        "┌─────────┐",
        "│  ●   ●  │",
        "│         │",
        "│  ●   ●  │",
        "└─────────┘",
    ),
    5: (
        "┌─────────┐",
        "│  ●   ●  │",
        "│    ●    │",
        "│  ●   ●  │",
        "└─────────┘",
    ),
    6: (
        "┌─────────┐",
        "│  ●   ●  │",
        "│  ●   ●  │",
        "│  ●   ●  │",
        "└─────────┘",
    ),
}
DIE_HEIGHT = len(DICE_ART[1]) # Number of rows: 5
DIE_WIDTH = len(DICE_ART[1][0]) # Number of columns: 11
DIE_FACE_SEPARATOR = " "

class DiceArt: 
    def __init__(self):
        self.dice_faces =[]
        self.dice_faces_rows =[]

    def _get_dice_faces(self, dice_values):
        # Generate a list of dice faces from DICE_ART
        return [DICE_ART[value] for value in dice_values]

    def _generate_dice_face_rows(self, dice_faces, dice_per_row=6):
        # Generate dice face rows, wrapping to multiple rows if necessary
        dice_faces_rows = []

        # Process dice in chunks of dice_per_row
        for row_start in range(0, len(dice_faces), dice_per_row):
            row_end = row_start + dice_per_row
            dice_chunk = dice_faces[row_start:row_end]

            # Generate each row of the current row of dice
            for row_idx in range(DIE_HEIGHT):
                row_components = [die[row_idx] for die in dice_chunk]
                row_sting = DIE_FACE_SEPARATOR.join(row_components)
                dice_faces_rows.append(row_sting)
            
        return dice_faces_rows

    def generate_dice_faces_diagram(self, dice_values):
        # Generate and return the complete ASCII dice diagram
        dice_faces = self._get_dice_faces(dice_values)
        dice_face_row = self._generate_dice_face_rows(dice_faces)

        width = len(dice_face_row[0]) 
        header = "\n" + "You Rolled:".center(width, "~")

        dice_faces_diagram = "\n".join([header] + dice_face_row)
        return dice_faces_diagram