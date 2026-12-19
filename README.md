# 🧠 Memory Match Game

An interactive Memory Match Game developed using **Python** and **Tkinter**, featuring Single Player and Player vs. Computer modes.

## 🎮 Features

- **Single Player Mode:** Test your memory by finding matching pairs.
- **Player vs. Computer Mode:** Challenge a computer opponent.
- **Multiple Difficulty Levels:** Choose the level that suits you.
- **Score Tracking:** Keep track of players' scores.
- **Timer:** Track the time spent playing.
- **Animations & Sound Effects:** Enjoy an interactive gaming experience.
- **Interactive GUI:** A graphical user interface built with Tkinter.

## 🤖 Computer Opponent Strategy

The computer opponent uses a **Memory-Based Strategy** to make decisions instead of relying entirely on random choices.

The strategy works as follows:

1. **Card Memory:** The computer stores information about previously revealed cards, including their positions and identities.
2. **Known Pair Detection:** It checks its memory to find two cards with the same identity.
3. **Unknown Card Selection:** If no known pair is available, it prioritizes cards that it has not memorized before.
4. **Second Card Selection:** After revealing the first card, it searches its memory for another card with the same identity.
5. **Random Selection:** If no matching card is known, it chooses randomly from the available cards.

This approach combines memory, conditional decision-making, and random selection.

## 🛠️ Technologies Used

- Python
- Tkinter
- Pygame
- Random Module
- Time Module

## 📁 Project Structure

```text
Memory-Match-Game/
│
├── memory_game.py
├── memory.py
├── Person.txt
├── animals/
├── sounds/
└── README.md
```

## ▶️ How to Run

1. Make sure Python is installed on your computer.
2. Install the required library:

```bash
pip install pygame
```

3. Clone the repository:

```bash
git clone https://github.com/mariamkhaled1234/Memory-Match-Game.git
```

4. Navigate to the project folder.
5. Run the game:

```bash
python memory_game.py
```

## 👩‍💻 Team Members

This project was developed collaboratively by:

- Mariam Khaled
- Mariam Saeed
- Mariam Elsayed
- Maryam Ahmed
- Mariam Sayed  
- Mariam Negm Eldin

## 📌 What We Learned

Through this project, we strengthened our Python programming skills, practiced GUI development, implemented game logic and a memory-based strategy, and improved our problem-solving and teamwork skills.

---

⭐ If you find this project interesting, feel free to explore the repository!
