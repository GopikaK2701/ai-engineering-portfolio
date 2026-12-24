
import ollama
import json

complaint = input("Enter customer complaint: ")

prompt = f"""
You are an AI customer support assistant.

Analyze this complaint:
{complaint}

STRICT OUTPUT RULES:
- Return exactly one JSON object.
- Do not include explanations or Markdown.
- Use double quotes.
- Include exactly four fields:
  issue, category, sentiment, response.
- Do not include an id field.
- Do not include any fields other than the four specified fields.
- Describe the issue clearly using a short phrase.
- Do not use vague single words when a more descriptive phrase is available.

Category must be exactly one of:
Delivery, Refund, Replacement, Payment, Product Information.

Classification rules:
- Delivery: Questions about shipping or order arrival.
- Refund: Requests to return money.
- Replacement: Requests to replace damaged or defective products.
- Payment: Questions about payments or transactions.
- Product Information: Questions about product features or details.

Choose the category that best matches the customer's main request.

Sentiment must be exactly one of:
Positive, Neutral, Negative.

Response rules:
- Acknowledge the customer's problem.
- Apologize for the inconvenience.
- Never approve or reject a refund or replacement.
- Never mention company policies unless provided.
- Never invent restrictions, decisions, or guarantees.
- Do not say that the company cannot process a request.
- Only say that the support team can review the request.
- Keep the response to 2 sentences.


Your entire response must be one JSON object containing exactly four keys.
"""

response = ollama.chat(
    model="llama3.2:1b",
    messages=[
        {"role": "user", "content": prompt}
    ],
    format="json"
)

ai_text = response["message"]["content"]
print("\nRaw AI Response:")
print(repr(ai_text))


try:
    cleaned_text = ai_text.strip()
    result = json.loads(cleaned_text)

    required_fields = [
        "issue",
        "category",
        "sentiment",
        "response"
    ]

    for field in required_fields:
        if field not in result:
            raise KeyError(field)

    for field in required_fields:
        if not isinstance(result[field], str) or not result[field].strip():
            raise ValueError(f"Invalid or empty field: {field}")

    if set(result.keys()) != set(required_fields):
        raise ValueError("Unexpected fields in AI response.")

    allowed_sentiments = ["Positive", "Neutral", "Negative"]

    if result["sentiment"] not in allowed_sentiments:
        raise ValueError("Invalid sentiment returned by AI.")

    allowed_categories = [
        "Delivery",
        "Refund",
        "Replacement",
        "Payment",
        "Product Information"
    ]

    if result["category"] not in allowed_categories:
        raise ValueError("Invalid category returned by AI.")

    print("\nIssue:", result["issue"])
    print("Category:", result["category"])
    print("Sentiment:", result["sentiment"])
    print("Response:", result["response"])

except json.JSONDecodeError:
    print("Error: AI returned invalid JSON.")

except KeyError as error:
    print("Error: Missing field:", error)

except ValueError as error:
    print("Validation error:", error)
