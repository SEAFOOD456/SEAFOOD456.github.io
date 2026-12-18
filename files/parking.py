################################
# Program: Parking payment machine
# Author: Hyunjun Lim, 20250714
# Date: Oct 22, 2026
# Version: 1.1
#
# Description:
#   This program takes the vehicle's plate, entry time, and exit time as input,
#   and calculates the parking fee for each vehicle. 
#   (Observation and Representation of Naju BEAT 904 Parking Payment Machine and Discount Kiosk)
#
# Modification History:
#   v 1.0 – Initial Implementation (Oct 20, 2026)
#   v 1.1 = Final Implementation (Oct 22, 2026)
################################


#Parking Fee
Free_Minutes = 60        # returning car
Base_Minutes = 30        # first 30 minutes
Base_Fee = 1000          # first 30 minutes Fee
Unit_Minutes = 10        # addition unit time
Unit_Fee = 500           # addition unit fee
Daily_Max = 20000        # max fee per day
Discount_Minutes = 180   # 1 discount = 3 hour

# Parking Records(Not paid yet)
# used {} in {}
# Plate(Key1): Value1 = {entry(key2): HH:MM(value2), discount(key3):times(value3)}
# ex) "12GA3456": {"entry": "09:10", "discounts": 1}
records = {
    "11BA2580": {"entry": "08:30", "discounts": 0},
    "23SA7319": {"entry": "10:15", "discounts": 1},
    "67JA7319": {"entry": "14:00", "discounts": 0},
    "89HA0612": {"entry": "07:45", "discounts": 2},
    "31GU5555": {"entry": "16:20", "discounts": 0},
}      # five sample data



# History List
history = []            # list of paid and out cars


# Time Converter(HH:MM -> Minutes)
def time_to_minutes(HHMM):
    parts = HHMM.split(":")    # split with ":" (HH:MM)
    if len(parts) != 2:        # if not 2 pieces, refuse
        return None            
    hour_str = parts[0]
    minute_str = parts[1]

    if not hour_str.isdigit() or not minute_str.isdigit() or len(minute_str) != 2: 
    # check only len(minute_str) for expression such as 9:24 (=09:24)
    # "isdigit" judges if the variable is number or not (only 0~9, not negative)
        return None
    hour = int(hour_str)
    minute = int(minute_str)
    if hour > 23 or minute > 59:          # range check (ex: 25:00, 12:70)
        return None 
    else:    
        return hour * 60 + minute

# Remaining Time and Discount Application
def remaining_minutes(total_minutes, discount):
    remaining = total_minutes - Discount_Minutes * discount     # remaining minutes = total - (3 hours * count)
    return max(remaining, 0)                                    # return only not negative number, 0 minute is charged zero.

# Fee Calculator
def calculate_fee(minutes):
    if minutes <= Free_Minutes:           # free for 60 minutes
        return 0
    
    extra = minutes - Base_Minutes
    units = extra // Unit_Minutes        # extra // 10
    if extra % Unit_Minutes != 0:        # if there is remain,
        units = units + 1                # units + 1
    fee = Base_Fee + units * Unit_Fee
    return min(fee, Daily_Max)            # apply daily max fee


def search_vehicles(records, last_four):  # in dictionary "record", search for vehicles with last four plate
    matches = []
    for plate in records:                 # search for dictionary
        if plate[-4:] == last_four:
            matches.append(plate)
    return matches



# Listing for last 4 numbers of plate and Selection
def select_vehicle(records):
    last_four = input("Last 4 numbers of plate: ")
    if len(last_four) != 4 or not last_four.isdigit():    # check if input value is 4 numbers
        print("Enter exactly 4 digits.")
        return None

    matches = search_vehicles(records, last_four)
    if len(matches) == 0:                                  # if there is no match, print "Not found"
        print("Not found.")
        return None

    number_list = 1                                       
    for plate in matches:
        entry = records[plate]["entry"]
        discounts = records[plate]["discounts"]
        print(f"{number_list} {plate} | entry {entry} | discounts {discounts}")
        number_list = number_list + 1                               # to numbering each candidate

    choice = input("Select number: ")
    if not choice.isdigit() or int(choice) < 1 or int(choice) > len(matches):  # check if input is proper int or not
        print("Invalid number.")
        return None
    return matches[int(choice) - 1]                        # because "list" starts with 0, used -1 to match users selection




# Main Loop (until input 0)
while True:
    print("1. Entry | 2. Discount Application | 3. Pay and exit | 4. History | 0. Quit")
    number = input("Select: ")

    # 0. Quit
    if number == "0":
        print("Thank you!")
        break

    # 1. Entry
    elif number == "1":
        plate = input("Plate: ").upper()                    # receive the characters as upper letter (ex. xxGAxxxx)
        entry_time = input("Entry time (HH:MM): ")          # because it is simulation, the entry time should be set
        if plate == "":                                     # refuse empty plate
            print("Plate cannot be empty.")
        elif not plate[-4:].isdigit():                      # modified at v 1.1 (Oct 22, 2026)
            print("Please enter valid plate.")
        elif plate in records:                              # refuse the repetition
            print("This vehicle is already parked.")
        elif time_to_minutes(entry_time) == None:           # through already defined function, if input time is not proper, refuse
            print("Invalid time.")              
        else:
            records[plate] = {"entry": entry_time, "discounts": 0}         # key = plate / value = entry time, discounts 
            print("Entry registered.")

    # 2. Discount Application
    elif number == "2":                                 
        plate = select_vehicle(records)                                           # through already defined function, search for vehicle and select
        if plate != None:                                           
            answer = input("Apply 3-hour discount? (y/n): ").lower()              # ask if they would like it applied, and receive the characters as lower letter
            if answer == "y":
                records[plate]["discounts"] = records[plate]["discounts"] + 1     # add 1 to discounts 
                print(f"Discount applied. Total discounts: {records[plate]['discounts']}") 
            else:
                print("Discount cancelled.")

    # 3. Pay and exit (only card)
    elif number == "3":
        plate = select_vehicle(records)                                            # through already defined function, search for vehicle and select
        if plate != None:
            exit_time = input("Exit time (HH:MM): ")                               # because it is simulation, the exit time should be set
            exit_minutes = time_to_minutes(exit_time)                              # through already defined function, convert the input time to minutes
            entry_minutes = time_to_minutes(records[plate]["entry"])               # get entry time of selected car

            if exit_minutes == None:                                               # through already defined function, if input time is not proper, refuse
                print("Invalid time.")
            elif exit_minutes < entry_minutes:                                     # if the exit is earlier than the entry, refuse
                print("Exit time is earlier than entry time.")
            else:
                total = exit_minutes - entry_minutes                               # calculate the total stayed time
                remain = remaining_minutes(total, records[plate]["discounts"])     # through already defined function, calculate the remaining time
                fee = calculate_fee(remain)                                        # through already defined function, calculate the total fee with remaining time
                print(f"Parked {total} min | Charged {remain} min | Fee {fee} KRW")

                answer = input("Pay by card? (y/n): ").lower()                     # ask if they pay now, and receive the characters as lower letter
                if answer == "y":
                    history.append({"plate": plate, "entry": records[plate]["entry"], "exit": exit_time, "fee": fee})  # save that record to history(list)
                    del records[plate]                                                                                 # then, delete the record in records(dictionary)
                    print(f"Paid {fee} KRW. Thank you!")
                else:
                    print("Payment cancelled.")

    # 4. History
    elif number == "4":
        if len(history) == 0:
            print("No payments yet.")
        else:
            total_income = 0                                                         # to calculate the total income in for loop 
            for receipt in history:                                                  # loop the history list, and print the information in it
                print(f"  {receipt['plate']} {receipt['entry']} -> {receipt['exit']} | {receipt['fee']} KRW")
                total_income = total_income + receipt["fee"]                         # calculate the total income with paid case
            print(f"Total collected: {total_income} KRW")

    # Other input
    else:
        print("Choose 0-4.")        # refuse other inputs