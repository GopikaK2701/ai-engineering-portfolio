document = """Customers can request refunds subject to company policy.
Refund requests are reviewed by the support team.
Customers should provide their order details."""



sentences = document.split(".")

chunks = []

for sentence in sentences:
    if sentence.strip():
        chunks.append(sentence.strip())



def create_overlap_chunks(chunks, overlap):

    # Validate overlap
    if overlap < 0:
        raise ValueError("Overlap cannot be negative.")

    overlap_chunks = []

    for i in range(len(chunks)):

        if i == 0:
            overlap_chunks.append(chunks[i])

        else:
            previous_words = chunks[i - 1].split()

            # Check overlap size
            if overlap > len(previous_words):
                raise ValueError(
                    "Overlap cannot exceed the previous chunk's word count."
                )

            overlap_text = " ".join(previous_words[-overlap:])

            new_chunk = overlap_text + ". " + chunks[i]

            overlap_chunks.append(new_chunk)

    return overlap_chunks


# Test the function
result = create_overlap_chunks(chunks, 2)

for index, chunk in enumerate(result, start=1):
    print(f"Chunk {index}: {chunk}")
