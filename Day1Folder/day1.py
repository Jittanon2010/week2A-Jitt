# Write all your codes for Day 1 here.
# COMMENT out the previous task before going on to the next task
print("hello from Jitt")
print("wake up, go toilet")
print("take toothbrush")
print("brush my teeth")
print
########################################################################
# Task 1:



########################################################################
# Task 2:

# You should print out
# - Your name
# - How old you are
# - What school do you attend
# - If you had $2,000 as a reward, what would you buy?
print("Jitt")
print("16")
print("Sengkang secondary")
print("investment")

# ctrl ? - add or remove commenys or hash tag
# ctrl z - undo 


########################################################################
# Task 3:

my_bank = 1000000000000000000000
my_school = "Sengkang Secondary School"
print("I have so much money in my bank, $" , my_bank)
print("I love studying in" + my_school)

########################################################################
# Task 4:



########################################################################
# Task 5:

# 1. Create a variable called **name**. Assign your name to it
# 2. Create a variable called **food**. Assign your favourite food to it
# 3. Join the variables with a sentence using the "+" operator
# 4. Example Output: My name is [John]. I like [bananas]

my_name = "Jitt"
fav_food = "Bubble tea"
print("My name is" + my_name)
print("I like to eat")




########################################################################
# Task 6:



########################################################################
# Task 7:
# define it once
def collect_gems():
    print("I want diamonds")
    print("I want emeralds")

# use it again and again
collect_gems()
collect_gems()
collect_gems()


########################################################################
# Additional exercises:
def on_chat():
    agent.teleport_to_player()
player.on_chat("tp", on_chat)

def on_chat2():
    agent.turn(LEFT)
player.on_chat("turnleft", on_chat2)

def on_chat3():
    agent.turn(RIGHT)
player.on_chat("turnright", on_chat3)


def on_chat4(steps):
    agent.move(FORWARD, steps)
player.on_chat("fwd", on_chat4)

def on_chat5(counter):
    agent.move(UP, counter)
player.on_chat("up", on_chat5)

def on_chat6(counter):
    agent.move(DOWN, counter)
player.on_chat("down", on_chat6)

def on_chat7(steps):
    agent.move(BACK, steps)
player.on_chat("back", on_chat7)

def MoveSteps():
    agent.move(FORWARD, 4)
    agent.move(LEFT, 4)
    agent.move(FORWARD, 3)   
player.on_chat("move", MoveSteps)

def MoveSteps():
    agent.move(FORWARD, 4)
    agent.move(LEFT, 4)
    agent.move(FORWARD, 3)   
player.on_chat("move", MoveSteps)

def MoveSteps1():
    agent.move(UP, 3)
    agent.move(FORWARD, 7)
    agent.move(DOWN, 3)
player.on_chat("move1", MoveSteps1)