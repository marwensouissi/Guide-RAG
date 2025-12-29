import sys
import os

# Ensure the current directory is in the python path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from rag.rag_chain import RAGChain

def main():
    print("==========================================")
    print("       Quran RAG - Spiritual Guide        ")
    print("==========================================")
    
    try:
        chain = RAGChain()
    except Exception as e:
        print(f"Error initializing Application: {e}")
        print("Tip: Did you run 'python embeddings/build_index.py'?")
        return

    print("\nShare your feeling (or type 'exit' to quit):")
    
    while True:
        try:
            user_input = input("\n> ")
            if user_input.lower() in ['exit', 'quit', 'q']:
                print("Peace be upon you.")
                break
            
            if not user_input.strip():
                continue

            response = chain.run(user_input)
            print("\n------------------------------------------")
            print("Guide:")
            print(response)
            print("------------------------------------------")
            
        except KeyboardInterrupt:
            print("\nExiting...")
            break
        except Exception as e:
            print(f"An error occurred: {e}")

if __name__ == "__main__":
    main()
