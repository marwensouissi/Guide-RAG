import json
import os
import urllib.request
import ssl

def download_quran_json():
    url = "https://raw.githubusercontent.com/risan/quran-json/master/dist/quran_en.json"
    output_path = os.path.join("data", "quran_en.json")
    
    print(f"Downloading Quran JSON from {url}...")
    
    # Create an unverified context to avoid SSL errors on some systems
    ctx = ssl.create_default_context()
    ctx.check_hostname = False
    ctx.verify_mode = ssl.CERT_NONE

    try:
        with urllib.request.urlopen(url, context=ctx) as response:
            data = response.read().decode('utf-8')
            
            # Parse JSON to verify structure
            json_data = json.loads(data)
            
            # Save to file
            with open(output_path, "w", encoding="utf-8") as f:
                json.dump(json_data, f, indent=2)
                
            print(f"Successfully saved to {output_path}")
            print(f"Number of verses/items: {len(json_data)}")
            
    except Exception as e:
        print(f"Error downloading data: {e}")

if __name__ == "__main__":
    download_quran_json()
