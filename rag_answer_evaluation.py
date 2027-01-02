
# Day 26 - RAG Answer Evaluation

question = "What is the delivery time?"

retrieved_context = """
Orders are usually delivered within 5 to 7 business days.
"""

generated_answer = """
Orders are usually delivered within 5 to 7 business days.
"""

expected_answer = """
Orders are delivered within 5 to 7 business days.
"""

print("Question:")
print(question)

print("\nRetrieved Context:")
print(retrieved_context)

print("\nGenerated Answer:")
print(generated_answer)

print("\nExpected Answer:")
print(expected_answer)


# Basic Faithfulness Check

if (
    "5 to 7 business days" in retrieved_context
    and "5 to 7 business days" in generated_answer
):
    print("\nFaithfulness: PASS")
    print("The answer is supported by the retrieved context.")
else:
    print("\nFaithfulness: FAIL")
    print("The answer may not be supported by the retrieved context.")

# Basic Answer Relevance Check

if "delivery" in question.lower() and (
    "delivered" in generated_answer.lower()
    or "delivery" in generated_answer.lower()
):
    print("\nAnswer Relevance: PASS")
    print("The answer addresses the delivery question.")
else:
    print("\nAnswer Relevance: FAIL")
    print("The answer may not address the question.")


# Basic Answer Correctness Check

if "5 to 7 business days" in generated_answer.lower():
    print("\nAnswer Correctness: PASS")
    print("The generated answer matches the expected information.")
else:
    print("\nAnswer Correctness: FAIL")
    print("The generated answer does not match the expected information.")
