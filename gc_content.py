def calculate_gc(sequence):

    if len(sequence) == 0:
        return 0

    gc = sequence.count("G") + sequence.count("C")

    return (gc / len(sequence)) * 100