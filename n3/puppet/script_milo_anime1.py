"""Rio & Milo EP.1 as a vertical anime video (Wan 2.2 clips) - rendered by n3/rig/milo_anime.py, not ep.py.
Trigger: n3/puppet/trigger.txt = "script_milo_anime1 <ts>" -> n3/puppet/out/milo_anime_ep1.mp4"""
import os, subprocess, sys
try:
    import cv2  # noqa: F401  (lip-sync tracking)
except ImportError:
    subprocess.run([sys.executable, '-m', 'pip', 'install', '-q', 'opencv-python-headless'], check=True)
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', 'rig'))
import milo_anime
milo_anime.main(os.path.join(HERE, 'out', 'milo_anime_ep1.mp4'))
sys.exit(0)
