import os
import logging
from flask import Flask, request, Response
from twilio.twiml.voice_response import VoiceResponse, Gather
import openai
from dotenv import load_dotenv

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

# Load environment variables
load_dotenv()

# Validate required environment variables
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
if not OPENAI_API_KEY:
    logger.error("OPENAI_API_KEY not found in environment variables!")
    raise ValueError("OPENAI_API_KEY must be set in .env file")

# Initialize Flask app
app = Flask(__name__)

# Initialize OpenAI client
try:
    openai_client = openai.OpenAI(api_key=OPENAI_API_KEY)
    logger.info("OpenAI client initialized successfully")
except Exception as e:
    logger.error(f"Failed to initialize OpenAI client: {e}")
    raise

@app.route("/", methods=["GET"])
def health_check():
    """Health check endpoint for monitoring"""
    return {"status": "healthy", "service": "AI Calling App"}, 200

@app.route("/twilio", methods=["POST"])
def twilio_webhook():
    """Handles incoming Twilio calls and initiates speech recognition"""
    try:
        response = VoiceResponse()

        # Welcome message on first call
        gather = Gather(
            input="speech",
            action="/twilio-process",
            timeout=5,
            language="en-US",
            speech_timeout="auto"
        )
        gather.say("Hello! I'm your AI assistant. How can I help you today?")
        response.append(gather)

        # Fallback if no input detected
        response.say("I didn't hear anything. Please call back when you're ready.")

        logger.info("Twilio webhook called - waiting for user speech")
        return Response(str(response), mimetype="text/xml")

    except Exception as e:
        logger.error(f"Error in twilio_webhook: {e}")
        response = VoiceResponse()
        response.say("Sorry, there was an error. Please try calling again.")
        return Response(str(response), mimetype="text/xml")

@app.route("/twilio-process", methods=["POST"])
def process_speech():
    """Processes speech input from Twilio and generates AI responses"""
    try:
        response = VoiceResponse()

        # Get caller's speech input
        user_speech = request.form.get("SpeechResult", "").strip()
        confidence = request.form.get("Confidence", "N/A")

        logger.info(f"User said: '{user_speech}' (Confidence: {confidence})")

        if not user_speech:
            logger.warning("No speech detected from user")
            gather = Gather(
                input="speech",
                action="/twilio-process",
                timeout=5,
                language="en-US"
            )
            gather.say("I couldn't hear you clearly. Could you please repeat that?")
            response.append(gather)
            response.say("Goodbye!")
            return Response(str(response), mimetype="text/xml")

        # Generate AI response
        ai_response = get_ai_response(user_speech)

        # Send AI response back to caller
        gather = Gather(
            input="speech",
            action="/twilio-process",
            timeout=5,
            language="en-US"
        )
        gather.say(ai_response)
        gather.say("Is there anything else I can help you with?")
        response.append(gather)

        # End conversation if no further input
        response.say("Thank you for calling. Goodbye!")

        return Response(str(response), mimetype="text/xml")

    except Exception as e:
        logger.error(f"Error in process_speech: {e}")
        response = VoiceResponse()
        response.say("Sorry, I encountered an error processing your request. Please try again.")
        return Response(str(response), mimetype="text/xml")

def get_ai_response(user_text):
    """Generates AI response using OpenAI GPT-4"""
    try:
        logger.info(f"Requesting AI response for: '{user_text}'")

        response = openai_client.chat.completions.create(
            model="gpt-4-turbo",
            messages=[
                {
                    "role": "system",
                    "content": "You are a helpful AI assistant answering phone calls. "
                               "Keep responses concise (under 50 words) and conversational. "
                               "Speak naturally as if talking on the phone."
                },
                {"role": "user", "content": user_text}
            ],
            max_tokens=150,
            temperature=0.7
        )

        ai_message = response.choices[0].message.content.strip()
        logger.info(f"AI response generated: '{ai_message}'")
        return ai_message

    except openai.APIError as e:
        logger.error(f"OpenAI API error: {e}")
        return "I'm having trouble connecting to my brain right now. Could you try again in a moment?"

    except openai.RateLimitError as e:
        logger.error(f"OpenAI rate limit exceeded: {e}")
        return "I'm a bit overwhelmed with requests right now. Please try again shortly."

    except Exception as e:
        logger.error(f"Unexpected error in get_ai_response: {e}")
        return "Sorry, I had trouble processing that. Could you please rephrase your question?"

if __name__ == "__main__":
    # Get port from environment variable (for deployment) or use 5000
    port = int(os.getenv("PORT", 5000))
    debug_mode = os.getenv("FLASK_ENV") == "development"

    logger.info(f"Starting Flask app on port {port} (debug={debug_mode})")
    app.run(host="0.0.0.0", port=port, debug=debug_mode)
