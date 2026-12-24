# JINGLE PI by Jacob F. (T3NSHI) | https://github.com/tenshi-net
#
# This script is a blend of my own code and AI assistance, as I'm still pretty novice at Python and coding in general.
# If I had more time to get the project done (I finished this version early on Christmas Eve 2026), I would've tried to go further in my Python course and do it all manually.
# Next year, I aim to try to redo the project from the ground up with better circuits and code that's 100% mine, as this taught me some things I didn't know.
# Either way, Merry Christmas and I hope you enjoy building this simple, but festive project!

from machine import Pin, PWM
import time

# Color wiring definitions. If you use a different set of pins, alter accordingly.
red_LED = Pin(20, Pin.OUT)
blu_LED = Pin(19, Pin.OUT)
gre_LED = Pin(18, Pin.OUT)

# Defines buzzer GPIO pin and tells it to start silent.
buzzer = PWM(Pin(2))
buzzer.duty_u16(0)

# Matches wiring definitions to color definitions.
colors = [red_LED, blu_LED, gre_LED]

# Function for turning LEDs off.
def led_off():
    for led in colors:
        led.value(0)
            
# Function for powering LEDs on.
def led_on(i, on=True):
    colors[i].value(1 if on else 0)

# Defines note frequencies in hertz (Hz), in the fifth octave. Needed AI's help for this and the light tempo section the most.
C5, D5, E5, F5, G5 = 523, 587, 659, 698, 784

# Aligns frequencies with the tempo of the song.
notes = [
    E5,E5,E5,  E5,E5,E5,  E5,G5,C5,D5,E5,
    F5,F5,F5,F5,  F5,E5,E5,E5,E5,  D5,D5,E5,D5,  G5,
    E5,E5,E5,  E5,E5,E5,  E5,G5,C5,D5,E5,
    F5,F5,F5,F5,  F5,E5,E5,E5,  G5,G5,F5,D5,  C5,
    0
]

# Defines beats for light tempo.
# 1 = eight, 2 = quarter, 3 = dotted quarter, 4 = half
beats = [1,1,2,  1,1,2,  1,1,2,1,3,
         1,1,1,1,  1,1,1,1,2,  1,1,1,1,  2,
         1,1,2,  1,1,2,  1,1,2,1,3,
         1,1,1,1,  1,1,1,2,  1,1,1,1,  4,
         4]

# beat_len defines the length of the beat in milliseconds. Meanwhile, gap_note defines length of gap. Enables LEDs to blink separately instead of constant power-on.
beat_len = 175
gap_note = 30
buzz_vol = 3000 # Try different values for volume changes! This starts relatively quiet but you can get louder with it.

# Cycles through the song with the LEDs.
i = 0
while True:
    led_off()
    led_on(i % 3)
    
    if notes[i] != 0:
        buzzer.freq(notes[i])
        buzzer.duty_u16(buzz_vol)
    else:
        buzzer.duty_u16(0)
        
    time.sleep_ms(int(beats[i] * beat_len) - gap_note)
    
    led_off()
    buzzer.duty_u16(0)
    time.sleep_ms(gap_note)
    
    i = (i + 1) % len(beats)
