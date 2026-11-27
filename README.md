# Lost & Found Management System

A beginner-level Python console program for managing lost and found items. Users can report items they have lost or found, search for them, view all reports, and remove items.

This was a group lab project for the course Introduction to Computational Thinking and Programming (ADS 100) at Green University of Bangladesh.

## Features
- Report a lost item (item name, location, date, description, owner's name)
- Report a found item (item name, location, date, description, finder's name)
- Search for an item by name across both lost and found items (the search ignores capital letters and also matches part of a name)
- Show all lost and found items
- Remove a lost or found item by name
- Shows a clear message when there are no items or no matching items
- Menu keeps running until the user chooses Exit

## Python concepts used
- Lists and dictionaries (each item is stored as a dictionary inside a list)
- Functions
- input() and print()
- if, elif, and else
- for loops and a while loop
- String methods such as .lower()
- append(), remove(), len(), and enumerate()
- return inside a function

## How to run
1. Install Python 3
2. Download lost_and_found.py
3. Open a terminal in the same folder and run:

   python3 lost_and_found.py

4. Choose an option from the menu (1-6)

## Menu options
1. Report Lost Item
2. Report Found Item
3. Search Item
4. Show All Items
5. Remove Item
6. Exit

## Note
Items are stored only while the program is running. When the program is closed, the reported items are cleared.

## Group Members
- Sun-E-Ara Awal
- Zulker Nain Shimanto
- Arafin Himel

Course Instructor: Wahia Tasnim
