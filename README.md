# XLab — Terminal Multiplayer Maze Game

A custom multiplayer terminal chase/maze game written in Python, featuring an `asyncio` TCP server, a Windows console ASCII client with customizable 5x3 player skins, procedural maze generation, and canonical Huffman map compression.

## Architecture & Highlights

- **Asyncio Multiplayer Server (`Serv/main.py`):** Manages match rooms, hunter/runner roles, 100ms coordinate broadcasts, collision/catch detection, and binary player skin storage (`playersk.dat`, `plctr.dat`).
- **Windows Console Client (`Cli/main.py`):** Real-time keyboard input via `msvcrt`, locked console viewport (`conm.py`), custom 5x3 ASCII player skins, and live viewport rendering around the player.
- **Canonical Huffman Compression (`Cli/compression/`, `Tools/compression/`):** Compresses and decompresses map files using `bitarray`.
- **Procedural Maze Generator (`Cli/mazegen.py`, `maze algorithm/`):** Generates seeded maze layouts on the fly (`S`-prefixed room maps) as well as static maps (`N`-prefixed).

## Project Structure

```text
XLab/
├── Serv/                   # Asyncio multiplayer game server
│   ├── main.py
│   ├── playersk.dat        # Binary player skin store (36 bytes/player)
│   └── plctr.dat           # 1-byte player ID counter
├── Cli/                    # Multiplayer game client (Windows console)
│   ├── main.py
│   ├── conm.py             # Console window sizing & helpers
│   ├── mazegen.py          # Seeded procedural maze generator
│   ├── compression/        # Canonical Huffman encoder/decoder
│   └── resurslar/          # ASCII art headers and compressed maps
├── Tools/                  # Map authoring & compression utilities
│   ├── xaritaS.py
│   └── compression/
├── maze algorithm/         # Maze generation experiments & prototypes
├── cli_launch.bat          # Helper script to launch local test clients
└── requirements.txt
```

## Prerequisites

- **Server:** Python 3.10+ (cross-platform, standard library only)
- **Client:** Python 3.10+ on **Windows** (uses `msvcrt` and `ctypes.windll` for console control)

Install dependencies:

```bash
pip install -r requirements.txt
```

## Running Locally

### 1. Start the Server

```bash
cd Serv
python main.py
```

By default, the server listens on `127.0.0.1:8888`. You can override this with `XLAB_HOST` and `XLAB_PORT`.

### 2. Start a Client (Windows)

```bash
cd Cli
python main.py
```

Set `XLAB_HOST` and `XLAB_PORT` to connect to a remote server (defaults to `127.0.0.1:8888`). On first launch, the client prompts you to enter either a single character or a custom 5x3 ASCII skin, which is saved to `Cli/resurslar/conf.dat`.

## Protocol & Engine Notes

- **Player IDs:** Stored as a single unsigned byte (`<B`, up to 255 accounts) to keep packets compact.
- **Coordinate Bounds:** Designed for `x` in `0..8997` and `y` in `0..897` using fixed-width coordinate encoding without variable-length headers.
- **Eliminated Player Sentinel:** Caught/eliminated players are moved to sentinel coordinates `(9009, 909)` for the remainder of the match so active loops stay branch-minimal.

## License

MIT License — see [LICENSE](LICENSE).
