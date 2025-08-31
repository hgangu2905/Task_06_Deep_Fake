# generate_interview_audio.py

import pyttsx3

# Initialize TTS engine
engine = pyttsx3.init()

# Adjust speed and voice
engine.setProperty('rate', 175)
voices = engine.getProperty('voices')
engine.setProperty('voice', voices[1].id)  # Female voice (adjust index if needed)

# Full Q&A interview script
script = """
Hey Claude! I’ve got a dataset of student scores — mind helping us break it down?

How many students are there in the dataset?
This dataset contains exactly 1,000 students. So everything we analyze is based on those 1,000 observations.

What is the average math score?
The average math score is 66.09. That gives us a good benchmark for what a typical student scored in math.

Which subject had the highest average score among students?
Among math, reading, and writing — reading takes the top spot with an average score of about 69.2, followed by writing at 68.05, then math at 66.09.

How many students completed the test preparation course?
A total of 358 students completed the test preparation course. That’s about 36 percent of all students.

What are the average total scores of male and female students?
Female students had an average total score of 208.71, while male students averaged 197.51. So females outperformed males by about 11 points overall.

How many students scored a total below 150?
103 students had a total score below 150. That’s roughly 10 percent of the entire dataset. These students may need extra academic support.

Which parental education group has the highest average total score?
Students whose parents have a master’s degree performed the best. They had the highest average total score among all education groups.

Who benefits more from test preparation — males or females?
Both genders show improvement, but females benefit slightly more. On average, female students improved by about 15.4 points, while males improved by around 14.2 points.

Which subject shows the most variation in student performance?
Writing shows the most variation. Its standard deviation is slightly higher than math or reading, indicating a wider range of writing ability.

Thanks, Claude. That was super helpful!
Anytime! I love breaking down numbers into plain language. Keep analyzing!
"""

# Save to audio file
engine.save_to_file(script, 'interview_audio.wav')
engine.runAndWait()

print("✅ Audio file 'interview_audio.wav' generated successfully.")
