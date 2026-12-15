"""Rio & Milo EP.2 long (code-drawn, cinematic, rio-story-02 look): text layer over n3/rig/st/base2.mp4 -> n3/puppet/out/station_ep2_long.mp4
Needs n3/rig/st/timeline2.json + timeline2_tags.json (written by render2.js). Trigger: "script_station2l <ts>" """
import os, subprocess, sys
try:
    import cv2  # noqa: F401
except ImportError:
    subprocess.run([sys.executable, '-m', 'pip', 'install', '-q', 'opencv-python-headless'], check=True)
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', 'rig'))
import station_overlay2
ST = os.path.join(HERE, '..', 'rig', 'st')
station_overlay2.main(os.path.join(ST, 'base2.mp4'), os.path.join(ST, 'timeline2.json'), os.path.join(HERE, 'out', 'station_ep2_long.mp4'))
sys.exit(0)
