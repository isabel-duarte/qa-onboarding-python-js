"""Exercise 3: counting and grouping with a dict.

Each function takes a list of tickets. A ticket is a dict with at least
"title", "status" and "priority".

count_by_status(tickets)
    Returns a dict: each status that appears, and how many tickets have it.
    Statuses that do not appear are left out.

    count_by_status([
        {"title": "A", "status": "open", "priority": "low"},
        {"title": "B", "status": "closed", "priority": "high"},
        {"title": "C", "status": "open", "priority": "high"},
    ])
    ->  {"open": 2, "closed": 1}

titles_by_priority(tickets)
    Returns a dict: each priority that appears, and the list of titles with it,
    in the order they came.

    titles_by_priority(the same list)
    ->  {"low": ["A"], "high": ["B", "C"]}
"""


def count_by_status(tickets):
    status_count = {}
    for ticket in tickets:
        status = ticket["status"]
        
        if status in status_count:
            status_count[status] = status_count[status] + 1
        else:
            status_count[status] = 1

    return status_count


def titles_by_priority(tickets):

    titles_dict = {}
    for ticket in tickets:
        priority = ticket["priority"]
        title = ticket["title"]

        if priority in titles_dict:
            titles_dict[priority].append(title)
        else:
            titles_list = []
            titles_list.append(title)
            titles_dict[priority] = titles_list
    return titles_dict


# Try your functions.
examples = [
    {"title": "A", "status": "open", "priority": "low"},
    {"title": "B", "status": "closed", "priority": "high"},
    {"title": "C", "status": "open", "priority": "high"},
]
print(count_by_status(examples))
print(titles_by_priority(examples))
