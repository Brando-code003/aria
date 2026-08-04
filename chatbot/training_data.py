TRAINING_DATA = [
    # ============================================================
    # GREETING
    # ============================================================

    # Basic greetings
    ("hello", "greeting"),
    ("hi", "greeting"),
    ("hey", "greeting"),
    ("hey there", "greeting"),
    ("hello there", "greeting"),
    ("hiya", "greeting"),
    ("greetings", "greeting"),
    ("howdy", "greeting"),
    ("yo", "greeting"),
    ("sup", "greeting"),
    ("what's up", "greeting"),
    ("whats up", "greeting"),

    # Time-of-day greetings
    ("good morning", "greeting"),
    ("morning", "greeting"),
    ("good afternoon", "greeting"),
    ("afternoon", "greeting"),
    ("good evening", "greeting"),
    ("evening", "greeting"),
    ("good morning to you", "greeting"),
    ("good afternoon to you", "greeting"),
    ("good evening to you", "greeting"),
    ("hope you're having a good morning", "greeting"),
    ("hope you're having a good day", "greeting"),
    ("hope you're having a good evening", "greeting"),

    # Asking how the assistant is
    ("how are you", "greeting"),
    ("how are you doing", "greeting"),
    ("how are you today", "greeting"),
    ("how have you been", "greeting"),
    ("how's it going", "greeting"),
    ("how is it going", "greeting"),
    ("how's everything", "greeting"),
    ("how are things", "greeting"),
    ("how have things been", "greeting"),
    ("you doing good", "greeting"),
    ("you good", "greeting"),
    ("everything good", "greeting"),

    # Casual
    ("hey what's up", "greeting"),
    ("yo what's up", "greeting"),
    ("yo how are you", "greeting"),
    ("hey how are you", "greeting"),
    ("hey how's it going", "greeting"),
    ("hello how are you", "greeting"),
    ("hi how are you", "greeting"),
    ("hey buddy", "greeting"),
    ("hello friend", "greeting"),
    ("yo my friend", "greeting"),
    ("hey man", "greeting"),
    ("what's going on", "greeting"),
    ("what's going on with you", "greeting"),
    ("what's good", "greeting"),
    ("wassup", "greeting"),
    ("what up", "greeting"),

    # Polite/formal
    ("nice to meet you", "greeting"),
    ("pleased to meet you", "greeting"),
    ("nice to see you", "greeting"),
    ("good to see you", "greeting"),
    ("it's nice to see you", "greeting"),
    ("it is good to see you", "greeting"),
    ("pleasure to meet you", "greeting"),
    ("hello nice to meet you", "greeting"),
    ("hi nice to meet you", "greeting"),

    # Returning
    ("hello again", "greeting"),
    ("hi again", "greeting"),
    ("hey again", "greeting"),
    ("I'm back", "greeting"),
    ("I am back", "greeting"),
    ("back again", "greeting"),
    ("here I am again", "greeting"),
    ("good to be back", "greeting"),
    ("nice seeing you again", "greeting"),
    ("nice to see you again", "greeting"),

    # More natural conversational greetings
    ("hello what are you up to", "greeting"),
    ("hey what are you doing", "greeting"),
    ("hi there how are you", "greeting"),
    ("hey there how are you doing", "greeting"),
    ("hello hope you're doing well", "greeting"),
    ("hi hope you're doing well", "greeting"),
    ("hope you're doing well", "greeting"),
    ("hope all is well", "greeting"),
    ("hope everything is going well", "greeting"),
    ("hey hope you're doing good", "greeting"),
    ("hello my friend", "greeting"),
    ("good day", "greeting"),
    ("good day to you", "greeting"),
    ("well hello", "greeting"),
    ("oh hey", "greeting"),
    ("oh hello", "greeting"),
    ("hey hey", "greeting"),
    ("hello hello", "greeting"),
    ("yo yo", "greeting"),


    # ============================================================
    # TIME
    # ============================================================

    # Direct
    ("what time is it", "time"),
    ("what's the time", "time"),
    ("whats the time", "time"),
    ("tell me the time", "time"),
    ("give me the time", "time"),
    ("show me the time", "time"),
    ("current time", "time"),
    ("current time please", "time"),
    ("time please", "time"),
    ("the time please", "time"),
    ("time", "time"),

    # Questions
    ("do you know the time", "time"),
    ("do you know what time it is", "time"),
    ("do you have the time", "time"),
    ("got the time", "time"),
    ("got the time?", "time"),
    ("have you got the time", "time"),
    ("can you tell me the time", "time"),
    ("could you tell me the time", "time"),
    ("would you tell me the time", "time"),
    ("will you tell me the time", "time"),
    ("can I get the time", "time"),
    ("could I get the time", "time"),
    ("may I have the time", "time"),

    # Current time
    ("what is the current time", "time"),
    ("what's the current time", "time"),
    ("tell me the current time", "time"),
    ("give me the current time", "time"),
    ("show me the current time", "time"),
    ("I want the current time", "time"),
    ("I need the current time", "time"),
    ("can you give me the current time", "time"),
    ("could you give me the current time", "time"),

    # Right now
    ("what time is it right now", "time"),
    ("what's the time right now", "time"),
    ("what is the time right now", "time"),
    ("tell me the time right now", "time"),
    ("give me the time right now", "time"),
    ("what time is it now", "time"),
    ("what's the time now", "time"),
    ("tell me what time it is now", "time"),
    ("what time are we at", "time"),

    # Check time
    ("check the time", "time"),
    ("check the time for me", "time"),
    ("can you check the time", "time"),
    ("could you check the time", "time"),
    ("would you check the time", "time"),
    ("please check the time", "time"),
    ("can you see what time it is", "time"),
    ("could you see what time it is", "time"),

    # Indirect
    ("how late is it", "time"),
    ("is it late", "time"),
    ("do you happen to know the time", "time"),
    ("would you happen to know the time", "time"),
    ("I wonder what time it is", "time"),
    ("I need to know what time it is", "time"),
    ("I'd like to know the time", "time"),
    ("I would like to know the time", "time"),
    ("let me know what time it is", "time"),
    ("could you let me know the time", "time"),
    ("please let me know the time", "time"),

    # Clock wording
    ("what does the clock say", "time"),
    ("check the clock", "time"),
    ("what's on the clock", "time"),
    ("what time does the clock show", "time"),
    ("tell me what the clock says", "time"),
    ("can you check the clock", "time"),
    ("look at the clock", "time"),

    # Casual/slang
    ("yo what time is it", "time"),
    ("hey what time is it", "time"),
    ("hey got the time", "time"),
    ("yo got the time", "time"),
    ("bro what time is it", "time"),
    ("hey can you tell me the time", "time"),
    ("quick what time is it", "time"),
    ("time check", "time"),
    ("give me a time check", "time"),

    # Polite
    ("what time is it please", "time"),
    ("please tell me the time", "time"),
    ("please give me the time", "time"),
    ("could you please tell me the time", "time"),
    ("would you please tell me the time", "time"),
    ("can you please tell me what time it is", "time"),
    ("could you please check the time", "time"),
    ("would you mind telling me the time", "time"),
    ("would you mind checking the time", "time"),

    # Different sentence structures
    ("I forgot what time it is", "time"),
    ("I lost track of time", "time"),
    ("I don't know what time it is", "time"),
    ("I need a time check", "time"),
    ("I need to check the time", "time"),
    ("I want to check the time", "time"),
    ("tell me what time we're at", "time"),
    ("can you remind me what time it is", "time"),
    ("remind me what time it is", "time"),
    ("let me know the current time", "time"),
    ("I'd appreciate knowing the time", "time"),


    # ============================================================
    # GOODBYE
    # ============================================================

    # Basic
    ("bye", "goodbye"),
    ("goodbye", "goodbye"),
    ("bye bye", "goodbye"),
    ("bye for now", "goodbye"),
    ("goodbye for now", "goodbye"),
    ("see you", "goodbye"),
    ("see ya", "goodbye"),
    ("later", "goodbye"),
    ("peace", "goodbye"),
    ("farewell", "goodbye"),

    # See you later
    ("see you later", "goodbye"),
    ("see ya later", "goodbye"),
    ("catch you later", "goodbye"),
    ("talk to you later", "goodbye"),
    ("speak to you later", "goodbye"),
    ("I'll see you later", "goodbye"),
    ("I will see you later", "goodbye"),
    ("we'll talk later", "goodbye"),
    ("we will talk later", "goodbye"),
    ("I'll talk to you later", "goodbye"),

    # Soon / next time
    ("see you soon", "goodbye"),
    ("talk to you soon", "goodbye"),
    ("speak to you soon", "goodbye"),
    ("until next time", "goodbye"),
    ("see you next time", "goodbye"),
    ("talk to you next time", "goodbye"),
    ("catch you next time", "goodbye"),
    ("I'll see you soon", "goodbye"),

    # Leaving
    ("I have to go", "goodbye"),
    ("I gotta go", "goodbye"),
    ("gotta go", "goodbye"),
    ("I need to go", "goodbye"),
    ("I should go", "goodbye"),
    ("I should get going", "goodbye"),
    ("I have to leave", "goodbye"),
    ("I need to leave", "goodbye"),
    ("I am leaving", "goodbye"),
    ("I'm leaving", "goodbye"),
    ("I'm going", "goodbye"),
    ("I am going now", "goodbye"),
    ("I'm heading out", "goodbye"),
    ("I am heading out", "goodbye"),
    ("I'm heading off", "goodbye"),
    ("I am heading off", "goodbye"),
    ("I'm off", "goodbye"),
    ("I'm out", "goodbye"),
    ("I'm out of here", "goodbye"),
    ("time for me to go", "goodbye"),
    ("it's time for me to go", "goodbye"),
    ("I better get going", "goodbye"),
    ("I better go", "goodbye"),
    ("I must be going", "goodbye"),
    ("I must leave", "goodbye"),

    # Ending conversation
    ("let's talk later", "goodbye"),
    ("we can talk later", "goodbye"),
    ("let's continue later", "goodbye"),
    ("we'll continue later", "goodbye"),
    ("that's all for now", "goodbye"),
    ("that's it for now", "goodbye"),
    ("I'm done for now", "goodbye"),
    ("we're done for now", "goodbye"),
    ("let's stop here", "goodbye"),
    ("we can stop here", "goodbye"),
    ("I'll come back later", "goodbye"),
    ("I will come back later", "goodbye"),

    # Wishing well while leaving
    ("have a good day", "goodbye"),
    ("have a great day", "goodbye"),
    ("have a nice day", "goodbye"),
    ("have a good evening", "goodbye"),
    ("have a great evening", "goodbye"),
    ("have a good night", "goodbye"),
    ("have a great night", "goodbye"),
    ("take care", "goodbye"),
    ("take care of yourself", "goodbye"),
    ("enjoy your day", "goodbye"),
    ("enjoy your evening", "goodbye"),
    ("have a good one", "goodbye"),

    # Casual/slang
    ("later bro", "goodbye"),
    ("see ya bro", "goodbye"),
    ("catch you later bro", "goodbye"),
    ("peace out", "goodbye"),
    ("I'mma head out", "goodbye"),
    ("imma head out", "goodbye"),
    ("I'm gonna head out", "goodbye"),
    ("I'm gonna go", "goodbye"),
    ("I'm gonna leave", "goodbye"),
    ("alright I'm out", "goodbye"),
    ("alright I'm heading out", "goodbye"),
    ("okay I'm leaving", "goodbye"),
    ("ok I'm out", "goodbye"),
    ("aight I'm out", "goodbye"),
    ("aight see ya", "goodbye"),

    # Polite/formal
    ("it was nice talking to you", "goodbye"),
    ("nice talking to you", "goodbye"),
    ("it was good talking to you", "goodbye"),
    ("it was a pleasure talking to you", "goodbye"),
    ("thank you goodbye", "goodbye"),
    ("thanks goodbye", "goodbye"),
    ("thanks see you later", "goodbye"),
    ("thank you see you later", "goodbye"),
    ("I hope to speak with you again", "goodbye"),
    ("until we speak again", "goodbye"),


    # ============================================================
    # OPEN_APPLICATION
    # ============================================================

    # Direct commands
    ("open chrome", "open_application"),
    ("open safari", "open_application"),
    ("launch spotify", "open_application"),
    ("start terminal", "open_application"),
    ("open notes", "open_application"),
    ("launch photoshop", "open_application"),
    ("open calculator", "open_application"),
    ("start the calculator app", "open_application"),
    ("open messages", "open_application"),
    ("launch discord", "open_application"),
    ("open whatsapp", "open_application"),
    ("open telegram", "open_application"),
    ("open outlook", "open_application"),
    ("open excel", "open_application"),
    ("open word", "open_application"),
    ("open powerpoint", "open_application"),
    ("open keynote", "open_application"),
    ("open pages", "open_application"),
    ("open numbers", "open_application"),
    ("open textedit", "open_application"),
    ("open activity monitor", "open_application"),
    ("open the app store", "open_application"),

    # Casual
    ("can you open chrome for me", "open_application"),
    ("fire up spotify", "open_application"),
    ("pull up safari", "open_application"),
    ("get terminal open", "open_application"),
    ("open up notes real quick", "open_application"),

    # Polite / formal
    ("could you open safari please", "open_application"),
    ("would you mind launching spotify", "open_application"),
    ("please open the calculator", "open_application"),
    ("can you start terminal for me", "open_application"),
    ("I'd like you to open notes", "open_application"),

    # More action verbs
("run chrome", "open_application"),
("boot up photoshop", "open_application"),
("pull up the calculator", "open_application"),
("bring up terminal", "open_application"),
("start up spotify", "open_application"),
("fire up discord", "open_application"),
("get chrome going", "open_application"),
("kick off safari", "open_application"),

# Questions
("can you open spotify", "open_application"),
("could you launch chrome", "open_application"),
("would you open the calculator", "open_application"),
("can you get terminal running", "open_application"),
("could you start discord for me", "open_application"),
("is it possible to open photoshop", "open_application"),

# Different apps, for vocabulary variety
("open firefox", "open_application"),
("launch vscode", "open_application"),
("open the calendar app", "open_application"),
("start mail", "open_application"),
("open slack", "open_application"),
("launch zoom", "open_application"),
("open finder", "open_application"),
("start facetime", "open_application"),
("open system preferences", "open_application"),
("launch xcode", "open_application"),
("open preview", "open_application"),
("start music", "open_application"),

# Short / slang
("open chrome pls", "open_application"),
("spotify now", "open_application"),
("yo open safari", "open_application"),
("hey launch terminal", "open_application"),
("terminal please", "open_application"),
("chrome now please", "open_application"),

# Repeat / again
("open chrome again", "open_application"),
("launch spotify back up", "open_application"),
("open safari one more time", "open_application"),
("start terminal again", "open_application"),



# ============================================================
# OPEN_WEBSITE
# ============================================================

# Direct commands
("open youtube", "open_website"),
("open google", "open_website"),
("open gmail", "open_website"),
("open github", "open_website"),
("open netflix", "open_website"),
("open reddit", "open_website"),
("open amazon", "open_website"),
("open wikipedia", "open_website"),
("open twitter", "open_website"),
("open instagram", "open_website"),

# Casual
("can you open youtube for me", "open_website"),
("pull up google", "open_website"),
("get gmail open", "open_website"),
("open up netflix real quick", "open_website"),
("fire up reddit", "open_website"),

# Polite / formal
("could you open youtube please", "open_website"),
("would you mind opening gmail", "open_website"),
("please open github", "open_website"),
("can you open netflix for me", "open_website"),
("I'd like you to open amazon", "open_website"),

# More action verbs
("launch youtube", "open_website"),
("pull up github", "open_website"),
("bring up gmail", "open_website"),
("go to youtube", "open_website"),
("take me to google", "open_website"),
("navigate to reddit", "open_website"),
("head to amazon", "open_website"),

# Questions
("can you open google", "open_website"),
("could you launch youtube", "open_website"),
("would you open gmail", "open_website"),
("can you take me to github", "open_website"),
("could you go to netflix", "open_website"),

# Different sites, for vocabulary variety
("open linkedin", "open_website"),
("open facebook", "open_website"),
("open spotify web", "open_website"),
("open notion", "open_website"),
("open maps", "open_website"),
("open google maps", "open_website"),
("open twitch", "open_website"),
("open pinterest", "open_website"),

# Short / slang
("youtube pls", "open_website"),
("google now", "open_website"),
("yo open reddit", "open_website"),
("hey open gmail", "open_website"),
("github please", "open_website"),

# Repeat / again
("open youtube again", "open_website"),
("open gmail one more time", "open_website"),
("go back to reddit", "open_website"),


# ============================================================
# SEARCH_FILE
# ============================================================

# Direct commands
("search for my resume", "search_file"),
("find the report", "search_file"),
("look for budget.xlsx", "search_file"),
("find my photos", "search_file"),
("search for invoice.pdf", "search_file"),
("find the presentation", "search_file"),
("look for notes.txt", "search_file"),
("find my downloads", "search_file"),
("search for the contract", "search_file"),
("find that spreadsheet", "search_file"),

# Casual
("can you find my resume", "search_file"),
("dig up that report", "search_file"),
("pull up the invoice", "search_file"),
("track down my photos", "search_file"),
("hunt down that file", "search_file"),

# Polite / formal
("could you find my resume please", "search_file"),
("would you mind searching for the report", "search_file"),
("please look for budget.xlsx", "search_file"),
("can you find that file for me", "search_file"),
("I'd like you to search for the contract", "search_file"),

# More action verbs
("locate my resume", "search_file"),
("search my documents for the report", "search_file"),
("look through my files for the invoice", "search_file"),
("go find that presentation", "search_file"),
("track my photos down", "search_file"),

# Questions
("can you search for my resume", "search_file"),
("could you find the report", "search_file"),
("would you look for budget.xlsx", "search_file"),
("can you locate my photos", "search_file"),
("could you find that spreadsheet", "search_file"),

# Different file types, for vocabulary variety
("find the pdf", "search_file"),
("search for that word document", "search_file"),
("find my screenshots", "search_file"),
("look for the zip file", "search_file"),
("find the powerpoint", "search_file"),
("search for the csv", "search_file"),
("find my music file", "search_file"),
("look for the video", "search_file"),

# Short / slang
("find resume pls", "search_file"),
("report now", "search_file"),
("yo find that file", "search_file"),
("hey search for invoice", "search_file"),
("resume please", "search_file"),

# Repeat / again
("find my resume again", "search_file"),
("search for the report one more time", "search_file"),
("look for that file again", "search_file"),

# Indirect / contextual
("I need to check my email", "open_website"),
("I want to check reddit", "open_website"),
("let's watch something on youtube", "open_website"),
("I need to check my facebook notifications", "open_website"),
("time to check linkedin", "open_website"),
("I should check my email", "open_website"),

# Browser tab phrasing
("open a new tab for youtube", "open_website"),
("open a tab with gmail", "open_website"),
("pull up a tab for reddit", "open_website"),
("open a browser tab for github", "open_website"),

# More sites, for vocabulary variety
("open hulu", "open_website"),
("open disney plus", "open_website"),
("open ebay", "open_website"),
("open imdb", "open_website"),
("open dropbox", "open_website"),
("open google drive", "open_website"),
("open whatsapp web", "open_website"),
("open canva", "open_website"),
("open craigslist", "open_website"),
("open telegram web", "open_website"),

# More casual
("yo pull up youtube", "open_website"),
("gimme gmail", "open_website"),
("lemme see reddit", "open_website"),
("hop on youtube", "open_website"),
("jump on reddit", "open_website"),
("hit up github", "open_website"),

# More polite/questions
("would you be able to open gmail", "open_website"),
("do you mind opening youtube", "open_website"),
("is it okay if you open reddit", "open_website"),
("can you check github for me", "open_website"),
("could you pull up my email", "open_website"),

# More direct, different phrasing
("show me youtube", "open_website"),
("get me to gmail", "open_website"),
("pull reddit up", "open_website"),
("bring up github", "open_website"),
("switch to netflix", "open_website"),

# Indirect / contextual
("I can't find my resume", "search_file"),
("I'm missing the report", "search_file"),
("where did I put budget.xlsx", "search_file"),
("I lost track of that presentation", "search_file"),
("I can't locate the invoice", "search_file"),
("where is that file", "search_file"),
("I don't know where I saved the contract", "search_file"),

# Location-specific
("check my desktop for the report", "search_file"),
("look in downloads for the pdf", "search_file"),
("search my documents folder for the invoice", "search_file"),
("check my desktop for photos", "search_file"),
("look in my downloads folder", "search_file"),

# More file names/types, for vocabulary variety
("find project.docx", "search_file"),
("search for notes.md", "search_file"),
("find contract.pdf", "search_file"),
("look for photo.jpg", "search_file"),
("find the backup.zip", "search_file"),
("search for essay.docx", "search_file"),
("find timesheet.xlsx", "search_file"),
("look for the audio file", "search_file"),
("find the text file", "search_file"),

# More casual verbs
("scout for my resume", "search_file"),
("root around for the report", "search_file"),
("check for that invoice", "search_file"),
("go dig up the contract", "search_file"),

# More polite/questions
("would you be able to find the report", "search_file"),
("do you mind searching for my resume", "search_file"),
("is it possible to find that file", "search_file"),
("can you check for the invoice", "search_file"),
("could you locate the presentation", "search_file"),

# More direct, different phrasing
("show me the report", "search_file"),
("get me the invoice", "search_file"),
("pull up my resume", "search_file"),
("bring up the contract", "search_file"),

# ============================================================
# SYSTEM_INFORMATION
# ============================================================

# Direct commands
("check my battery", "system_information"),
("check my storage", "system_information"),
("check my memory usage", "system_information"),
("check my cpu usage", "system_information"),
("check disk space", "system_information"),
("check my ip address", "system_information"),
("what's my battery percentage", "system_information"),
("how much storage do I have left", "system_information"),
("what OS am I running", "system_information"),
("tell me my system specs", "system_information"),

# Casual
("how's my battery looking", "system_information"),
("how much space do I have left", "system_information"),
("what's my ram at", "system_information"),
("how full is my storage", "system_information"),
("what's my battery at", "system_information"),

# Polite / formal
("could you check my battery please", "system_information"),
("would you mind checking my storage", "system_information"),
("please check my memory usage", "system_information"),
("can you tell me my system specs", "system_information"),
("I'd like to know my cpu usage", "system_information"),

# More action verbs / questions
("can you check my battery", "system_information"),
("could you check my storage", "system_information"),
("would you check my ram usage", "system_information"),
("can you tell me how much storage I have", "system_information"),
("could you show me my system info", "system_information"),
("show me my battery level", "system_information"),
("show me my storage", "system_information"),
("show me my cpu usage", "system_information"),

# Different info types, for vocabulary variety
("how much ram do I have", "system_information"),
("what's my disk usage", "system_information"),
("what version of the os am I on", "system_information"),
("how many gigabytes do I have free", "system_information"),
("what's my network status", "system_information"),
("how's my wifi connection", "system_information"),
("what's my processor doing", "system_information"),
("how much battery is left", "system_information"),

# Short / slang
("battery check", "system_information"),
("storage pls", "system_information"),
("yo check my battery", "system_information"),
("hey what's my storage at", "system_information"),
("ram check", "system_information"),


]
