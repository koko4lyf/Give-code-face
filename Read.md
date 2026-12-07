NAME: KOREDE AKINYOSOYE
COHORT: COHORT D
CHOSEN BRIEF: GRADE CHECKER

INSTRUCTIONS ON HOW TO RUN main.py on google colab
1. Open Google Colab and Create a Notebook
2. Paste your main.py code into the cell
3. Run the cell
4. Type each score and press enter
5. Run again for each test input


LIVE WEB APP LINK: https://calculus-leadership-code-grades.lovable.app


5 INPUT TEST TABLE
i. Decimal rounding on the average: For inputs like 59, 75, 60, Python prints a long decimal (64.66666666666667), while the web app often rounds it to 1 or 2 decimal places (64.7 or 64.67) as I told it to

ii. Out-of-range numbers (-5 or 105): My Python code has no 0–100 limit, so it treats -5 as a fail and 105 as an A (>= 80). My web app might either copy that exact behavior or block/warn on numbers below 0 or above 100. 	I did not give it anything involving values lower than 0 or higher that 100. was not tested because those values are impossible.

iii. Empty or non-number input: Python crashes with a ValueError if you enter text or leave a box blank, whereas a web form usually blocks submission or shows a polite message. It was not made a prompt in my own because i do not expect no values.

iv. Wording or layout: My Python code prints specific phrases (like "innit go back to learn common algebra" or "You have failed the courses"), while the web app might display the exact same text or slightly cleaned-up wording and cards.

v. No logic difference at all: If both give the exact same letter grades, average, and pass/fail verdict on a row, simply write "Matches Python output; only rounded average to 2 decimals" or "Exact match" in the Notes/Differences column.


REFLECTION:
Lovable quickly translated my Python grading thresholds (>= 80, >= 70, >= 60), average calculation, and course messages into a clean, user and mobile-friendly web page.
What broke or surprised me: The web app rounded repeating averages to two decimal places and handled out-of-range scores differently than Python.
What I fixed: I refined my prompt so every custom failure message and pass condition matched main.py exactly.
What I would do differently: Next time, I would test edge cases like negative numbers and boundary scores earlier.
