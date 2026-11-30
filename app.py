
import streamlit as st
import sqlite3
from datetime import date
from reminder import get_reminder_settings, get_reminder_message

import io
import re
import tempfile
import os
from dotenv import load_dotenv
import os
from gnani.stt import GnaniSTTClient
from gtts import gTTS

load_dotenv()

GNANI_API_KEY = os.getenv("GNANI_API_KEY")
if GNANI_API_KEY:
    print("API key was succesfully installed")
else:
    print("API key as not installed")


def understand_transaction(transcript):
    text = transcript.lower()

    categories = {
        "Labour Wages": [
            "labour", "labor", "worker", "workers", "wages",
            "coolie", "కూలి", "కూలీలు", "పనివాళ్లు", "కూలి డబ్బులు""కూలీ",
"కూలీలు",
"కూలీకి",
"కూలీలకు",
"కూలీలకి",
"కూలివాళ్లకు",
"కూలివారికి",
"పనివాళ్లకు",
"పనివాళ్లకి",
"కూలి డబ్బులు",
"కూలీల ఖర్చు"
        ],

        "Transport": [
            "transport", "lorry", "truck", "vehicle", "auto",
            "రవాణా", "బండి బాడుగ", "లారీ", "ఆటో బాడుగ",
            "రవాణా ఖర్చు"
        ],

        "Road / Market Fees": [
            "market fee", "road fee", "market charge",
            "మార్కెట్ ఫీజు", "రోడ్డు ఖర్చు", "మార్కెట్ ఖర్చు",
            "మార్కెట్ చార్జీ"
        ],

        "Seeds": [
            "seed", "seeds", "విత్తనం", "విత్తనాలు",
            "నారు", "నారుమొక్కలు"
        ],

        "Fertilizers": [
            "fertilizer", "fertiliser", "manure", "compost",
            "ఎరువు", "ఎరువులు", "పశువుల ఎరువు",
            "కంపోస్ట్", "గొబ్బరము"
        ],

        "Pesticides": [
            "pesticide", "insecticide", "spray",
            "పురుగుల మందు", "పురుగు మందు",
            "క్రిమిసంహారక మందు", "పిచికారీ మందు"
        ],

        "Irrigation": [
            "irrigation", "water pump", "water charge",
            "నీటి పారుదల", "నీటి ఖర్చు", "మోటార్ ఖర్చు",
            "నీళ్లు పెట్టడం"
        ],

        "Electricity": [
            "electricity", "electric bill", "power bill",
            "కరెంటు", "కరెంటు బిల్లు", "విద్యుత్ బిల్లు"
        ],

        "Diesel": [
            "diesel", "డీజిల్", "డీజిల్ ఖర్చు"
        ],

        "Equipment": [
            "equipment", "tools", "machine",
            "పరికరాలు", "యంత్రాలు", "వ్యవసాయ పనిముట్లు"
        ],

        "Equipment Rent": [
            "equipment rent", "machine rent", "tractor rent",
            "యంత్రాల అద్దె", "ట్రాక్టర్ అద్దె",
            "పరికరాల అద్దె"
        ],

        "Packaging": [
            "packaging", "packing", "bags",
            "ప్యాకింగ్", "సంచులు", "గోనె సంచులు"
        ],

        "Crop Sales": [
            "sold", "sale", "sales",
            "అమ్మాను", "అమ్మకం", "పంట అమ్మాను",
            "పంట అమ్మకం", "విక్రయించాను"
        ],

        "Buyer Payment": [
            "buyer paid", "received from buyer",
            "payment received", "కొనుగోలుదారు డబ్బులు ఇచ్చాడు",
            "వ్యాపారి డబ్బులు ఇచ్చాడు",
            "డబ్బులు వచ్చాయి", "డబ్బు వచ్చింది"
        ],

        "Advance Payment": [
            "advance", "advance payment",
            "అడ్వాన్స్", "ముందస్తు డబ్బులు",
            "ముందుగా ఇచ్చిన డబ్బులు"
        ]
    }

    expense_words = [
        "paid", "spent", "bought", "purchased",
        "cost", "expense", "ఖర్చు", "కొన్నాను",
        "కొనుగోలు చేశాను", "చెల్లించాను",
        "ఇచ్చాను", "బాడుగ"
    ]

    income_words = [
        "received", "earned", "income",
        "sold", "payment received",
        "వచ్చాయి", "వచ్చింది", "సంపాదించాను",
        "అమ్మాను", "అమ్మకం", "ఆదాయం"
    ]

    detected_category = "Other Expense"
    transaction_type = "Unknown"

    for category, keywords in categories.items():
        if any(word in text for word in keywords):
            detected_category = category
            break

    if detected_category in [
        "Crop Sales", "Buyer Payment", "Advance Payment"
    ]:
        transaction_type = "Income"

    elif any(word in text for word in expense_words):
        transaction_type = "Expense"

    elif any(word in text for word in income_words):
        transaction_type = "Income"

    if transaction_type == "Unknown":
        detected_category = "Other Expense"

    return transaction_type, detected_category



# 1. Page configuration
st.set_page_config(
    page_title="RythuLekha AI",
    page_icon="🌾",
    layout="wide"
)

# 2. Database connection
def create_database():
    conn = sqlite3.connect("rythulekha.db")
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS transactions (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            transaction_type TEXT,
            item TEXT,
            amount REAL,
            category TEXT,
            transaction_date TEXT
        )
    """)

    conn.commit()
    conn.close()


# 3. Save a transaction
def add_transaction(t_type, item, amount, category, trans_date):
    conn = sqlite3.connect("rythulekha.db")
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO transactions
        (transaction_type, item, amount, category, transaction_date)
        VALUES (?, ?, ?, ?, ?)
    """, (t_type, item, amount, category, str(trans_date)))

    conn.commit()
    conn.close()


# 4. Read all transactions
def get_transactions():
    conn = sqlite3.connect("rythulekha.db")
    cursor = conn.cursor()

    cursor.execute("""
        SELECT transaction_date, transaction_type,
        item, amount, category
        FROM transactions
        ORDER BY id DESC
    """)

    records = cursor.fetchall()
    conn.close()
    return records


# 5. Calculate totals
def get_totals():
    conn = sqlite3.connect("rythulekha.db")
    cursor = conn.cursor()

    cursor.execute("""
        SELECT
        COALESCE(SUM(CASE WHEN transaction_type = 'Income'
        THEN amount ELSE 0 END), 0),
        COALESCE(SUM(CASE WHEN transaction_type = 'Expense'
        THEN amount ELSE 0 END), 0)
        FROM transactions
    """)

    income, expenses = cursor.fetchone()
    conn.close()

    return income, expenses


# Create database if it doesn't exist
create_database()

# Daily Farmer Reminder
st.divider()
st.subheader("🔔 Daily Farm Reminder")

reminder_settings = get_reminder_settings()

reminder_enabled = st.toggle(
    "Enable daily reminder",
    value=reminder_settings["enabled"]
)

reminder_time = st.time_input(
    "Reminder time",
    value=reminder_settings["reminder_time"]
)

reminder_language = st.selectbox(
    "Reminder language",
    ["Telugu", "English"]
)

title, message = get_reminder_message(reminder_language)

st.info(f"🔔 **{title}**\n\n{message}")

if st.button("🔔 Test Reminder Bell"):
    st.audio(
        "bell.wav",
        format="audio/wav",
        autoplay=True
    )
    st.success("🔔 Reminder bell played!")
st.markdown(
    """
    <div style="background:#E8F5E9; padding:25px;
    border-radius:15px; text-align:center;">
        <h1 style="color:#267A3E;">🌾 RythuLekha AI</h1>
        <h3 style="color:#356B45;">మీ వ్యవసాయ లెక్కలు – మీ మాటల్లో</h3>
        <p style="color:#356B45;">
            Your smart farming income and expense assistant
        </p>
    </div>
    """,
    unsafe_allow_html=True
)

# Today's Financial Summary
st.divider()
st.subheader("📊 Today's Farm Summary")

conn = sqlite3.connect("rythulekha.db")
cursor = conn.cursor()

today = date.today().strftime("%Y-%m-%d")

cursor.execute("""
    SELECT
        COALESCE(SUM(CASE
            WHEN LOWER(transaction_type) = 'income'
            THEN amount ELSE 0 END), 0),
        COALESCE(SUM(CASE
            WHEN LOWER(transaction_type) = 'expense'
            THEN amount ELSE 0 END), 0),
        COUNT(*)
    FROM transactions
    WHERE transaction_date = ?
""", (today,))

today_income, today_expenses, today_count = cursor.fetchone()
conn.close()

balance = today_income - today_expenses

col1, col2, col3 = st.columns(3)

with col1:
    st.metric("💰 Today's Income", f"₹{today_income:,.0f}")

with col2:
    st.metric("💸 Today's Expenses", f"₹{today_expenses:,.0f}")

with col3:
    st.metric("📝 Transactions", today_count)

st.metric("🌱 Today's Balance", f"₹{balance:,.0f}")
# Monthly Financial Summary
st.divider()
st.subheader("📅 This Month's Farm Summary")

month_start = date.today().replace(day=1).strftime("%Y-%m-%d")

conn = sqlite3.connect("rythulekha.db")
cursor = conn.cursor()

cursor.execute("""
    SELECT
        COALESCE(SUM(CASE
            WHEN LOWER(transaction_type) = 'income'
            THEN amount ELSE 0 END), 0),
        COALESCE(SUM(CASE
            WHEN LOWER(transaction_type) = 'expense'
            THEN amount ELSE 0 END), 0)
    FROM transactions
    WHERE transaction_date >= ?
""", (month_start,))

month_income, month_expenses = cursor.fetchone()
conn.close()

month_balance = month_income - month_expenses

col1, col2, col3 = st.columns(3)

with col1:
    st.metric("💰 Monthly Income", f"₹{month_income:,.0f}")

with col2:
    st.metric("💸 Monthly Expenses", f"₹{month_expenses:,.0f}")

with col3:
    st.metric("🌱 Monthly Balance", f"₹{month_balance:,.0f}")
# Monthly Income vs Expense Chart
st.markdown("### 📊 Income vs Expenses")

chart_data = {
    "Type": ["Income", "Expenses"],
    "Amount": [month_income, month_expenses]
}

st.bar_chart(
    chart_data,
    x="Type",
    y="Amount",
    color="#2E8B57"
)

st.header("📝 Add a Transaction")

# 6. Application interface
st.title("🌾 RythuLekha AI")
st.subheader("మీ వ్యవసాయ ఆదాయ మరియు ఖర్చుల సహాయకుడు")
st.write("Manage your farming income and expenses easily.")
st.divider()

# 7. Dashboard
income, expenses = get_totals()
balance = income - expenses

col1, col2, col3 = st.columns(3)

col1.metric("Total Income", f"₹{income:,.2f}")
col2.metric("Total Expenses", f"₹{expenses:,.2f}")
col3.metric("Net Balance", f"₹{balance:,.2f}")

st.divider()

# 8. Transaction entry
st.header("📝 Add a Transaction")

with st.form("transaction_form"):

    transaction_type = st.selectbox(
        "Transaction Type",
        ["Income", "Expense"]
    )

    item = st.text_input(
        "Item / Description",
        placeholder="Example: Fertilizer, Tomato sale"
    )

    amount = st.number_input(
        "Amount (₹)",
        min_value=0.0,
        step=10.0
    )

    category = st.selectbox(
        "Category",
        ["Seeds", "Fertilizer", "Labour",
         "Transport", "Crop Sale", "Other"]
    )

    transaction_date = st.date_input(
        "Transaction Date",
        value=date.today()
    )

    submitted = st.form_submit_button(
        "Save Transaction",
        use_container_width=True
    )

    if submitted:
        if not item.strip():
            st.error("Please enter the item description.")

        elif amount <= 0:
            st.error("Amount must be greater than zero.")

        else:
            add_transaction(
                transaction_type,
                item.strip(),
                amount,
                category,
                transaction_date
            )

            st.success("Transaction saved successfully!")
            st.rerun()

# 9. Voice recording section


def telugu_number_to_int(text):
    number_words = {
        "సున్నా": 0,
        "ఒకటి": 1,
        "ఒక": 1,
        "ఒక్క": 1,
        "రెండు": 2,
        "మూడు": 3,
        "నాలుగు": 4,
        "ఐదు": 5,
        "ఆరు": 6,
        "ఏడు": 7,
        "ఎనిమిది": 8,
        "తొమ్మిది": 9,
        "పది": 10,
        "పదకొండు": 11,
        "పన్నెండు": 12,
        "పదమూడు": 13,
        "పద్నాలుగు": 14,
        "పదిహేను": 15,
        "పదహారు": 16,
        "పదిహేడు": 17,
        "పద్దెనిమిది": 18,
        "పంతొమ్మిది": 19,
        "ఇరవై": 20,
        "ముప్పై": 30,
        "నలభై": 40,
        "యాభై": 50,
        "అరవై": 60,
        "డెబ్బై": 70,
        "ఎనభై": 80,
        "తొంభై": 90,
    }

    text = text.replace(",", " ")
    words = text.split()

    total = 0
    current = 0

    for word in words:

        if word in number_words:
            current += number_words[word]

        elif word in ("వంద", "వందలు", "వందల"):
            current = max(current, 1) * 100
            total += current
            current = 0

        elif word in ("వెయ్యి", "వేలు", "వేల", "వేలలు"):
            current = max(current, 1) * 1000
            total += current
            current = 0

        elif word in ("లక్ష", "లక్షలు", "లక్షల"):
            current = max(current, 1) * 100000
            total += current
            current = 0

        elif "రూపాయ" in word:
            break

    total += current

    return total if total > 0 else None

# Voice Transaction


# Main home screen
st.markdown(
    """
    <div style="text-align:center; padding:25px 0 10px;">
        <h1 style="color:#267A3E;">🌱 RythuLekha AI</h1>
        <p>మీ వ్యవసాయ లెక్కలు – మీ మాటల్లో</p>
    </div>
    """,
    unsafe_allow_html=True
)

if "show_voice_entry" not in st.session_state:
    st.session_state["show_voice_entry"] = False

left, middle, right = st.columns([1, 2, 1])

with middle:
    if st.button(
        "🎙️  మాట్లాడండి",
        type="primary",
        use_container_width=True
    ):
        st.session_state["show_voice_entry"] = True

        
if st.session_state["show_voice_entry"]:
    st.divider()
    st.header("🎙️ Voice Transaction")




    st.markdown(
    """
    <div style="background:#E8F5E9; padding:18px;
    border-radius:12px; margin-bottom:15px;">
        <h3 style="color:#267A3E;">🎙️ Record Your Farm Transactions</h3>
        <p style="color:#356B45;">
            మీ ఆదాయాలు, ఖర్చులను మీ మాటల్లో నమోదు చేయండి.
        </p>
        <p style="color:#356B45;">
            Speak naturally in Telugu or English.
        </p>
    </div>
    """,
    unsafe_allow_html=True
)

    st.markdown("### 🌐 Select Your Language")

    language = st.radio(
        "Choose the language you want to speak",
        ["Telugu", "English"],
        horizontal=True
    )
    

    audio_data = st.audio_input("Tap to record your voice")

    
    if audio_data is not None:
        st.audio(audio_data)

        if st.button("✨ Convert Voice to Text", use_container_width=True):
            temp_path = None

            try:
                audio_bytes = audio_data.getvalue()

                with tempfile.NamedTemporaryFile(
                    suffix=".wav", delete=False
                ) as temp_audio:
                    temp_audio.write(audio_bytes)
                    temp_path = temp_audio.name

                language_code = "te-IN" if language == "Telugu" else "en-IN"

                if not GNANI_API_KEY:
                    st.warning(
                        "Gnani API key not configured. "
                        "Voice transcription is unavailable."
                    )
                    st.stop()

                client = GnaniSTTClient(api_key=GNANI_API_KEY)

                with st.spinner("Understanding your voice..."):
                    result = client.transcribe(
                        temp_path,
                        language_code=language_code
                    )

                if result.get("success") and result.get("transcript"):

                    transcript = result["transcript"]

                    st.success("Voice converted successfully!")
                    st.markdown("### 📝 Recognized Farm Entry")
                    st.info(f"🎙️ {transcript}")

                    st.session_state["recognized_transcript"] = transcript

                    # Extract amount from digits or Telugu number words
                    amount_match = re.search(r'\d[\d,]*', transcript)

                    if amount_match:
                        amount = int(
                            amount_match.group().replace(",", "")
                        )
                    else:
                        amount = telugu_number_to_int(transcript)

                    if amount is not None and amount > 0:

                        transaction_type, detected_category = understand_transaction(
                            transcript
                        )

                        st.session_state["voice_transaction"] = {
                            "type": transaction_type,
                            "amount": amount,
                            "transcript": transcript,
                            "category": detected_category
                          }

                        st.success("Transaction details extracted!")

                        st.markdown("### 📝 Confirm Your Transaction")

                        st.write(f"🎙️ Voice message: {transcript}")
                        st.write(f"💰 Amount: ₹{amount}")
                        st.write(f"📂 Category: {detected_category}")
                        st.write(f"📌 Type: {transaction_type}")

                        st.success("Transaction details extracted!")

                    else:
                        st.warning("Amount not detected. Please try again.")

                else:
                    st.error(
                        "Could not understand the recording. Please try again."
                    )

            except Exception as error:
                st.error(f"Something went wrong: {error}")

            finally:
                if temp_path and os.path.exists(temp_path):
                    os.remove(temp_path)


    # Confirm and save voice transaction

    if "voice_transaction" in st.session_state:

        voice_data = st.session_state["voice_transaction"]

        st.divider()
        st.subheader("📝 Confirm Your Transaction")

        st.write("Please check the details before saving.")

        with st.form("voice_confirmation_form"):

            transaction_type = st.text_input(
                "Transaction Type",
                value=voice_data["type"],
                disabled=True
            )

            item = st.text_input(
                "Item / Description",
                value=voice_data["transcript"]
            )

            amount = st.number_input(
                "Amount (₹)",
                min_value=0,
                value=int(voice_data["amount"])
            )

            category = st.selectbox(
                            "Category",
                                        [
                                            "Crop Sales",
                                            "Buyer Advance",
                                            "Labour",
                                            "Seeds",
                                            "Fertilizer",
                                            "Pesticides",
                                            "Irrigation",
                                            "Electricity",
                                            "Diesel",
                                            "Equipment",
                                            "Equipment Rent",
                                            "Transport",
                                            "Packaging",
                                            "Market Fees",
                                            "Other Income",
                                            "Other Expense"
                                        ]
                                    )

            trans_date = st.date_input(
                "Transaction Date",
                value=date.today()
            )

            save_button = st.form_submit_button("Confirm and Save")

            if save_button:
                if item.strip() and amount > 0:

                    add_transaction(
                        transaction_type,
                        item,
                        amount,
                        category,
                        trans_date
                    )

                    st.success("Transaction saved successfully!")

                    # Telugu voice confirmation
                    try:
                        if str(transaction_type).lower() == "income":
                            type_telugu = "ఆదాయం"
                        else:
                            type_telugu = "ఖర్చు"

                        message = (
                                    f"మీ {type_telugu} విజయవంతంగా సేవ్ చేయబడింది. "
                                    f"వివరాలు: {item}. "
                                    f"మొత్తం {amount} రూపాయలు."
                                )

                        speech = gTTS(text=message, lang="te")

                        audio_buffer = io.BytesIO()
                        speech.write_to_fp(audio_buffer)
                        audio_buffer.seek(0)

                        st.audio(audio_buffer, format="audio/mp3")

                    except Exception:
                        st.info("Voice confirmation unavailable.")

                    del st.session_state["voice_transaction"]

                else:
                    st.warning("Please enter a valid item and amount.")


# 10. Transaction history


st.divider()
st.header("📅 Transaction Calendar")
st.caption("Select any date to view your farm's income and expenses.")

selected_date = st.date_input(
    "📆 Choose a date",
    value=date.today()
)

records = get_transactions()
st.caption(f"📒 Total recorded transactions: {len(records)}")

if records:
    table_data = []

    for record in records:
        if str(record[0]) == str(selected_date):
            table_data.append({
                "Date": record[0],
                "Type": "💰 Income" if str(record[1]).lower() == "income" else "💸 Expense",
                "Description": record[2],
                "Amount": f"₹{record[3]:,.2f}",
                "Category": record[4]
            })

    if table_data:
        st.success(f"Found {len(table_data)} transaction(s) for {selected_date.strftime('%d %B %Y')}.")

        st.dataframe(
            table_data,
            use_container_width=True,
            hide_index=True
        )
    else:
        st.info("🌱 No transactions found for this date. You can add them using the voice or manual entry option.")

else:
    st.info("🌱 No transactions recorded yet. Add your first transaction!")
# Recent Transactions
st.divider()
st.header("🕒 Recent Transactions")
st.caption("Your latest 5 farm transactions")

records = get_transactions()

if records:
    recent_data = []

    for record in records[:5]:
        recent_data.append({
            "Date": record[0],
            "Type": "💰 Income" if str(record[1]).lower() == "income" else "💸 Expense",
            "Description": record[2],
            "Amount": f"₹{record[3]:,.2f}",
            "Category": record[4]
        })

    st.dataframe(
        recent_data,
        use_container_width=True,
        hide_index=True
    )
else:
    st.info("No recent transactions available.")
