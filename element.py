
from pyscript import document

elements = {
    "H": ("Hydrogen", 1),
    "HE": ("Helium", 2),
    "LI": ("Lithium", 3),
    "BE": ("Beryllium", 4),
    "B": ("Boron", 5),
    "C": ("Carbon", 6),
    "N": ("Nitrogen", 7),
    "O": ("Oxygen", 8),
    "F": ("Fluorine", 9),
    "NE": ("Neon", 10),
    "NA": ("Sodium", 11),
    "MG": ("Magnesium", 12),
    "AL": ("Aluminum", 13),
    "SI": ("Silicon", 14),
    "P": ("Phosphorus", 15),
    "S": ("Sulfur", 16),
    "CL": ("Chlorine", 17),
    "AR": ("Argon", 18),
    "K": ("Potassium", 19),
    "CA": ("Calcium", 20)
}

def check_element(event):
    symbol = document.getElementById("symbol").value.strip().upper()
    result = document.getElementById("result")

    if symbol == "":
        result.innerHTML = "<p>Please enter an element symbol.</p>"

    elif symbol in elements:
        name, number = elements[symbol]

        result.innerHTML = f"""
            <h3>{name}</h3>
            <p>Symbol: {symbol}</p>
            <p>Atomic Number: {number}</p>
        """

    else:
        result.innerHTML = """
            <p style="color:red;">
                Element not found. Please enter a valid symbol.
            </p>
        """
