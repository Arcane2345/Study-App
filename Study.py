import streamlit as st
import random

if "users" not in st.session_state:
    st.session_state.users = {
        "Admin": {
            "password": "Study123",
            "display_name": "Admin",
            "notes": {},
            "reminders": {}
        }
    }

if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

if "current_user" not in st.session_state:
    st.session_state.current_user = ""

if "page" not in st.session_state:
    st.session_state.page = "home"


def go_home():
    st.session_state.page = "dashboard"


def logout():
    st.session_state.logged_in = False
    st.session_state.current_user = ""
    st.session_state.page = "home"


st.title("📚 ArcaneStudy")

if st.session_state.page == "home":

    choice = st.radio("Choose an option:", ["Login", "Signup"])

    if choice == "Login":

        username = st.text_input("Username")
        password = st.text_input("Password", type="password")

        if st.button("Login"):

            if username in st.session_state.users:

                if password == st.session_state.users[username]["password"]:

                    st.session_state.logged_in = True
                    st.session_state.current_user = username
                    st.session_state.page = "dashboard"
                    st.rerun()

                else:
                    st.error("Incorrect password.")

            else:
                st.error("Username not found.")

    elif choice == "Signup":

        display_name = st.text_input("Choose a Display Name")

        if st.button("Generate Account"):

            random_username = str(random.randint(1000, 10000000))
            random_password = str(random.randint(1000, 10000))

            st.session_state.users[random_username] = {
                "password": random_password,
                "display_name": display_name,
                "notes": {},
                "reminders": {}
            }

            st.success("Account created!")
            st.write(f"### Username: `{random_username}`")
            st.write(f"### Password: `{random_password}`")
            st.write("Please enter your credentials at the Login page to login.")


elif st.session_state.page == "dashboard":

    user = st.session_state.current_user
    display_name = st.session_state.users[user].get("display_name", user)

    st.subheader(f"Welcome, {display_name}")

    col1, col2, col3 = st.columns(3)

    with col1:
        if st.button("📝 ArcaneNotes"):
            st.session_state.page = "notes"
            st.rerun()

    with col2:
        if st.button("🧠 ArcaneQuiz"):
            st.session_state.page = "quiz"
            st.rerun()

    with col3:
        if st.button("⏰ ArcaneReminders"):
            st.session_state.page = "reminders"
            st.rerun()

    if user == "Admin":

        st.divider()
        st.subheader("📊 Admin Data Panel")

        for username, data in st.session_state.users.items():

            st.write(f"### Username: {username}")
            st.write(f"Password: {data['password']}")

            if st.button(f"Info - {username}"):

                st.write("#### Display Name")
                st.write(data.get("display_name", "No display name"))

                st.write("#### Notes")
                st.write(data["notes"])

                st.write("#### Reminders")
                st.write(data["reminders"])

            st.divider()

    if st.button("Logout"):
        logout()
        st.rerun()


elif st.session_state.page == "notes":

    user = st.session_state.current_user

    st.subheader("📝 ArcaneNotes")

    note_option = st.radio(
        "Choose:",
        ["Create Note", "View Notes"]
    )

    if note_option == "Create Note":

        note_title = st.text_input("Note Title")
        note_content = st.text_area("Note Content")

        if st.button("Save Note"):

            st.session_state.users[user]["notes"][note_title] = note_content
            st.success("Note saved!")

    elif note_option == "View Notes":

        notes = st.session_state.users[user]["notes"]

        if notes:

            selected_note = st.selectbox(
                "Select Note",
                list(notes.keys())
            )

            st.write("### Content")
            st.write(notes[selected_note])

        else:
            st.warning("No notes found.")

    if st.button("⬅ Back"):
        go_home()
        st.rerun()


elif st.session_state.page == "quiz":

    user = st.session_state.current_user

    st.subheader("🧠 ArcaneQuiz")

    questions = [
        ("What is the capital of France?", "paris"),
        ("What planet is known as the Red Planet?", "mars"),
        ("How many continents are there?", "7"),
        ("What is the largest ocean?", "pacific"),
        ("Who invented the light bulb?", "edison"),
        ("What gas do plants absorb?", "carbon dioxide"),
        ("What is 5 x 6?", "30"),
        ("What is the boiling point of water in Celsius?", "100"),
        ("Who wrote Romeo and Juliet?", "shakespeare"),
        ("What is the fastest land animal?", "cheetah"),
        ("What is the largest mammal?", "blue whale"),
        ("Which country has the pyramids?", "egypt"),
        ("What is the square root of 81?", "9"),
        ("What is the hardest natural substance?", "diamond"),
        ("How many days are in a leap year?", "366"),
        ("What galaxy do we live in?", "milky way"),
        ("Who painted the Mona Lisa?", "da vinci"),
        ("What is H2O?", "water"),
        ("How many planets are in the solar system?", "8"),
        ("Which organ pumps blood?", "heart"),
        ("What is the tallest mountain?", "everest"),
        ("What is the capital of Japan?", "tokyo"),
        ("What animal is known as man's best friend?", "dog"),
        ("What is 12 divided by 3?", "4"),
        ("Which country invented pizza?", "italy"),
        ("What color do you get from red and blue?", "purple"),
        ("How many hours are in a day?", "24"),
        ("What is the freezing point of water?", "0"),
        ("Who discovered gravity?", "newton"),
        ("What is the smallest prime number?", "2"),
        ("What is the largest planet?", "jupiter"),
        ("Which bird cannot fly?", "ostrich"),
        ("What is the capital of the USA?", "washington"),
        ("What is 9 x 9?", "81"),
        ("Which metal is liquid at room temperature?", "mercury"),
        ("What is the main language of Brazil?", "portuguese"),
        ("Which planet has rings?", "saturn"),
        ("What is the currency of the UK?", "pound"),
        ("How many sides does a hexagon have?", "6"),
        ("What is the nearest star to Earth?", "sun"),
        ("Which continent is India in?", "asia"),
        ("What is 15 + 10?", "25"),
        ("What do bees make?", "honey"),
        ("What is the largest desert?", "sahara"),
        ("Which animal is known for its black and white stripes?", "zebra"),
        ("What is the capital of Canada?", "ottawa"),
        ("How many colors are in a rainbow?", "7"),
        ("Which planet is closest to the sun?", "mercury"),
        ("What is 100 divided by 10?", "10"),
        ("What is the chemical symbol for gold?", "au")
    ]

    score = 0
    user_answers = []

    for i, (question, answer) in enumerate(questions):

        st.write(f"### Question {i+1}")
        st.write(question)

        user_answer = st.text_input("Your Answer", key=f"question_{i}")

        user_answers.append((user_answer, answer))

    if st.button("Submit Quiz"):

        for user_answer, correct_answer in user_answers:
            if user_answer.lower().strip() == correct_answer:
                score += 1

        st.success(f"You got {score}/50 correct!")

    if st.button("⬅ Back"):
        go_home()
        st.rerun()


elif st.session_state.page == "reminders":

    user = st.session_state.current_user

    st.subheader("⏰ ArcaneReminders")

    reminder_option = st.radio(
        "Choose:",
        ["Create Reminder", "View Reminders"]
    )

    if reminder_option == "Create Reminder":

        reminder_title = st.text_input("Reminder Title")
        reminder_time = st.text_input("Reminder Time")

        if st.button("Save Reminder"):

            st.session_state.users[user]["reminders"][reminder_title] = reminder_time
            st.success("Reminder saved!")

    elif reminder_option == "View Reminders":

        reminders = st.session_state.users[user]["reminders"]

        if reminders:

            for title, time in reminders.items():

                st.write(f"### {title}")
                st.write(f"⏰ {time}")

        else:
            st.warning("No reminders found.")

    if st.button("⬅ Back"):
        go_home()
        st.rerun()
