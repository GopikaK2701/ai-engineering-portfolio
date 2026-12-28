
# def merge_splits(parts, chunk_size):
#     chunks = []
#     current_chunk = ""

#     for part in parts:
#         if len(current_chunk + " " + part) <= chunk_size:
#             if current_chunk:
#                 current_chunk += " "
#             current_chunk += part
#         else:
#             if current_chunk:
#                 chunks.append(current_chunk)
#             current_chunk = part

#     if current_chunk:
#         chunks.append(current_chunk)

#     return chunks


# def recursive_split(text, chunk_size, separators):

#     # Base case
#     if len(text) <= chunk_size:
#         return [text.strip()]

#     # Find the first available separator
#     selected_separator = None

#     for separator in separators:
#         if separator and separator in text:
#             selected_separator = separator
#             break

#     # Character-level fallback
#     if selected_separator is None:
#         return [
#             text[i:i + chunk_size]
#             for i in range(0, len(text), chunk_size)
#         ]

#     # Keep the remaining separators for further splitting
#     remaining_separators = separators[
#         separators.index(selected_separator) + 1:
#     ]

#     # Split the text
#     if selected_separator == ".":
#         parts = [
#             part + "."
#             for part in text.split(".")
#             if part.strip()
#         ]
#     else:
#         parts = text.split(selected_separator)
#     parts = [part.strip() for part in parts if part.strip()]

#     chunks = []

#     for part in parts:
#         if len(part) > chunk_size:
#             smaller_chunks = recursive_split(
#                 part,
#                 chunk_size,
#                 remaining_separators
#             )
#             chunks.extend(smaller_chunks)
#         else:
#             chunks.append(part)

#     if selected_separator == "\n\n":
#        return chunks
#     return merge_splits(chunks, chunk_size)


# # Test document
# document = """Customers can request refunds subject to company policy.

# Refund requests are reviewed by the support team. Customers should provide their order details.

# Damaged products may be considered for replacement after review.

# Payment-related issues should be reported to customer support."""


# # Execute recursive splitting
# chunks = recursive_split(
#     document,
#     chunk_size=60,
#     separators=["\n\n", "\n", ".", " ", ""]
# )

# # Display results
# for index, chunk in enumerate(chunks, start=1):
#     print(f"Chunk {index}: {chunk}")
#     print("Length:", len(chunk))
#     print()


text = "Payment-related issues should be reported to customer support."
chunk_size = 60

words = text.split()
chunks = []
current_chunk = ""

for word in words:
    if len(current_chunk + " " + word) <= chunk_size:
        if current_chunk:
            current_chunk += " "
        current_chunk += word
    else:
        chunks.append(current_chunk)
        current_chunk = word

if current_chunk:
    chunks.append(current_chunk)

print(chunks)