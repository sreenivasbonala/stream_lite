def sequence_length(sequence):
    return len(sequence)

def nucleotide_counts(sequence):

    return {
        "A": sequence.count("A"),
        "T": sequence.count("T"),
        "G": sequence.count("G"),
        "C": sequence.count("C")
    }