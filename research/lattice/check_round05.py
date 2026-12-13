"""Optional cross-check. Takes the path to Round 05 as a command-line argument."""
import sys
sys.path.insert(0,sys.argv[1])
import carrier
from lattice import H,T
assert carrier.H==H and carrier.W*carrier.eps==T
print('All 64 entries agree with Round 05 before reindexing.')
