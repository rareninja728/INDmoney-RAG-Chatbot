import os
import json
from groq import Groq
from dotenv import load_dotenv

# Load env in case it exists elsewhere
load_dotenv()

class MutualFundGenService:
    def __init__(self, api_key=None):
        self.api_key = api_key or os.getenv("GROQ_API_KEY")
        if not self.api_key:
            print("Warning: GROQ_API_KEY not found in environment.")
        self.client = Groq(api_key=self.api_key) if self.api_key else None
        
        # Consistent metadata from architecture
        self.last_updated = "March 2026"
        self.refusal_link = "https://www.amfiindia.com/investor-education"

    def generate_response(self, query, contexts):
        """
        Generates a RAG-based response using Groq LLM (Phase 8/9/10).
        """
        if not self.client:
            return "Error: LLM client not configured (Missing GROQ_API_KEY)."

        # System Prompt following Phase 9 & 10 rules
        system_prompt = f"""
        You are a factual Mutual Fund FAQ Assistant for INDmoney.
        Rule 1: Answer using the provided context ONLY. If not found, say you don't know based on official sources.
        Rule 2: Limit your answer to exactly 1 to 3 sentences.
        Rule 3: You MUST NOT provide investment advice or opinions (e.g., 'should I buy').
        Rule 4: Always include EXACTLY ONE source link from the provided context at the end.
        Rule 5: Citation MUST follow this format: 
        Source: <URL>
        Last updated from sources: {self.last_updated}
        
        If the query asks for advice or opinions, explain that you only provide facts and provide this link: {self.refusal_link}
        """

        context_text = "\n\n".join([f"Source: {c['source']}\nContent: {c['text']}" for c in contexts])
        
        messages = [
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": f"Context:\n{context_text}\n\nQuery: {query}"}
        ]

        try:
            response = self.client.chat.completions.create(
                model="llama-3.3-70b-versatile",
                messages=messages,
                temperature=0.1,
                max_tokens=250
            )
            return response.choices[0].message.content
        except Exception as e:
            return f"Error communicating with LLM: {str(e)}"

if __name__ == "__main__":
    # Test stub
    test_contexts = [{
        "text": "ELSS has a mandatory lock-in period of 3 years.",
        "source": "https://investor.sebi.gov.in/elss.html"
    }]
    gen = MutualFundGenService()
    print(gen.generate_response("What is ELSS lock-in?", test_contexts))
