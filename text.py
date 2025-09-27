import requests
import json

def send_sms_textbelt(to_number, message, use_free_key=True):
    url = "https://textbelt.com/text"
    
    payload = {
        "phone": to_number,  # Ví dụ: +849xxxxxxxxx
        "message": message,
        "key": "textbelt" if use_free_key else "your_self_hosted_key"  # Free key cho test
    }
    
    try:
        response = requests.post(url, data=payload)
        result = response.json()
        
        if result.get("success"):
            return f"Tin nhắn gửi thành công! Quota còn: {result.get('quotaRemaining', 'N/A')}"
        else:
            return f"Lỗi: {result.get('message', 'Không xác định')}"
            
    except Exception as e:
        return f"Lỗi kết nối: {str(e)}"

def main():
    recipient = input("Nhập số điện thoại (+84xxxxxxxxx): ")
    msg = input("Nhập nội dung: ")
    
    result = send_sms_textbelt(recipient, msg)
    print(result)

if __name__ == "__main__":
    main()