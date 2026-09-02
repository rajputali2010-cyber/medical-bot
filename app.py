import pypdf
from groq import Groq
import streamlit as st

st.set_page_config(page_title="Medical Report Explainer", page_icon="👍")
st.title("Medical Report Explainer Bot")

uploaded_file = st.file_uploader(
    "Apni medical report pdf yahan upload kren", type=["pdf"]
)

report_text = ""

if uploaded_file is not None:
  try:
    reader = pypdf.PdfReader(uploaded_file)
    report_text = ""

    for page in reader.pages:
      report_text += page.extract_text()

    st.success("report kamyabi se read hogai hai!")

    # PDF ka text screen par show karne ke liye
    st.write("### Extracted Text:")
    st.write(report_text)

    st.write("---")

    # AI se sawal poochne ke liye box
    user_question = st.text_input("Apni report ke mutabiq koi bhi sawal poochein:")

    if user_question:
      with st.spinner("AI jawab dhoond raha hai..."):
        # Yahan apni asli Groq API key likhein
        client = Groq(api_key=st.secrets["GROQ_API_KEY"])

        chat_completion = client.chat.completions.create(
            model="llama-3.1-70b-versatile",
            messages=[
                {
                    "role": "system",
                    "content": (
                        "Aap ek expert doctor hain. Di gayi medical report ko"
                        " aam insaan ki zuban mein aasan karke samjhayein. Aapko"
                        " sirf aur sirf aam bol chaal ki saaf Roman Urdu mein"
                        " jawab dena hai. Kisi bhi qisam ke Hindi alfaaz (jaise"
                        " samasya ya janch wagaira) ka istemal bilkul nahi karna hai."
                    ),
                },
                {
                    "role": "user",
                    "content": (
                        f"Report ka text yeh hai: {report_text}\n\nSawal yeh"
                        f" hai: {user_question}"
                    ),
                },
            ],
        )

        st.write("### AI ka Jawab:")
        st.write(chat_completion.choices[0].message.content)

  except Exception as e:
    st.error(f"pdf parhney main koi msla howa he: {e}")
