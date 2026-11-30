# RYTHUMITRA
# 🌱 RythuMitra – Voice-Based Farming Income & Expense Tracker

**RythuMitra** is a voice-first digital ledger designed to help farmers record and understand their daily farming income and expenses using simple voice inputs in **Telugu and English**.

Many farmers find it difficult to maintain written financial records regularly. RythuMitra aims to make this process easier by allowing them to speak about a transaction instead of manually writing everything down.

The goal is simple: help farmers keep track of their money through an accessible and easy-to-use application.

## 🚀 Live Demo

**Live Application:** [https://rythuleka-ai.onrender.com](https://rythuleka-ai.onrender.com)

**GitHub Repository:** [https://github.com/saimounikapallela/RYTHUMITRA](https://github.com/saimounikapallela/RYTHUMITRA)

## 🎯 Problem We Are Addressing

Farmers regularly spend money on seeds, fertilizers, pesticides, labour, transportation and other agricultural activities. They also receive income from selling their produce.

However, maintaining these records manually can be difficult, especially when written record-keeping is inconvenient.

Without organized records, it can become harder to understand:

- How much money was spent on farming.
- How much income was received.
- Which activities or categories account for expenses.
- How much money remains after expenses.

## 💡 Our Solution

RythuMitra provides a simple voice-based way to maintain farming financial records.

A farmer can speak a transaction in Telugu or English. The application converts the speech into text, processes the information, identifies the transaction details and allows the user to review the result before saving it.

The saved records are displayed through a dashboard, helping users understand their income, expenses and remaining balance.

## ✨ Key Features

- **Telugu and English voice input:** Record farming transactions using either language.
- **Speech-to-text conversion:** Uses the Gnani AI API to convert recorded speech into text.
- **Transaction processing:** Custom Python logic identifies transaction type, amount and category from the transcribed text.
- **Telugu number handling:** Includes Python logic to interpret supported Telugu number words.
- **Transaction review:** Users can review and correct extracted transaction details before saving.
- **Financial dashboard:** Displays total income, total expenses and remaining balance.
- **Transaction history:** View previously recorded income and expenses.
- **Calendar-style view:** Explore transaction records by date.
- **Voice feedback:** Uses text-to-speech functionality to provide spoken feedback.
- **Reminder interface:** Includes a reminder-related feature to support regular record-keeping.

## 🔄 How It Works

1. The user opens RythuMitra and selects Telugu or English.
2. The user records a farming income or expense using the voice input.
3. The recorded audio is sent for speech-to-text conversion using the Gnani AI API.
4. The transcribed text is processed using custom Python logic.
5. The application extracts the transaction type, amount and category.
6. The user reviews the extracted information and makes corrections if required.
7. After confirmation, the transaction is saved in the SQLite database.
8. The dashboard updates to display the financial summary and transaction history.

## 🛠️ Technology Stack

| Technology     | Purpose                                           |
| -------------- | ------------------------------------------------- |
| Python         | Main application logic and transaction processing |
| Streamlit      | User interface and interactive dashboard          |
| Gnani AI API   | Telugu and English speech-to-text conversion      |
| SQLite         | Storing transaction records                       |
| gTTS           | Text-to-speech feedback                           |
| Docker         | Containerization and local setup                  |
| Git and GitHub | Version control and source-code management        |
| Render         | Application deployment                            |

## 🏗️ Project Structure

The repository contains the application source code, supporting resources and configuration files.

- `requirements.txt` – Python dependencies.
- `Dockerfile` – Instructions for building the application container.
- `docker-compose.yml` – Configuration for running the application using Docker Compose.
- `bell.wav` – Reminder sound resource.
- Python source files – Application interface, voice processing, transaction parsing and dashboard logic.

## ▶️ Run the Project Locally

You can run RythuMitra locally using Docker.

**Prerequisites:**

- Git
- Docker Desktop
- A valid Gnani AI API key for testing speech-to-text functionality

**Step 1: Clone the repository**

```bash
git clone https://github.com/saimounikapallela/RYTHUMITRA.git
```

**Step 2: Open the project folder**

```bash
cd RYTHUMITRA
```

**Step 3: Configure the API key**

Provide your Gnani API key through the environment configuration expected by the application and Docker setup.

Do not upload your actual API key to GitHub. Keep credentials private.

**Step 4: Build and run the application**

```bash
docker compose up --build
```

**Step 5: Open the application**

Visit:

```text
http://localhost:8501
```

The application should now be available locally.

## 🔐 Dependencies and Limitations

- Voice transcription depends on the availability of the Gnani AI API and a valid API key.
- Internet connectivity and microphone access are required for the voice-recording workflow.
- API usage may involve costs depending on the provider's pricing and usage limits.
- gTTS requires internet connectivity for speech generation.
- SQLite is used for transaction storage. Persistent storage must be configured in the deployment environment to retain records reliably across restarts or redeployments.
- The current version is a working prototype and has not yet been validated through a large-scale farmer field deployment.

## 🌾 Future Improvements

Some improvements planned for future versions include:

- Testing with farmers and incorporating their feedback.
- Improving recognition of regional Telugu expressions and farming terminology.
- Adding more detailed expense categories and financial reports.
- Improving data backup and persistent cloud storage.
- Exploring lower-cost and offline-friendly alternatives for voice processing.
- Developing more reliable reminder and notification functionality.
- Supporting additional Indian languages.

## 👩‍💻 About This Project

RythuMitra is a student-developed prototype created to explore how voice technology and simple digital tools can make agricultural financial record-keeping more accessible.

Rather than expecting farmers to adapt to complicated applications, this project explores how technology can adapt to the way farmers naturally communicate.

**Our aim is to make everyday farming financial records simpler, more accessible and easier to understand.**


