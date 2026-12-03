import json, sys

sys.stdout.reconfigure(encoding='utf-8')

with open('C:/Users/sanjn/.gemini/antigravity/brain/fe413c8b-6868-4bca-8e58-5c2cff5f307f/.system_generated/logs/transcript.jsonl', 'r', encoding='utf-8') as f:
    for line in f:
        data = json.loads(line)
        if data.get('type') == 'USER_INPUT':
            txt = data.get('content', '')
            if any(k in txt for k in ['CHAPTER 4', 'CHAPTER 5', 'PART B']):
                print("=== USER PROMPT ===")
                print(txt[:400])
                print("...\n")
