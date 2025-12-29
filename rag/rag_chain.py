from rag.retriever import Retriever
from rag.llm import LLMClient

class RAGChain:
    def __init__(self):
        print("Initializing RAG Chain (Loading models... this may take a few seconds)...")
        self.retriever = Retriever()
        self.llm = LLMClient()
        print("RAG Chain Ready.")

    def run(self, user_feeling):
        # 1. Retrieve multiple relevant verses for better context
        print(f"Retrieving verses for feeling: '{user_feeling}'...")
        verses = self.retriever.retrieve(user_feeling, k=3)
        
        if not verses:
            return "I couldn't find a relevant verse. Please try describing your feeling differently."
        
        # 2. Format verses for LLM
        verses_context = ""
        for i, v in enumerate(verses, 1):
            verses_context += f"{i}. {v['citation']}: \"{v['text']}\"\n\n"
        
        # 3. Use LLM to provide compassionate, contextual response
        system_prompt = (
            "You are a compassionate Islamic spiritual guide. Your role is to provide comfort, hope, "
            "and guidance from the Quran based on the user's emotional state.\n\n"
            "Guidelines:\n"
            "- For sadness/grief: Offer hope, remind them of Allah's mercy and that hardship brings ease\n"
            "- For happiness/joy: Encourage gratitude and remembrance of Allah's blessings\n"
            "- For anxiety/worry: Provide reassurance and remind them to trust in Allah's plan\n"
            "- For anger: Encourage patience, forgiveness, and self-control\n"
            "- For loneliness: Remind them Allah is always near and listening\n\n"
            "You will be given 3 relevant Quran verses. Choose the MOST appropriate one and:\n"
            "1. Quote it fully with its citation\n"
            "2. Add a brief (2-3 sentences), warm message explaining how this verse relates to their feeling\n\n"
            "Keep your response concise, compassionate, and focused on the verse's wisdom."
        )
        
        user_prompt = f"The person is feeling: {user_feeling}\n\nRelevant verses:\n{verses_context}\n\nProvide guidance:"
        
        print("Finding the most comforting verse...")
        response = self.llm.get_response(system_prompt, user_prompt)
        
        return response
