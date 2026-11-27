                   DIGITAL ASSITANCE BOT
    VIDEO DEMO:https://youtu.be/XJc2gV4E-Lk
DESCRIPTION:
This program is a fully interactive, voice-enabled digital assistant chatbot built using Python for my CS50P final project. The application runs in a continuous terminal loop to process user input, handle text data, and execute distinct tasks based on user requests. It combines text processing with external packages to make a cohesive assistant platform.
The chatbot provides several main features to help the user:
1. It looks up definitions of words using an automated structure.
2. It fetches live, real-time weather details for requested cities like Hyderabad.
3. It displays jokes inside an animated, console-based cow comic drawing format.
4. It reads responses aloud using a text-to-speech voice engine.
5. It automatically logs and saves the complete session history into a flat CSV file database if the user confirms they want to save it before exiting.
FUNCTIONS USED:
main():Has the main body contain; all the print and input statments are in this function and other functions are called in this function.
initialize_engine():It has the setup of the speaker engine using which bot speaks.
display_speak():It has the part that decides which animal or ascii drawing will be displayed for the bot's reply.
get_bot_response():It has the part where according to usnput the bot decides what should be its reply.In short the main brain or cerebrum of the program bot.
history():This one stores the history of the chat in a csv file if the user wants.
HOW TO RUN:
To install the packages:run "pip install -r requirements.txt"
To run the bot: run "python project.py"