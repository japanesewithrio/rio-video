"""EP.2 long, storyboard preview in the rio-story-02 look (placeholder audio): n3/rig/st/base2_ph.mp4 -> n3/puppet/out/station_ep2_preview.mp4
Trigger: n3/puppet/trigger.txt = "script_station2p <ts>" """
import os, subprocess, sys
try:
    import cv2  # noqa: F401
except ImportError:
    subprocess.run([sys.executable, '-m', 'pip', 'install', '-q', 'opencv-python-headless'], check=True)
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', 'rig'))
import station_overlay2
ST = os.path.join(HERE, '..', 'rig', 'st')
station_overlay2.main(os.path.join(ST, 'base2_ph.mp4'), os.path.join(ST, 'timeline2_ph.json'), os.path.join(HERE, 'out', 'station_ep2_preview.mp4'))
sys.exit(0)
