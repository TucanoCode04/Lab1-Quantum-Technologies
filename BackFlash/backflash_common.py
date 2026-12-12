"""
Shared constants and loaders for the backflash (SP-OTDR) analysis.

All histogram files in DUT_ON/, DUT_OFF/ and WITH_Isolator/ are a single line of
1206 tab-separated integers: the counts per 100 ps time bin, measured from the
laser trigger (time zero of every event). Bin i covers [i*0.1, (i+1)*0.1) ns.
"""

from pathlib import Path
import glob

import numpy as np

HERE = Path(__file__).resolve().parent
FIG_DIR = HERE / "figures"

# ---------------------------------------------------------------- time axis
BIN_PS = 100                     # bin width [ps], same for every file
BIN_NS = BIN_PS / 1000           # bin width [ns]
N_BINS = 1206

# ------------------------------------------------------------ analysis windows
# Backflash window on the reference SPAD (Output) histogram, DUT ON.
# Starts after the internal-reflection peak (bins 917-920) has decayed to the
# DUT-OFF background level (bin 922), ends where the excess has vanished (933).
BF_FIRST_BIN, BF_LAST_BIN = 922, 933
# Internal-reflection peak (end of the 1 m fiber inside the DUT, at the chip).
REFL_FIRST_BIN, REFL_LAST_BIN = 916, 921
# Flat region used to estimate the background (reference-SPAD dark counts).
BG_FIRST_BIN, BG_LAST_BIN = 100, 800

# ------------------------------------------------------- channel efficiency
# Optical power before/after the DUT -> reference-SPAD path [mW]
P_BEFORE_MW = np.array([1.476, 1.490, 1.473, 1.473, 1.484])
P_AFTER_MW = np.array([1.099, 1.081, 1.086, 1.081, 1.081])
_ratios = P_AFTER_MW / P_BEFORE_MW
ETA_CH = _ratios.mean()
U_ETA_CH = _ratios.std(ddof=1) / np.sqrt(len(_ratios))   # Type A only

# ------------------------------------------- reference SPAD efficiency
# Detection efficiency of the reference SPAD (value, standard uncertainty).
ETA_OTDR = 0.196
U_ETA_OTDR = 0.004

# --------------------------------------------------- acquisition settings
T_ACQ_S = 10.0                   # acquisition time of each file [s]
REP_RATE_HZ = 1e6                # laser repetition rate: one pulse every 1 us;
                                 # the histogram keeps only the first 120.6 ns
ATTENUATION_DB = 57.0            # VOA attenuation of the pulsed laser [dB]

# ------------------------------------------------------------- fiber check
C_LIGHT = 299_792_458.0          # [m/s]
N_FIBER = 1.468                  # group index of SMF-28 at 1550 nm
L_INTERNAL_FIBER = 1.0           # [m] fiber inside the DUT package


# Time axis of the histograms, in ns.
# Returns the LEFT edge of every bin: bin i starts at i * 0.1 ns.
# Used as x-axis of all the plots (with step(where="post")).
def time_axis_ns(n_bins=N_BINS):
    return np.arange(n_bins) * BIN_NS


# Read ONE histogram file (DUT_ON/..., DUT_OFF/..., WITH_Isolator/...).
# Each file is a single line of 1206 tab-separated integers = counts per bin.
# Returns a 1-D numpy array of length 1206.
def load_histogram(path):
    return np.loadtxt(path, delimiter="\t")


# Read ALL the repeated acquisitions inside a folder (01.txt, 02.txt, ...).
# subfolder : path relative to BackFlash/, e.g. "DUT_ON/Output".
# Returns a 2-D array of shape (n_files, 1206): one row per acquisition.
# Files are sorted by name so row 0 = 01.txt, row 1 = 02.txt, ...
# Raises an error if the folder has no .txt file (wrong path).
def load_set(subfolder):
    files = sorted(glob.glob(str(HERE / subfolder / "*.txt")))
    if not files:
        raise FileNotFoundError(f"No .txt files in {HERE / subfolder}")
    return np.array([load_histogram(f) for f in files])


# Read the Histogram_*.txt file (internal-reflection check of the DUT).
# Different format from the others: two columns, 'Time (ps)' and
# 'Counts per bin', with one header line.
# Returns (time in ns, counts, file name) -> used for figure 6.
def load_internal_reflection_check():
    path = next(HERE.glob("Histogram_*.txt"))
    data = np.loadtxt(path, skiprows=1)
    return data[:, 0] / 1000.0, data[:, 1], path.name   # time [ns], counts


# Background level = mean counts per bin in the flat region
# (bins BG_FIRST_BIN..BG_LAST_BIN = 10-80 ns, far from any peak).
# This is the reference SPAD's dark-count floor.
# Works on one histogram (1-D) or on a set of acquisitions (2-D, one value
# per acquisition), because it averages along the last axis.
def background_per_bin(hist):
    return hist[..., BG_FIRST_BIN:BG_LAST_BIN + 1].mean(axis=-1)


# Sum of the counts between bin 'first' and bin 'last' (both included).
# Works on 1-D (one histogram) or 2-D (one sum per acquisition).
def window_sum(hist, first, last):
    return hist[..., first:last + 1].sum(axis=-1)


# Net backflash counts N_bf, for each acquisition (or for a summed histogram).
#
#   raw    = counts in the backflash window (bins BF_FIRST_BIN..BF_LAST_BIN)
#   N_bf   = raw - n_win * (background per bin)
#          = raw - n_win * bg_sum / n_bg
#   u(N_bf) = sqrt( raw + (n_win / n_bg)^2 * bg_sum )
#
# n_win = number of bins in the backflash window (12)
# n_bg  = number of bins in the background region (701)
# The uncertainty is Poisson: u(raw) = sqrt(raw), u(bg_sum) = sqrt(bg_sum),
# propagated through the subtraction.
# output_on : histograms of the reference SPAD with the DUT ON.
# Returns (N_bf, u(N_bf)).
def backflash_counts(output_on):
    n_win = BF_LAST_BIN - BF_FIRST_BIN + 1
    n_bg = BG_LAST_BIN - BG_FIRST_BIN + 1
    raw = window_sum(output_on, BF_FIRST_BIN, BF_LAST_BIN)
    bg_sum = window_sum(output_on, BG_FIRST_BIN, BG_LAST_BIN)
    n_bf = raw - n_win * bg_sum / n_bg
    u_n_bf = np.sqrt(raw + (n_win / n_bg) ** 2 * bg_sum)
    return n_bf, u_n_bf


# Create BackFlash/figures/ if it does not exist and return its path.
def setup_figure_dir():
    FIG_DIR.mkdir(exist_ok=True)
    return FIG_DIR
