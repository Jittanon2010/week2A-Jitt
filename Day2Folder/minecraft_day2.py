# AT THE END OF LESSON, COPY YOUR CODE FROM MINECRAFT HERE.
# THIS IS SO THAT YOU HAVE A RECORD OF YOUR CODE FROM MINECRAFT CODE BUILDER
def on_chat8(height):
    for i in range(height):
        agent.destroy(FORWARD)
        agent.destroy(UP)
        agent.move(UP, 1)
        agent.collect_all()
        


    agent.move(DOWN, height)
    agent.collect_all()

player.on_chat("chop", on_chat8)

def on_chat9(height):
    agent.destroy(DOWN)
    agent.move(DOWN, 1)
    

    for i in range(height):
        agent.destroy(FORWARD)
        agent.destroy(DOWN)
        agent.move(FORWARD, 1)
        agent.collect_all()


player.on_chat("mine", on_chat9)


def on_chat10():
    agent.place(FORWARD)

    for i in range(33):
        agent.move(RIGHT, 1)
        agent.place(FORWARD, 1)
    
player.on_chat("build", on_chat10)