# Eunoia
A health habit tracker which checks inputs of fields like 
1) water consumption
2) sleep hours
3) study hours
4) screen time
5) mood (on a scale of 1-5, 1-very bad, 5- great) 
on a daily basis for 7 days and gives summary after analyzing the data. 

Extra activities-
1) Challenges
2) Daily motivational quotes
3) Music suggestions
4) Riddles

Features-
1) User Authentication - Passwords are never stored in plain text, they are protected using      the hashlib hashing algorithm
2) Session logout after 90 seconds of inactivity 
3) Report generation- Includes graph along with text summary
4) Summary Report's data is protected using Base64 encoding (stored as a .sec file)
5) Flash messages update the user with real-time status (login success, errors, etc.)

Technologies used-
1) Flask - main web framework
2) Hashlib- Hashing of password
3) Matplotlib- Graph generation
4) Base64 - Encoding of summary_report
5) OS,Random,Time- file creation and security utilities






