from Bio import Entrez, SeqIO
from Bio.SeqUtils import gc_fraction
from Bio import Align
import matplotlib.pyplot as plt

# function for fetching
def fetch_sequence(accession_id, email):
    Entrez.email = email
    with Entrez.efetch(db="nucleotide", id=accession_id, rettype="fasta", retmode="text") as handle:
        record = SeqIO.read(handle, "fasta")
    return record

def analyze_protein(dna_sequence):
    """Translates DNA to Protein and handles stop codons."""
    # DNA -> Protein
    protein = dna_sequence.translate(to_stop=True)
    return protein

def run_alignment(seq1, seq2):
    """Aligns two sequences and returns the top score."""
    aligner = Align.PairwiseAligner()
    alignments = aligner.align(seq1, seq2)
    return alignments.score

if __name__ == "__main__":
    # 1. Fetch
    record = fetch_sequence("NM_000546", "your-email@gmail.com")
    dna_seq = record.seq
    
    # 2. Analyze
    protein_seq = analyze_protein(dna_seq)
    print(f"Protein Length: {len(protein_seq)} amino acids")
    
    # 3. Simulate Mutation & Align
    # Create a 'mutant' by changing the first 50 bases
    mutant_dna = "A" * 50 + dna_seq[50:1000]
    score = run_alignment(dna_seq[:1000], mutant_dna)
    print(f"Alignment Score: {score}")

    # 4. Plot GC Content
    window = 100
    gc_values = [gc_fraction(dna_seq[i:i+window]) * 100 for i in range(0, len(dna_seq)-window, window)]
    plt.plot(gc_values)
    plt.title("GC Content (Sliding Window)")
    plt.show()
