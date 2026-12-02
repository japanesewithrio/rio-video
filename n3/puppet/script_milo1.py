"""Rio & Milo EP.1 「遅れちゃった！」 - rendered by n3/rig/milo_ep.py (image puppets, same look as ep.py episodes), not by ep.py.
Run through the puppet workflow: n3/puppet/trigger.txt = "script_milo1 <anything>". Importing this module renders
n3/puppet/out/milo_ep1.mp4 and exits before ep.py's own renderer starts."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', 'rig'))
import milo_ep
milo_ep.main(os.path.join(HERE, 'out', 'milo_ep1.mp4'))
sys.exit(0)
