## 🔍 API Testing
Tested using Postman. Collection is available in:
- `Growthzi_Backend.postman_collection.json`

To test:
1. Open Postman > Import > Select JSON file
2. Run each API:
   - Upload Resume (.pdf/.docx)
   - Translate Content (raw JSON)
   - Get Price (country param)

Environment:  
- Python 3.12  
- Flask + Flask-CORS  
- deep-translator for translations
