import streamlit as st
import pandas as pd
import datetime
import pywhatkit as kit

st.set_page_config(
    page_title="🎉 WhatsApp Birthday Bot",
    page_icon="🎂",
    layout="wide"
)

st.markdown("<h1 style='text-align:center;color:blue;'>🎂 WhatsApp Birthday Bot</h1>", unsafe_allow_html=True)
st.markdown("<p style='text-align:center;'>Upload your contacts, view birthdays, and send WhatsApp messages automatically!</p>", unsafe_allow_html=True)

# ----------------- Sidebar Navigation -----------------
st.sidebar.title("Navigation")
section = st.sidebar.radio("Go to", ["Upload CSV", "Add Contact", "Today's Birthdays", "Send Messages"])

# Initialize or load CSV
if 'df' not in st.session_state:
    st.session_state.df = pd.DataFrame(columns=["Name", "Phone", "Birthday"])

# ----------------- Upload CSV -----------------
if section == "Upload CSV":
    st.subheader("📂 Upload Birthday CSV")
    uploaded_file = st.file_uploader("Upload CSV", type=["csv"])
    if uploaded_file:
        st.session_state.df = pd.read_csv(uploaded_file)
        st.success("✅ CSV Loaded Successfully!")
    
    if not st.session_state.df.empty:
        st.subheader("All Contacts")
        st.dataframe(st.session_state.df)

# ----------------- Add New Contact -----------------
elif section == "Add Contact":
    st.subheader("➕ Add New Contact")
    with st.form("add_contact_form", clear_on_submit=True):
        new_name = st.text_input("Name")
        new_phone = st.text_input("Phone (with country code, e.g., +91XXXXXXXXXX)")
        new_birthday = st.date_input("Birthday")
        submitted = st.form_submit_button("Add Contact")
        if submitted:
            new_row = pd.DataFrame([{
                "Name": new_name,
                "Phone": new_phone,
                "Birthday": new_birthday
            }])
            st.session_state.df = pd.concat([st.session_state.df, new_row], ignore_index=True)
            st.success(f"✅ {new_name} added successfully!")

    if not st.session_state.df.empty:
        st.subheader("All Contacts")
        st.dataframe(st.session_state.df)

# ----------------- Today's Birthdays -----------------
elif section == "Today's Birthdays":
    st.subheader("🎁 Today's Birthdays")
    today = datetime.date.today()
    st.session_state.df['Birthday'] = pd.to_datetime(st.session_state.df['Birthday'], errors='coerce')
    today_birthdays = st.session_state.df[(st.session_state.df['Birthday'].dt.day == today.day) &
                                          (st.session_state.df['Birthday'].dt.month == today.month)]
    
    if today_birthdays.empty:
        st.info("No birthdays today!")
    else:
        for idx, row in today_birthdays.iterrows():
            st.markdown(f"""
                <div style='background-color:#E0F7FA;padding:15px;margin-bottom:10px;border-radius:10px;'>
                    <h4 style='color:#006064;'>{row['Name']}</h4>
                    <p>Phone: {row['Phone']}</p>
                    <p>Birthday: {row['Birthday'].date()}</p>
                </div>
            """, unsafe_allow_html=True)

# ----------------- Send Messages -----------------
elif section == "Send Messages":
    st.subheader("📩 Send WhatsApp Messages")
    
    if st.session_state.df.empty:
        st.warning("No contacts available. Please upload CSV or add contacts.")
    else:
        today = datetime.date.today()
        today_birthdays = st.session_state.df[(st.session_state.df['Birthday'].dt.day == today.day) &
                                              (st.session_state.df['Birthday'].dt.month == today.month)]
        if today_birthdays.empty:
            st.info("No birthdays today to send messages.")
        else:
            st.markdown(f"🎉 Found {len(today_birthdays)} birthday(s) today!")
            
            # Customize message
            default_msg = "🎉 Happy Birthday {name}! 🎂 Have a great day! 🥳"
            message_template = st.text_area("Message Template", value=default_msg, height=100)
            
            # Sending time
            now = datetime.datetime.now()
            col1, col2 = st.columns(2)
            with col1:
                send_hour = st.number_input("Hour (24h)", 0, 23, value=now.hour)
            with col2:
                send_minute = st.number_input("Minute", 0, 59, value=(now.minute + 2) % 60)
            
            if st.button("Send Messages Now"):
                temp_hour = send_hour
                temp_minute = send_minute
                
                # Ensure sending time is at least 2 mins in future
                min_delay = datetime.datetime.now() + datetime.timedelta(minutes=2)
                for idx, row in today_birthdays.iterrows():
                    name = row['Name']
                    phone = row['Phone']
                    message = message_template.replace("{name}", name)
                    try:
                        # If scheduled time is earlier than now, adjust to 2 mins from now
                        if temp_hour < min_delay.hour or (temp_hour == min_delay.hour and temp_minute <= min_delay.minute):
                            temp_hour = min_delay.hour
                            temp_minute = min_delay.minute
                        
                        kit.sendwhatmsg(phone, message, temp_hour, temp_minute)
                        st.success(f"✅ Sent to {name} ({phone}) at {temp_hour}:{temp_minute:02d}")
                        
                        # Increment minute to avoid overlap
                        temp_minute += 1
                        if temp_minute >= 60:
                            temp_minute = 0
                            temp_hour = (temp_hour + 1) % 24
                    except Exception as e:
                        st.error(f"❌ Failed for {name} ({phone}): {e}")


# ----------------- Download Updated CSV -----------------
st.sidebar.subheader("📥 Download Updated CSV")
if not st.session_state.df.empty:
    csv_bytes = st.session_state.df.to_csv(index=False).encode('utf-8')
    st.sidebar.download_button(
        label="Download CSV",
        data=csv_bytes,
        file_name="updated_birthdays.csv",
        mime="text/csv"
    )
