# 📞 AI Voice Calling App

🚀 An **AI-powered voice assistant** that interacts with callers over the phone using **Twilio for calls** and **OpenAI GPT-4 for intelligent responses**.

---

## **🛠️ Features**

✅ **Real-time AI Conversations** - AI answers user queries on live calls
✅ **Twilio Integration** - Handles voice calls & speech recognition
✅ **OpenAI GPT-4** - Generates intelligent, conversational responses
✅ **Continuous Conversation** - Multi-turn dialogues with natural flow
✅ **Production-Ready** - Error handling, logging, and deployment configs
✅ **Easy Deployment** - Deploy to Render, Railway, or Heroku in minutes

---

## **📌 Tech Stack**

| Technology | Purpose |
|------------|---------|
| **Python 3.12+** | Backend language |
| **Flask** | Web framework for handling Twilio webhooks |
| **Twilio API** | Phone call management & speech-to-text |
| **OpenAI GPT-4** | AI-powered response generation |
| **Gunicorn** | Production WSGI server |
| **python-dotenv** | Environment variable management |

---

## **🔧 Installation & Setup**

### **1️⃣ Clone the Repository**

```bash
git clone https://github.com/mjdares/AI_CALLING_APP.git
cd AI_CALLING_APP
```

### **2️⃣ Create Virtual Environment**

```bash
# Windows
python -m venv venv
venv\Scripts\activate

# macOS/Linux
python3 -m venv venv
source venv/bin/activate
```

### **3️⃣ Install Dependencies**

```bash
pip install -r requirements.txt
```

### **4️⃣ Configure Environment Variables**

Create a `.env` file in the project root:

```bash
cp .env.example .env
```

Edit `.env` and add your OpenAI API key:

```env
OPENAI_API_KEY=sk-proj-your-actual-api-key-here
FLASK_ENV=development
```

**Get your OpenAI API key:** https://platform.openai.com/api-keys

### **5️⃣ Run the Application Locally**

```bash
python main.py
```

The app will run on `http://localhost:5000`

---

## **📱 Twilio Setup**

### **1️⃣ Create a Twilio Account**

- Sign up at [Twilio](https://www.twilio.com/try-twilio)
- Get a phone number with voice capabilities

### **2️⃣ Configure Webhook URL**

**For Local Testing (using ngrok):**

```bash
# Install ngrok from https://ngrok.com/
ngrok http 5000
```

Copy the HTTPS URL (e.g., `https://abc123.ngrok.io`) and configure in Twilio:

- Go to Twilio Console → Phone Numbers → Your Number
- Under "Voice & Fax", set:
  - **A CALL COMES IN:** Webhook → `https://your-ngrok-url.ngrok.io/twilio`
  - **Method:** HTTP POST

**For Production:**

Replace the ngrok URL with your deployed app URL (e.g., `https://yourapp.onrender.com/twilio`)

---

## **🚀 Deployment**

### **Option 1: Deploy to Render (Recommended)**

1. Create account at [Render.com](https://render.com/)
2. Click "New +" → "Web Service"
3. Connect your GitHub repository
4. Configure:
   - **Build Command:** `pip install -r requirements.txt`
   - **Start Command:** `gunicorn main:app`
   - **Environment Variables:** Add `OPENAI_API_KEY`
5. Click "Create Web Service"

### **Option 2: Deploy to Railway**

1. Create account at [Railway.app](https://railway.app/)
2. Click "New Project" → "Deploy from GitHub repo"
3. Select your repository
4. Add environment variable: `OPENAI_API_KEY`
5. Railway auto-detects Python and deploys

### **Option 3: Deploy to Heroku**

```bash
# Install Heroku CLI
heroku login
heroku create your-app-name

# Set environment variables
heroku config:set OPENAI_API_KEY=your-key-here

# Deploy
git push heroku main
```

---

## **🧪 Testing the Application**

### **Test Health Endpoint**

```bash
curl http://localhost:5000/
# Response: {"status": "healthy", "service": "AI Calling App"}
```

### **Test Call Flow**

1. Start the application locally
2. Run ngrok: `ngrok http 5000`
3. Configure Twilio webhook with ngrok URL
4. Call your Twilio number
5. Speak your question
6. AI responds!

---

## **📂 Project Structure**

```
AI_CALLING_APP/
├── main.py                 # Main Flask application
├── requirements.txt        # Python dependencies
├── .env.example           # Environment variable template
├── .env                   # Your actual environment variables (not in git)
├── .gitignore            # Git ignore rules
├── Procfile              # Heroku deployment config
├── railway.json          # Railway deployment config
├── Readme.md             # This file
└── PROJECT_DETAILS.md    # Comprehensive project documentation
```

---

## **🔒 Security Notes**

- ⚠️ Never commit `.env` file to Git
- ⚠️ Keep API keys secret
- ✅ Use environment variables for all sensitive data
- ✅ Enable rate limiting in production
- ✅ Monitor API usage to prevent unexpected costs

---

## **📊 Monitoring & Logs**

The application includes built-in logging:

```python
# Logs show:
- Incoming calls
- User speech input
- AI responses generated
- Errors and exceptions
```

View logs:
- **Local:** Check terminal output
- **Render:** Dashboard → Logs tab
- **Railway:** Dashboard → Deployments → Logs
- **Heroku:** `heroku logs --tail`

---

## **🐛 Troubleshooting**

**Issue:** "OPENAI_API_KEY not found"
**Solution:** Ensure `.env` file exists with valid API key

**Issue:** Twilio webhook not working
**Solution:** Check webhook URL is HTTPS and publicly accessible

**Issue:** AI not responding
**Solution:** Check OpenAI API key is valid and has credits

**Issue:** App crashes on deployment
**Solution:** Check logs for errors, ensure all environment variables are set

---

## **📝 License**

MIT License - feel free to use this project for learning or commercial purposes.

---

## **👨‍💻 Author**

**mjdares**
GitHub: [@mjdares](https://github.com/mjdares)

---

## **🤝 Contributing**

Contributions welcome! Please feel free to submit a Pull Request.

---

## **⭐ Show Your Support**

Give a ⭐️ if this project helped you!
