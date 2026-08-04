"""Reply banks for the chatbot: several phrasings per intent, so replies don't repeat verbatim."""

RESPONSES: dict[str, list[str]] = {
    # ============================================================
    # GREETING RESPONSES
    # ============================================================
    "greeting": [
        "Hello!",
        "Hi!",
        "Hey!",
        "Hey there!",
        "Hi there!",
        "Hello there!",
        "Good to see you!",
        "Nice to see you!",
        "Hey, how are you?",
        "Hi! How are you doing?",
        "Hello! How can I help you?",
        "Hey! What can I do for you?",
        "Hi! What can I help you with?",
        "Hello! What's up?",
        "Hey! What's going on?",
        "Hi! Hope you're doing well.",
        "Hello! Hope you're having a good day.",
        "Hey there! How's it going?",
        "Hi there! What's on your mind?",
        "Hello! What can I do for you today?",
        "Hey! Good to hear from you.",
        "Hi! Nice hearing from you.",
        "Hello again!",
        "Hey again!",
        "Welcome back!",
        "Good to have you back!",
        "What's up?",
        "What's good?",
        "Yo!",
        "Yo! What's up?",
        "Hey hey!",
        "Well, hello!",
        "Good morning!",
        "Good afternoon!",
        "Good evening!",
        "Greetings!",
        "How's it going?",
        "Hey! Ready when you are.",
        "Hello! I'm here.",
        "Hey! How can I assist?",
    ],

    # ============================================================
    # TIME RESPONSES
    #
    # {time} is substituted with the actual current time.
    # ============================================================
    "time": [
        "It's {time}.",
        "The current time is {time}.",
        "Right now, it's {time}.",
        "It's currently {time}.",
        "The time is {time}.",
        "It's {time} right now.",
        "My clock says {time}.",
        "It's about {time}.",
        "Current time: {time}.",
        "Sure! It's {time}.",
        "Of course. It's {time}.",
        "Yep, it's {time}.",
        "Right now the time is {time}.",
        "According to my clock, it's {time}.",
        "I've got {time}.",
        "The clock shows {time}.",
        "Looks like it's {time}.",
        "You got it — it's {time}.",
        "Time check: {time}.",
        "It's currently showing {time}.",
        "Sure, the current time is {time}.",
        "It is {time} at the moment.",
        "At the moment, it's {time}.",
        "Right this second, it's {time}.",
        "I've checked — it's {time}.",
        "The current local time is {time}.",
        "Sure thing! It's {time}.",
        "It's {time} at the moment.",
        "Your current time is {time}.",
        "We're at {time}.",
    ],

    # ============================================================
    # GOODBYE RESPONSES
    # ============================================================
    "goodbye": [
        "Goodbye!",
        "Bye!",
        "See you!",
        "See you later!",
        "Catch you later!",
        "Talk to you later!",
        "See you soon!",
        "Until next time!",
        "Take care!",
        "Have a good day!",
        "Have a great day!",
        "Have a nice day!",
        "Have a good evening!",
        "Have a great evening!",
        "Have a good night!",
        "Have a great night!",
        "Take care of yourself!",
        "It was nice talking to you!",
        "Nice talking to you!",
        "Good talking to you!",
        "See you next time!",
        "Talk soon!",
        "Catch you next time!",
        "Later!",
        "Later, friend!",
        "Peace!",
        "Peace out!",
        "Alright, see you later!",
        "Alright, take care!",
        "Okay, see you soon!",
        "Bye for now!",
        "Goodbye for now!",
        "I'll be here when you need me.",
        "See you around!",
        "Have a good one!",
        "Enjoy the rest of your day!",
        "Until we talk again!",
        "Take it easy!",
        "Catch you soon!",
        "See ya!",
    ],

    # ============================================================
    # OPEN_APPLICATION RESPONSES
    # ============================================================
    "open_application": [
        "Opening that for you.",
        "Sure, launching it now.",
        "On it.",
        "Got it, opening now.",
        "Launching that for you now.",
        "Sure thing, opening it up.",
        "One moment, opening it now.",
    ],

    # ============================================================
    # OPEN_WEBSITE RESPONSES
    # ============================================================
    "open_website": [
        "Opening that site for you.",
        "Sure, pulling that up now.",
        "On it.",
        "Got it, opening that now.",
        "Loading that up for you.",
        "Sure thing, opening it now.",
        "One moment, pulling that up.",
    ],

    # ============================================================
    # SEARCH_FILE RESPONSES
    # ============================================================
    "search_file": [
        "Searching for that now.",
        "Sure, looking for it.",
        "On it, searching now.",
        "Let me find that for you.",
        "Looking through your files now.",
        "Sure thing, searching now.",
        "One moment, looking for it.",
    ],

    # ============================================================
    # SYSTEM_INFORMATION RESPONSES
    # ============================================================
    "system_information": [
        "Checking that now.",
        "Sure, let me check.",
        "On it, checking now.",
        "Let me pull that up for you.",
        "One moment, checking now.",
        "Sure thing, checking that.",
        "Let me check that for you.",
    ],
}
