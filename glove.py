#!/usr/bin/python3

import RPi.GPIO as GPIO
import time
import espeak.core
import os

#set up the gpio pins
GPIO.setmode(GPIO.BCM)

GPIO.setup(4, GPIO.IN, pull_up_down=GPIO.PUD_UP)
GPIO.setup(23, GPIO.IN, pull_up_down=GPIO.PUD_UP)
GPIO.setup(25, GPIO.IN, pull_up_down=GPIO.PUD_UP)
GPIO.setup(8, GPIO.IN, pull_up_down=GPIO.PUD_UP)

dot = GPIO.input(4)
dash = GPIO.input(23)
space = GPIO.input(25)
send = GPIO.input(8)

#morse code dictonary
morse = {
    "dotdash" : "a",
    "dashdotdotdot" : "b",
    "dashdotdashdot" : "c",
    "dashdotdot" : "d",
    "dot" : "e",
    "dotdotdashdot" : "f",
    "dashdashdot" : "g",
    "dotdotdotdot" : "h",
    "dotdot" : "i",
    "dotdashdashdash" : "j",
    "dashdotdash" : "k",
    "dotdashdotdot" : "l",
    "dashdash" : "m",
    "dashdot" : "n",
    "dashdashdash" : "o",
    "dotdashdashdot" : "p",
    "dashdashdotdash" : "q",
    "dotdashdot" : "r",
    "dotdotdot" : "s",
    "dash" : "t",
    "dotdotdash" : "u",
    "dotdotdotdash" : "v",
    "dotdashdash" : "w",
    "dashdotdotdash" : "x",
    "dashdotdashdash" : "y",
    "dashdashdotdot" : "z",
    "dotdashdashdashdash" : "1",
    "dotdotdashdashdash" : "2",
    "dotdotdotdashdash" : "3",
    "dotdotdotdotdash" : "4",
    "dotdotdotdotdot" : "5",
    "dashdotdotdotdot" : "6",
    "dashdashdotdotdot" : "7",
    "dashdashdashdotdot" : "8",
    "dashdashdashdashdot" : "9",
    "dashdashdashdashdash" : "0"
    }

espeak.core.synth("ready")

while True:
    button = None
    message = ""

    while button != "send":
        time.sleep(0.25)
        button = None

        #record button input
        while button == None:
            dot = GPIO.input(4)
            if dot == False:
                button = "dot"
                message += "dot"

            dash = GPIO.input(23)
            if dash == False:
                button = "dash"
                message += "dash"

            space = GPIO.input(25)
            if space == False:
                button = "space"
                message += " "

            send = GPIO.input(8)
            if send == False:
                message += " "
                button = "send"
                break

    message2 = ""
    word_done = False
    counter = 0

    #change the recorded morse code to text
    while word_done == False: 
        if message == "":
            word_done = True

        elif message[0] == " ":
            message2 += " "
            message = message[1:len(message)]

        elif message[counter] == " ":
            msg = message[:counter]
            if msg in morse:
                message2 += morse[message[0:counter]]
            else:
                espeak.core.synth("error message 1")
                message = ""
                message2 = ""
                break
                
            message = message[counter + 1:len(message)]
            counter = -1

        counter += 1

    if message2 == "off":
        espeak.core.synth("shuting down now")
        time.sleep(1)
        os.system("shutdown now -h")

    #speak the message
    espeak.core.synth(message2)

