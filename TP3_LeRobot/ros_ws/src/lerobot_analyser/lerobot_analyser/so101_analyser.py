import os
import csv
import numpy as np
import matplotlib.pyplot as plt

def main():
    TRAJ_DIR = "trajectories"   # CSV files directory
    OUTPUT_DIR = "analysis"     # Output directory for analysis results
    os.makedirs(OUTPUT_DIR, exist_ok=True)

    # List all trajectory files
    traj_files = sorted([f for f in os.listdir(TRAJ_DIR) if f.endswith(".csv")])
    if not traj_files:
        print("No trajectory found in ", TRAJ_DIR)
        exit(1)

    summary = []

    plt.figure(figsize=(12,8))

    for idx, traj_file in enumerate(traj_files, start=1):
        path = os.path.join(TRAJ_DIR, traj_file)
        print(f"\nAnalyzing {traj_file}...")

        timestamps = []
        positions = []

        # Load trajectory data
        with open(path, newline='') as csvfile:
            reader = csv.DictReader(csvfile)
            for row in reader:
                timestamps.append(float(row["timestamp"]))
                positions.append([float(row[f"j{i}"]) for i in range(1,7)])

        timestamps = np.array(timestamps)
        positions = np.array(positions)

        # Statistics calculation
        duration = timestamps[-1] - timestamps[0]
        min_pos = positions.min(axis=0)
        max_pos = positions.max(axis=0)
        dt = np.diff(timestamps)
        diffs = np.diff(positions, axis=0)
        speeds = np.abs(diffs / dt[:, np.newaxis])
        mean_speeds = speeds.mean(axis=0)

        summary.append({
            "trajectory": traj_file,
            "duration": duration,
            **{f"j{i+1}_min": min_pos[i] for i in range(6)},
            **{f"j{i+1}_max": max_pos[i] for i in range(6)},
            **{f"j{i+1}_mean_speed": mean_speeds[i] for i in range(6)}
        })

        # Plot individual trajectory
        for i in range(6):
            plt.plot(timestamps - timestamps[0], positions[:,i], label=f"Traj {idx} Joint {i+1}")

    # Plot settings
    plt.xlabel("Temps (s)")
    plt.ylabel("Position (rad)")
    plt.title("Toutes les trajectoires")
    plt.legend(fontsize="small", ncol=2)
    plt.grid(True)
    plt.tight_layout()
    output_plot = os.path.join(OUTPUT_DIR, "all_trajectories.png")
    plt.savefig(output_plot)
    plt.close()
    print(f"\nPlot saved: {output_plot}")

    # Save summary CSV
    summary_file = os.path.join(OUTPUT_DIR, "trajectories_summary.csv")
    with open(summary_file, 'w', newline='') as csvfile:
        fieldnames = summary[0].keys()
        writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
        writer.writeheader()
        for row in summary:
            writer.writerow(row)

    print(f"Summary of saved trajectories: {summary_file}")

    # Print summary to console
    for traj in summary:
        print(f"\n{traj['trajectory']}: duration={traj['duration']:.3f}s")
        for i in range(6):
            print(f"  Joint {i+1}: min={traj[f'j{i+1}_min']:.3f}, max={traj[f'j{i+1}_max']:.3f}, average speed={traj[f'j{i+1}_mean_speed']:.3f}")

if __name__ == '__main__':
    main()