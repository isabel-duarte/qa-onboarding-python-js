"""Exercise 2: import and reuse.

Read part4_tools.py first. Import what you need from it at the top of this
file. Do not copy its code here.

make_titles(count)
    Returns a list of `count` titles, numbered from 1, made with make_title().
    make_titles(3)  ->  ["Generated ticket 1", "Generated ticket 2", "Generated ticket 3"]
    make_titles(0)  ->  []

is_known_priority(priority)
    True when priority is in PRIORITIES, otherwise False.
    is_known_priority("high")    ->  True
    is_known_priority("urgent")  ->  False

priority_counts(count)
    Calls pick_priority() for the numbers 1 to `count` and returns a dict
    with how many times each priority came up. A priority that never came
    up is left out.
    priority_counts(6)  ->  {"low": 2, "medium": 2, "high": 1, "critical": 1}
    priority_counts(2)  ->  {"low": 1, "medium": 1}
"""


from part4_tools import make_title

def make_titles(count):
    count_titles = []
    for title in range (1,count +1):
        count_titles.append(make_title(title))
    return count_titles



from part4_tools import PRIORITIES

def is_known_priority(priority):
    if priority in PRIORITIES:
        return True
    else:
        return False



from part4_tools import pick_priority

def priority_counts(count):
    count_priority = {}
    for num in range(1, count + 1):  
        priority = pick_priority(num)   
        if priority in count_priority:  
            count_priority[priority] = count_priority[priority] + 1 
        else:
            count_priority[priority] = 1 
    return count_priority

# When your functions exist, remove the "# " from the start of the lines below and run
# this file. They run only when you run the file, not when the checks import it.
# if __name__ == "__main__":
print(make_titles(3))
print(is_known_priority("urgent"))
print(priority_counts(6))
