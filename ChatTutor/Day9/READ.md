🧠 What is Big O Notation?

Big O Notation describes how the runtime or memory usage of an algorithm scales as the size of the input grows.


👉 In simpler terms:
It answers the question “How much slower does this get as I give it more data?”



🧠 Concept: Insertion Sort
Imagine you’re sorting playing cards in your hand 🃏
You pick one card at a time and insert it into the right position among the cards you’ve already sorted.

Unsorted: [5, 3, 8, 4, 2]

Step 1: [3, 5, 8, 4, 2]   ← 3 inserted before 5
Step 2: [3, 5, 8, 4, 2]   ← 8 already in order
Step 3: [3, 4, 5, 8, 2]   ← 4 inserted in the middle
Step 4: [2, 3, 4, 5, 8]   ← 2 moved to front
Sorted ✅