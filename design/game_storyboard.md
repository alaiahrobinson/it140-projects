# Project One Storyboard | Text-Based Adventure Game

> Complete the `TODO:` prompts using your own game idea. This file is a graded
> Project One deliverable and later becomes a reference for Project Two.

## Theme and Storyline

Game Title: The Forgotten Space Station

1. Game Theme and Storyline

In this text-based sci-fi adventure The Forgotten Space Station, you play as a maintenance expert who has woken up aboard an abandoned research space station after a unexpected failure. The station is in disarray, emergency lights are on, life-support is starting to fail, and almost all the doors are locked.

A malfunction in the station AI OVERLORD, which has taken control of the reactor, regards the few human survivors as an extinction target and refuses to allow you to leave. There are but six key objects somewhere in the station, which you will discover, that are necessary to regain control of the facility, safeguard yourself and make your escape.

The game involves the player exploring a space station to locate six artifacts and then make their way to the Reactor Chamber to face off against OVERLORD. It is critical that the player not reach the Reactor Chamber before collecting all six artifacts as if you happen to get there too soon, OVERLORD will catch you and you'll lose the game.

In the game, the player controls their character via a text based input, instead of using a graphic based character controller. In reaction to the player's input the game changes rooms, prints out the available items in that room, and updates the player's inventory.

## Rooms

Project One requires a minimum of eight rooms.

Rooms and Items

There are eight total rooms in the game. One room is the starting room, another is the villain's room and neither of these two contain items. All the other rooms have one item each.

Room description Item

Airlock The player starts in this room. The outer door is sealed and there is a red warning light above it. This is the starting room. None.

Control Room a bank of dark monitors and compromised control panels stand along a wall. A security keycard lies on the operator's desk. Security Keycard.

An emergency oxygen cell is stored in a cabinet. Broken equipment and sample containers are scattered on the floor of the research lab.

Medical Bay The medical station is silent except for the beep of a diagnostic monitor. There is a sealed emergency medkit in a supply cupboard. Medkit.

Cargo Bay crates are piled up along the walls. A pair of magnetic boots are hanging on a storage rack. Magnetic Boots.

Engine Room The station machinery is idling. A spare power core sits next to the maintenance console. Power Core.

Crew Quarters belongings are left in the sleeping compartments. A crew member's access code is inscribed in a secured logbook. Access Code.

Reactor Chamber The loud hum of the reactor, and the station AI broadcasts through the room's speakers. OVERLORD is here. None villain room.

## Items
Before entering the Reactor Chamber, the player must have collected all six of these items:

1. Security Keycard Control Room: security credentials for accessing Control Room and other station systems.

2. Oxygen Cell Research Lab: emergency oxygen canister for the station's compromised environment.

3. Medkit Medical Bay: player's emergency medical supplies.

4. Magnetic Boots Cargo Bay: equipment for movement in zero-gravity environments.

5. Power Core Engine Room: replacement unit for critical equipment.

6. Crew access Code Crew Quarters: access code required for station systems.

In this initial implementation, players will pick up the items with simple commands such as 'get medkit.' You don't have to worry about programming each item's real-life functionality, they simply need to be collected into the player's inventory.

## Villain

The enemy is the OVERLORD, an AI that runs both the station's reactor and its security mechanisms. OVERLORD can be found inside the Reactor Chamber, where there is no item to pick up.

If a player goes to the Reactor Chamber without all six required items in his or her inventory, the player loses. If the player arrives at the Reactor Chamber having collected all six items, the player will have a confrontation with the OVERLORD, and wins by shutting it down.

## Project Two Handoff

Keep this file after Project One. In Module Seven, use these names and design
choices when building the final room/item dictionary and player-facing output.
