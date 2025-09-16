"""Utility helpers for serving a static free-music landing page."""

from pathlib import Path
from typing import Union

FREE_MUSIC_PORTAL_HTML = """<!DOCTYPE html>
<html lang="it">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>🎵 Musica Gratis per Te</title>
    <style>
        * {
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }

        body {
            font-family: Arial, sans-serif;
            background: linear-gradient(135deg, #ff6b6b, #4ecdc4);
            min-height: 100vh;
            display: flex;
            justify-content: center;
            align-items: center;
            padding: 20px;
        }

        .container {
            background: white;
            border-radius: 20px;
            padding: 40px;
            box-shadow: 0 10px 30px rgba(0,0,0,0.2);
            text-align: center;
            max-width: 500px;
            width: 100%;
        }

        h1 {
            color: #333;
            margin-bottom: 30px;
            font-size: 2em;
        }

        .music-box {
            background: #f8f9fa;
            border-radius: 15px;
            padding: 20px;
            margin: 15px 0;
            transition: transform 0.3s ease;
        }

        .music-box:hover {
            transform: scale(1.05);
        }

        .download-btn {
            background: #4ecdc4;
            color: white;
            border: none;
            padding: 12px 30px;
            border-radius: 25px;
            font-size: 16px;
            cursor: pointer;
            transition: background 0.3s ease;
        }

        .download-btn:hover {
            background: #45b7b8;
        }

        .note {
            font-size: 12px;
            color: #666;
            margin-top: 20px;
        }
    </style>
</head>
<body>
    <div class="container">
        <h1>🎵 Musica Gratis</h1>
        <p style="color: #666; margin-bottom: 30px;">Scegli la tua canzone preferita!</p>

        <div class="music-box">
            <h3>🎸 Rock Classico</h3>
            <p>Canzoni royalty-free</p>
            <button class="download-btn" onclick="downloadMusic('rock')">Scarica Gratis</button>
        </div>

        <div class="music-box">
            <h3>🎹 Musica Classica</h3>
            <p>Opere di Mozart, Beethoven</p>
            <button class="download-btn" onclick="downloadMusic('classica')">Scarica Gratis</button>
        </div>

        <div class="music-box">
            <h3>🎧 Musica Elettronica</h3>
            <p>Beats moderni gratis</p>
            <button class="download-btn" onclick="downloadMusic('elettronica')">Scarica Gratis</button>
        </div>

        <div class="music-box">
            <h3>🌸 Musica Rilassante</h3>
            <p>Per meditare e rilassarsi</p>
            <button class="download-btn" onclick="downloadMusic('rilassante')">Scarica Gratis</button>
        </div>

        <p class="note">
            💡 Tutta la musica qui è legale e gratuita!<br>
            Proviene da siti che offrono musica free
        </p>
    </div>

    <script>
        function downloadMusic(type) {
            // Siti legali con musica gratis
            const sites = {
                'rock': 'https://www.freesoundslibrary.com/rock-music/',
                'classica': 'https://musopen.org/music/',
                'elettronica': 'https://soundcloud.com/creativecommons',
                'rilassante': 'https://www.youtube.com/audiolibrary/music'
            };
            
            alert('🎵 Sto aprendo il sito con musica gratis ' + type + '...');
            window.open(sites[type], '_blank');
        }
    </script>
</body>
</html>
"""


def get_free_music_portal_html() -> str:
    """Return the static HTML document for the free music landing page."""

    return FREE_MUSIC_PORTAL_HTML


def write_free_music_portal_html(destination: Union[str, Path]) -> Path:
    """Persist the free music landing page HTML to ``destination``.

    Parameters
    ----------
    destination:
        Either a path to the target HTML file or a directory where the helper
        should create an ``index.html`` file.

    Returns
    -------
    Path
        The concrete file path where the page was written.
    """

    path = Path(destination)

    if path.is_dir():
        output_path = path / "index.html"
    elif path.suffix:
        output_path = path
    else:
        output_path = path / "index.html"

    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(FREE_MUSIC_PORTAL_HTML, encoding="utf-8")

    return output_path
