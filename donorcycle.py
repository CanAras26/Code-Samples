#This is one of my homework assignments for the CS 333 Algorithm Analysis course. This algorithm uses the graph data structure
#to decide if a kidney donation cycle exist between donors and recipients. m variable identifies the donors and the n variable
#identifies the recipients. Each recipient has an associated donor friend which they can receive kidneys. take_input() method
#takes input from the user which consists of the target recipient, donors, recipients, donor friends and match scores between donors and recipients.
#isInCycle() method prints a boolean value which indicates if there exists a donation cycle where the target recipient can successfully
#receive a kidney. "query" variable shows the target recipient.
#I also provided sample inputs which our professors gave us for the purpose of testing our code. To run this code, you should copy and
#paste the content of the test file as an input.

def isInCycle(match_scores,donor_friends,query):
    donor_queue = []
    for i in range(len(donor_friends)):
        if match_scores[i][query] >= 60:
            if donor_friends[i] == query:
                return True
            else:
                donor_queue.append(i)
        
    while len(donor_queue) > 0:
        temp = donor_queue.pop()
        friend = donor_friends[temp]
        if friend == query:
            return True
        for i in range(len(donor_friends)):
            if match_scores[i][friend] >= 60:
                donor_queue.append(i)
        
    return False

def take_input():
    n = int(input())
    m = int(input())
    donor_friends = input().split(',')
    for i in range(len(donor_friends)):
        donor_friends[i] = int(donor_friends[i])
    match_scores = []
    for i in range(m):
        match_row = input().split(',')
        for j in range(len(match_row)):
            match_row[j] = int(match_row[j])
        match_scores.append(match_row)
    query = int(input())
    print(isInCycle(match_scores,donor_friends,query))

take_input()
