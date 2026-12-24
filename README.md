# Jingle Pi: A Beginner-Friendly Festive Microcontroller Project

**Jingle Pi** is a MicroPython microcontroller project utilizing a Raspberry Pi Pico 2 W to blink LEDs and sound a passive buzzer to the tune of "Jingle Bells".

# Background

**This project was initially designed and written on Christmas Eve 2026.** I wanted to find a quick, easy microcontroller project to do for Christmas, just for a bit of fun. Originally, I planned to make an LED "fireplace" using an Arduino Uno, but ran out of time to gather the crafting materials, so I just opted for a less pretty but still interesting Christmas song player. It's nothing spectacular, and I had to get some help from AI for a couple spots (as I'm still very novice with my Python/coding skills), but it turned out quite well as a fun project to do for Christmastime as it's not very difficult to set up once the code was fleshed out!

Had I had more time, I would've made a cleaner circuit and coded everything on my own, but I was strapped for time and too early in my Python learning to pull the whole thing off right now. _Something to improve for next year!_

I have a quick [video demonstration](https://www.youtube.com/watch?v=af-UbnhFUf0) over on my newly-created Youtube channel.

## How to use

Once you wire up your circuits (see my [Wokwi sketch](https://wokwi.com/projects/484286624270195713) for an example), either copy the code from `jingle_pi.py` into the script editor you use with your Pico. Ensure your pins are set up correctly: if you do a different setup than my own, make sure you account for that in the script. 

You can also change the volume of the song through the `buzz_vol` variable on line 55; I set it quiet by default in case you're working as people are sleeping (as I was), but you can amp it up if you want it louder.

> [!NOTE]
> _The Pico 2 W is not explicitly required, this should run on a standard Pico or Pico 2. Just make sure you double-check the pinout, as there are some small differences._
