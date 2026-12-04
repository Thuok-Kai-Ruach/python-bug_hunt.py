
# Week 3 Assignment: Bug Hunt

count = 1
total = 0

# BUG: Added a colon after the while condition because Python requires it.
# BUG: Changed < 5 to <= 5 so the loop includes the number 5.
while count <= 5:
    total = total + count
    count = count + 1

# BUG: Converted total to a string using an f-string so it can be printed.
print(f"Sum of 1 to 5 is: {total}")
