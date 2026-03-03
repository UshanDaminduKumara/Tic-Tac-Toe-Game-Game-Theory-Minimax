# Tic Tac Toe – Game Theory & Minimax AI

A Tic Tac Toe game implemented using **Game Theory principles** and the **Minimax algorithm**. The project models the game as a strategic interaction between two rational agents and uses adversarial search to compute the optimal move for the AI.

---

## 🎯 Overview

This project treats Tic Tac Toe as a **zero‑sum, turn‑based game** between:
- **MAX (AI)** – tries to maximize utility  
- **MIN (Human/Player)** – tries to minimize MAX’s utility  

The AI uses the **Minimax algorithm** to explore the game tree and always chooses the optimal move. The system evaluates terminal states using utility values:
- **+1** → MAX wins  
- **-1** → MIN wins  
- **0** → Draw  

---

## 🧠 Game Theory Concepts Used

### Game Definition
A game is defined using:
- Initial state  
- Players (MAX, MIN)  
- Actions  
- Result function  
- Terminal test  
- Utility function  

### Game Tree
- Nodes represent board states  
- Edges represent moves  
- MAX and MIN alternate turns  
- Leaf nodes contain utility values  

### Zero‑Sum Setting
The gain of one player equals the loss of the other:


\[
U_A + U_B = 0
\]



---

## 🧩 Minimax Algorithm

The Minimax algorithm evaluates all possible moves and chooses the optimal one assuming perfect play.

### Applications of Game Theory in AI
- Chess, Go, Tic Tac Toe

- Network security (attacker vs defender)

- Multi‑robot coordination

- Economic decision‑making

- Strategic planning in multi‑agent systems


## System Demo Video

[Watch demo video](https://youtu.be/MvmJScimv2E)
![alt text](assets/image.png)
> “The user interface was generated using Vibecoding, and the AI logic and Minimax algorithm were implemented by me based on concepts from Artificial Intelligence: A Modern Approach by S. Russell and P. Norvig.”
