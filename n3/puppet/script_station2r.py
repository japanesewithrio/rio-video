"""Rio & Milo EP.2 (code-drawn, 今、出たところ): text layer over n3/rig/st/base.mp4 -> n3/puppet/out/station_ep2.mp4
Trigger: n3/puppet/trigger.txt = "script_station2r <ts>" """
import os, subprocess, sys
try:
    import cv2  # noqa: F401  (milo_anime -> lipsync imports it)
except ImportError:
    subprocess.run([sys.executable, '-m', 'pip', 'install', '-q', 'opencv-python-headless'], check=True)
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', 'rig'))
import station_overlay
station_overlay.main(os.path.join(HERE, '..', 'rig', 'st', 'base2_run.mp4'), os.path.join(HERE, '..', 'rig', 'st', 'timeline2_run.json'),
                     os.path.join(HERE, 'out', 'station_ep2_run.mp4'))
sys.exit(0)
