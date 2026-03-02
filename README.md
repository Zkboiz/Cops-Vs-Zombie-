COP VS ZOMBIES
==============

A 2D arcade game made in Python using the Turtle module.
You play as a pixel art cop who has to shoot down zombies
coming at you from both sides of the screen. Survive as long
as you can and rack up points.


HOW TO RUN
----------
1. Make sure Python 3 is installed on your computer
2. Download cop_vs_zombies.py
3. Open a terminal or command prompt in the same folder
4. Type: python cop_vs_zombies.py
5. The game window will open automatically

No extra installs needed. The turtle module comes built into Python
and the sprites are baked into the file so there are no missing images.


CONTROLS
--------
  W  -  move up
  S  -  move down
  A  -  move left  (cop faces left)
  D  -  move right (cop faces right)
  SPACE  -  shoot a bullet

The cop will flip to face whichever horizontal direction
you last moved in. Bullets always fire from the front.


HOW TO PLAY
-----------
Zombies spawn randomly from the left and right edges of the screen
and slowly walk toward the middle. You need to shoot them before
they cross the screen. Each zombie you hit disappears and gives
you 10 points.

Zombies keep spawning faster over time so it gets harder to keep up.
There is no health or lives system right now, the goal is just to
get the highest score you can.


TIPS
----
- You can move and shoot at the same time
- Face the right direction before shooting or bullets go the wrong way
- Try to stay near the middle so you can react to both sides
- There is a short cooldown between shots so dont just spam space


FILES
-----
  cop_vs_zombies.py  -  the entire game in one file, just run this
  README.txt         -  this file
  cop_vs_zombies_plan.txt  -  milestone and pseudocode planning doc


REQUIREMENTS
------------
  Python 3.x
  turtle (built into Python, nothing to install)
