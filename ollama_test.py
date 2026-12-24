import ollama
import json

complaint = input("Enter customer complaint: ")

prompt = f"""
You are an AI customer support assistant.

Analyze this complaint:
{complaint}

Return only JSON with exactly four fields:
issue, category, sentiment, response.

Keep the response concise.
"""

response = ollama.chat(
    model="llama3.2:1b",
    messages=[
        {
            "role": "user",
            "content": prompt
        }
    ]
)

ai_text = response["message"]["content"] 



try:
    result = json.loads(ai_text)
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
        raise ValueError("Unexpected or missing fields in AI response.")
    
    
    
    allowed_sentiments = ["Positive", "Neutral", "Negative"]
    
    if result["sentiment"].capitalize() not in allowed_sentiments:
        print("Warning: Invalid sentiment returned by AI.")
    else:
        result["sentiment"] = result["sentiment"].capitalize()
    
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