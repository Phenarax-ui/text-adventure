# Text Adventure

A fantasy text adventure narrated by a local AI. You type what you want to do, and a language model running on your own machine writes the story around your choices. Combat, loot and your inventory are handled by Python, so the rules stay consistent while the AI handles the storytelling.

Everything runs locally through [Ollama](https://ollama.com). No cloud API, no account, nothing leaves your computer.

## Features

- **AI narrator:** `gemma3:12b` writes each scene and reacts to whatever you type
- **Turn-based combat:** attack, defend, or flee, with randomized damage
- **Loot with rarity:** every win rolls for a drop, with a 10% chance at rare items
- **Persistent inventory:** your gear is saved with your story
- **Save and resume:** quit anytime and pick up where you left off

## Requirements

- Python 3.10 or newer
- [Ollama](https://ollama.com) installed and running
- The `gemma3:12b` model
- The `requests` library

## Setup

```bash
ollama pull gemma3:12b
pip install requests
git clone git@github.com:Phenarax-ui/text-adventure.git
cd text-adventure
python3 game.py
```

## How to play

Type anything to act in the story, like `search the chamber` or `climb the stairs`. When the narrator offers lettered options, you can also just type the letter.

| Command     | What it does                          |
|-------------|---------------------------------------|
| `fight`     | Start a battle                        |
| `inventory` | Show what you're carrying             |
| `save`      | Save your progress                    |
| `quit`      | Save and exit                         |

In battle, type `attack`, `defend`, or `flee`.

## Project structure

| File           | Job                                                       |
|----------------|-----------------------------------------------------------|
| `game.py`      | Main loop: talks to the narrator, handles commands, saves |
| `battle.py`    | Combat system                                             |
| `loot.py`      | Loot tables and rarity rolls                              |
| `inventory.py` | Adding, showing, and removing items                       |

## Roadmap

- Using items (drink a Health Potion to heal in battle)
- Equipment that changes combat stats
- More enemy types
- Smarter story memory for long adventures

## About

Built while learning Python. It's a hands-on project for practicing functions, loops, dictionaries, modules, file saving, and working with local AI models.
