# DCL Scorecard Overlay

Live scorecard overlay for [Dallas Cricket League](https://dallascricket.org) matches. Polls the DCL API and renders a broadcast-style scoreboard with batsmen, bowler, ball-by-ball indicators, chase targets, and match results.

![Screenshot](screenshot.png)

## Quick Start

```bash
python serve.py --match 4589
```

This starts a local server on port 8080 and opens the overlay in your browser.

## Usage

```bash
python serve.py --match <MATCH_ID> [options]
```

| Option | Description |
|--------|-------------|
| `--match ID` | DCL match ID (opens in browser automatically) |
| `--port PORT` | Server port (default: 8080) |
| `--dark` | Dark background instead of transparent |
| `--top` | Position overlay at top of screen |
| `--no-open` | Don't auto-open browser |

### Finding a Match ID

Go to [dallascricket.org](https://dallascricket.org), open any match scorecard, and grab the ID from the URL.

### URL Parameters

You can also open `index.html` directly with query parameters:

| Parameter | Values | Default |
|-----------|--------|---------|
| `matchId` | DCL match ID | *(required)* |
| `theme` | `transparent`, `dark` | `transparent` |
| `position` | `bottom`, `top` | `bottom` |
| `poll` | Seconds between updates | `10` |

Example: `http://localhost:8080/index.html?matchId=4589&theme=dark&position=top&poll=5`

## How It Works

The local server (`serve.py`) does two things:
1. Serves the static HTML/CSS/JS overlay
2. Proxies `/api/*` requests to `https://dallascricket.org:3000/api` to avoid browser CORS restrictions

The overlay polls the DCL API every 10 seconds and updates the scorecard in real time.

## Requirements

- Python 3.6+
- No dependencies (uses only the Python standard library)

## OBS / Streaming

To use as a browser source in OBS:

1. Start the server: `python serve.py --match <ID>`
2. In OBS, add a **Browser Source**
3. Set URL to `http://localhost:8080/index.html?matchId=<ID>`
4. Set width to 1920, height to 1080
5. The transparent background will key automatically

## License

MIT
