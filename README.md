# Humanoid Walking in Wind

We compared two Unitree G1 walking policies in simulated steady wind and gusts.

**Simulation data + analysis** · Python · CSV

[Project gallery](https://anu-kumarakurup-robotics.mortyyy.chatgpt.site/#project-wind) · [Project brief (PDF)](https://anu-kumarakurup-robotics.mortyyy.chatgpt.site/files/humanoid-wind-study.pdf)

<img src="preview.jpg" width="640" alt="Segment drag forces">

Run `python compare_wind.py` after extracting this folder. Python 3.9 or later is sufficient. The script works offline.

This package contains a subset of the NYU project’s simulation measurements and a new analysis script written for the portfolio. It reproduces the eight pairs of values on the chart. Training and simulation require separate software, robot models and policy weights.

## What the files contain

- `baseline.csv` holds the five-run mean and sample standard deviation for each direction and condition. These are the straight walking, arms-down rows from the original baseline fall-speed table. The original table reports aggregate results only.
- `ppo_v7.csv` contains the measured fall speeds for all 40 straight walking trials with the wind-trained PPO v7 policy. Each combination uses five seeds. The script recomputes the mean and sample standard deviation from these runs.
- `compare_wind.py` validates the seed groups and prints the absolute and relative changes from the baseline.

## Reading the comparison

Wind speed is reported in meters per second at one meter above ground. The angle describes where the wind comes from relative to the robot. Zero is a headwind, +90 comes from the left, −90 from the right and 180 from behind. The two conditions are steady wind and Dryden gusts.

Higher values mean the simulated robot stayed upright into stronger wind. For a steady headwind, the mean rose from 14.6 to 21.9 m/s. The numbers describe walking trials in simulation. They do not establish physical hardware limits or long-duration standing performance.
