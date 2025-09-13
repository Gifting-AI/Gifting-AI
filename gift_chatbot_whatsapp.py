
import streamlit as st
import openai
from twilio.rest import Client

# Set your API keys here
openai.api_key = "your-openai-api-key"
twilio_sid = "your-twilio-account-sid"
twilio_auth_token = "your-twilio-auth-token"
twilio_whatsapp_number = "whatsapp:+14155238886"  # Twilio sandbox number

# Initialize Twilio client
client = Client(twilio_sid, twilio_auth_token)

# Streamlit app title
st.title("🎁 AI Gift Suggestion Chatbot with WhatsApp")

# Occasion filter
occasion = st.selectbox("Select the occasion:", [
    "Birthday", "Anniversary", "Graduation", "Thank You", "Get Well Soon", "Just Because"
])

# User input
user_input = st.text_input("Describe the recipient (e.g., age, interests, relationship):")
whatsapp_number = st.text_input("Enter your WhatsApp number (e.g., +91XXXXXXXXXX):")

# Function to get multiple gift suggestions from OpenAI
def get_gift_suggestions(user_input, occasion):
    prompt = f"""
    You are a creative gifting assistant. Based on the following input, suggest 3 personalized gift ideas for the occasion '{occasion}':
    "{user_input}"
    Format the response as a numbered list.
    """

    response = openai.ChatCompletion.create(
        model="gpt-4",
        messages=[
            {"role": "system", "content": "You are a helpful and imaginative gifting assistant."},
            {"role": "user", "content": prompt}
        ],
        temperature=0.7,
        max_tokens=300
    )

    return response['choices'][0]['message']['content']

# Send WhatsApp message
def send_whatsapp_message(to_number, message):
    client.messages.create(
        body=message,
        from_=twilio_whatsapp_number,
        to=f"whatsapp:{to_number}"
    )

# Display suggestions and send via WhatsApp
if user_input and whatsapp_number:
    suggestions = get_gift_suggestions(user_input, occasion)
    st.markdown("### 🎁 Suggested Gifts:")
    st.write(suggestions)

    try:
        send_whatsapp_message(whatsapp_number, f"Here are your gift suggestions for {occasion}:
{suggestions}")
        st.success("Gift suggestions sent to your WhatsApp!")
    except Exception as e:
        st.error(f"Failed to send WhatsApp message: {e}")
