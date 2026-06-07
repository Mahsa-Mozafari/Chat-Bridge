import json
from datetime import datetime

class ChatHistoryBridge:
    def __init__(self):
       
        self.standardized_history = []

    def add_message(self, sender, text):
        message = {
            "sender": sender, 
            "text": text,
            "timestamp": datetime.now().isoformat()
        }
        self.standardized_history.append(message)
        print(f"[{sender.upper()}] Added to history.")

    def save_to_file(self, filename="chat_context.json"):
        with open(filename, 'w', encoding='utf-8') as f:
            json.dump(self.standardized_history, f, ensure_ascii=False, indent=4)
        print(f"Chat saved to {filename}")

if __name__ == "__main__":
    bridge = ChatHistoryBridge()
    
    bridge.add_message("user", "سلام! من میخوام این پروژه رو شروع کنم.")
    bridge.add_message("ai", "سلام! ایده فوق‌العاده‌ای هست. بیا قدم به قدم بریم جلو.")
    
    bridge.add_message("user", "میخوام ذخیره‌اش کنم.")
    bridge.save_to_file()