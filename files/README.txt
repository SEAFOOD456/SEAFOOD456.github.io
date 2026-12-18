1. Title
Program: Parking payment machine
Author: Hyunjun Lim, 20250714

2. Overview
I made this program by observation of "Naju BEAT 904 Parking Payment Machine and Discount Kiosk" and represented it.

3. How to Run
Need: Python
Running Command: python parking.py

4. Menu
number 0: Quit and off the program
number 1: register the car with that car's plate and entry time
number 2: Search for the car with last 4 plate number and apply a discount 3hours
number 3: Search for the car with last 4 plate number and calculate the total time and fee. 
		      Then, implement payment and exit, deleting that car in dictionary "records" and saving it to the list "history"
number 4: Check the list of paid cars' entry time, exit time, and paid fee

5. Fee Rules
Free for 60 minutes or less
1,000 KRW for the first 30 minutes 
500 KRW per additional 10 minutes
up to 20,000 KRW per day
3 hours per discount

If it exceeds 60 minutes, the fee is charged from the beginning.

6. Sample Data
"11BA2580": {"entry": "08:30", "discounts": 0},
"23SA7319": {"entry": "10:15", "discounts": 1},
"67JA7319": {"entry": "14:00", "discounts": 0},
"89HA0612": {"entry": "07:45", "discounts": 2},
"31GU5555": {"entry": "16:20", "discounts": 0},

7. Input Rules
Entry and exit time must be entered as HH:MM form
The last 4 characters of the plate must be numbers
Searching is possible only with last 4 plate numbers

8. Limitations
Over day(24:00) parking is impossible
Only card is possible