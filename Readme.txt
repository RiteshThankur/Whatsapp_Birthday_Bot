🎂 WhatsApp Birthday Bot

A Streamlit-based web application that allows you to automatically send WhatsApp birthday wishes to your contacts. Upload a CSV of contacts, customize your messages, and send greetings via WhatsApp Web.

Features

📂 Upload CSV with contacts and birthdays

➕ Add new contacts directly in the app

🎁 View today's birthdays in a visually appealing format

📩 Send customized WhatsApp messages automatically

📥 Download updated contacts CSV with new entries

✅ Success and error notifications for sent messages

CSV Format

Your CSV file should have the following columns:

Name	Phone	Birthday
John Doe	+911234567890	2000-05-10
Jane Smith	+441234567890	1995-09-20

Notes:

Phone numbers must include the country code (e.g., +91 for India).

Birthday should be in YYYY-MM-DD format.

Installation

Clone the repository:

git clone https://github.com/yourusername/whatsapp-birthday-bot.git
cd whatsapp-birthday-bot


Install required packages:

pip install streamlit pandas pywhatkit

Usage

Run the app:

streamlit run app.py


Steps in the App:

Upload CSV: Upload your contacts file.

Add Contact: Add new contacts manually.

Today's Birthdays: View birthdays of the day.

Send Messages: Customize the message template and schedule sending.

Download CSV: Download the updated contacts CSV with new entries.

Important Notes:

Your default web browser will open WhatsApp Web to send messages.

Make sure you are logged in to WhatsApp Web.

Scheduled messages should be at least 2 minutes in the future to avoid errors.

Customization

Change the default message template in the Send Messages section.

Adjust hour and minute for sending messages.

Troubleshooting

If a message fails, check the phone number format and ensure it includes the country code.

Make sure your system time is correct.

Streamlit may block long-running tasks; sending multiple messages will open multiple browser tabs.

Future Enhancements

Automate sending messages without Streamlit.

Add a background scheduler for automatic daily birthday messages.

Support message personalization with emojis, images, or attachments.