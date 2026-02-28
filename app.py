YOUR_API_KEY = "ed088ea74a4c4168bfe765ab3e78b8b3"

from pageindex import PageIndexClient
import time
 
pi_client = PageIndexClient(api_key=YOUR_API_KEY)


result = pi_client.submit_document("NewsSumm.pdf")
doc_id = result["doc_id"]
print(doc_id)

import time

while True:
    status = pi_client.get_document(doc_id)["status"]
    print("Current status:", status)

    if status == "completed":
        print("File processing completed ✅")
        break

    time.sleep(5)  


response = pi_client.chat_completions(
    messages=[{"role": "user", "content": "Linguistic uniqueness"}],
    doc_id= doc_id
)
 
print(response["choices"][0]["message"]["content"])