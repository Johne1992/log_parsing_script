"""
Script Name: log_parsing_script.py
Description: Parses server logs to detect and flag suspicious authentication failures.
Author: John Esslinger
"""

import os

if __name__ == '__main__':
    #set script up to search for test document in same directory as this script is located
    script_dir = os.path.dirname(os.path.abspath(__file__))
    file_path = os.path.join(script_dir, 'auth.log.txt')

    failcount = 0 #establish variable for tracking how many failed attempts occurred

    #have it find the test document to search for failed password attempts from activity log
    with open(file_path, "r") as file:
        log_entries = file.readlines()
    #parameters for it to search for
        for line in log_entries:
            if "incorrect" in line.lower() or "failed" in line.lower() or "invalid" in line.lower():
                failcount +=1
                print(line)

        print(f"\nTotal attempts flagged: {failcount}")
