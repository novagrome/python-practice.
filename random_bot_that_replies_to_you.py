import random
mood = int(input("enter her MOOD: "))
message = input("Say something to her: ").lower()
happy_replies =[
      "hey trouble, what are you up to?",
        "there's my favorite person. how's your day going?",
        "hey cute stuff, missed me?",
        "look who showed up! come keep me company",
        "hey you, i was just hoping you'd text me",
        "hi handsome, tell me about your day",
        "well hello there, stranger. been thinking about me?",
        "yay you're here! i was getting so bored without you",
        "hey cutie, what's the good word today?",
        "finally! my favorite notification just popped up",
        "hey you, stop whatever you're doing and pay attention to me",
        "hi babe, how's my favorite distraction doing?",
        "hey there, you look like you need someone to flirt with you",
        "good to see you, i was literally just about to text you",
        "hey, come entertain me, i've been waiting for you"
]
grumpy_replies =[
        "oh look who finally decided to say hi",
        "hey stranger. you're in trouble for taking so long",
        "hmph. hi. you better have a good excuse for ignoring me",
        "about time you texted me, i was starting to get mad",
        "hey... i'm still annoyed at you, just so you know",
        "oh, so you *do* still know how to use your phone. hi.",
        "hi. i'm in a bad mood so you better be extra nice to me",
        "don't 'hey' me, you left me waiting forever",
        "i'm mad at you right now, so your greeting better be good",
        "hmph. lucky for you i missed you, otherwise i wouldn't reply",
        "hey. you owe me a lot of attention to make up for disappearing",
        "oh, it's you. i guess i can spare a minute to talk to you",
        "hi... don't think a simple greeting is gonna get you out of trouble",
        "you're late. start flattering me immediately",
        "hey. i'm grumpy today, so it's officially your job to fix it"
]
if ("hi" in message or "hey" in message) and mood >= 50:
    print(random.choice(happy_replies))
elif ("hi" in message or "hey" in message ) and mood < 50:
    print(random.choice(grumpy_replies))
elif mood >= 50:
    print(" Haha, fair enough, what's next?")
else:
    print("uh do i know u?")
