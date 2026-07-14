# Jollipop
become jolly today! wear a motorized propellor hat and carry a comically oversized lollipop. life is all sunshine and rainbows :) ! 

## Poster
![poster](assets/POSTER.png)

## Demo Video (this is the best video i think ive ever seen)
https://www.youtube.com/watch?v=aW7lNljLVsI

![build](assets/BUILD.png)

## Wiring
![wiring](assets/WIRING.png)

how it works: the brain of the microcontroller is a XIAO RP2040, and it has three purposes!
- it controls the DC motor
- it changes the led strips
- it plays sound on the speakker

the DC motors are powered by a battery connected to a 3-point lever, and because the MCU and other components take less than the battery voltage, we use a buck converter to step down to 5V from the batteries. The XIAO runs code that plays a tune on the speaker with a library, and the led strips also use a library to create a rainbow pattern.


# BOM
|Amount|Part|
|-----:|:--:|
|1|Propeller Hat|
|1|Xiao RP2040|
|1|Buck Converter|
|~10|Wires|
|1| DC motor|
|1|Led strip wheel|
|A lot|Hot glue|
|4|AA Batteries|
|1|AA battery holder
