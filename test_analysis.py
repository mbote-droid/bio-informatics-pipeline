from Bio.Seq import Seq
from main import analyze_protein

def test_translation():
    # Create a tiny piece of DNA
    dna = Seq("ATGGCC") 
    # Use the function to translate it
    protein = analyze_protein(dna)
    # Check if it correctly became "MA" (Methionine-Alanine)
    assert str(protein) == "MA"
