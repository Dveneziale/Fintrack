

 December 9, 2026
File reading: Each line contains four different values separated by commas. Using strip() and split(",") separates the values so they can be stored in a Transaction object.

 December 10, 2026
Input validation: Entering letters instead of a number can cause an error. A loop checks each character and asks for another amount if the input is invalid.

 December 11, 2026
Monthly matrix: Months start at 1 but list indexes start at 0. Subtracting 1 from the month puts the spending in the correct column.

 December 12, 2026
Refund matching: Purchases and refunds have opposite amounts. Sorting by amount and moving two pointers finds pairs that cancel out. Rounding the total to two decimal places avoids small rounding errors.

 December 13, 2026
Date search: Sorting dates as strings can put them in the wrong order. Converting dates into numbers with the year first fixes the order. The recursive search checks both sides of a match to find other transactions on the same date.

 December 14, 2026
Testing: I got a file not found error because I spelled transactions.txt wrong. I also tried viewing the category summary before loading the transactions. I corrected the filename and loaded the data before testing the summary.
