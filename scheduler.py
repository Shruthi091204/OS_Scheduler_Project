import matplotlib.pyplot as plt

class Process:
    def __init__(self, pid, arrival, burst):
        self.pid = pid
        self.arrival = arrival
        self.burst = burst

# ------------------- Scheduling Algorithms -------------------

def fcfs(processes):
    processes.sort(key=lambda x: x.arrival)
    time = 0
    gantt = []
    wait_times = []
    tat_times = []

    for p in processes:
        if time < p.arrival:
            time = p.arrival
        start = time
        time += p.burst
        end = time

        gantt.append((p.pid, start, end))
        tat = end - p.arrival
        wait = tat - p.burst
        tat_times.append(tat)
        wait_times.append(wait)

    return gantt, wait_times, tat_times

def sjf(processes):
    time = 0
    completed = 0
    n = len(processes)
    visited = [False]*n
    gantt = []
    wait_times = []
    tat_times = []
    procs = processes[:]

    while completed < n:
        available = [p for p in procs if p.arrival <= time and not visited[procs.index(p)]]
        if available:
            current = min(available, key=lambda x: x.burst)
            idx = procs.index(current)
            visited[idx] = True
            
            start = time
            time += current.burst
            end = time
            gantt.append((current.pid, start, end))

            tat = end - current.arrival
            wait = tat - current.burst
            tat_times.append(tat)
            wait_times.append(wait)

            completed += 1
        else:
            time += 1

    return gantt, wait_times, tat_times

def round_robin(processes, quantum=2):
    time = 0
    gantt = []
    remaining = {p.pid: p.burst for p in processes}
    arrival_map = {p.pid: p.arrival for p in processes}

    queue = [p.pid for p in sorted(processes, key=lambda x: x.arrival)]

    while queue:
        pid = queue.pop(0)

        if time < arrival_map[pid]:
            time = arrival_map[pid]

        start = time
        exec_time = min(quantum, remaining[pid])
        time += exec_time
        end = time
        gantt.append((pid, start, end))

        remaining[pid] -= exec_time
        if remaining[pid] > 0:
            queue.append(pid)

    return gantt

# ------------------- Gantt Chart Plotting -------------------

def plot_gantt(gantt, title):
    fig, ax = plt.subplots()
    y_pos = range(len(set([p[0] for p in gantt])))
    pid_to_y = {pid: i*10 for i, pid in enumerate(sorted(set([p[0] for p in gantt])))}

    colors = ['skyblue', 'lightgreen', 'salmon', 'orange', 'purple']
    for i, (pid, start, end) in enumerate(gantt):
        ax.broken_barh([(start, end-start)], (pid_to_y[pid], 8), facecolors=colors[i % len(colors)])
    
    ax.set_yticks([pid_to_y[pid]+4 for pid in pid_to_y])
    ax.set_yticklabels([pid for pid in pid_to_y])
    ax.set_xlabel("Time")
    ax.set_ylabel("Processes")
    ax.set_title(title)
    ax.set_xlim(0, max([end for _,_,end in gantt])+1)

    plt.tight_layout()
    plt.savefig(f'output_images/{title}.png')
    plt.close()
    print(f"{title} Gantt chart saved to output_images/{title}.png")

# ------------------- Main Execution -------------------

processes = [
    Process("P1", 0, 5),
    Process("P2", 1, 3),
    Process("P3", 2, 1),
]

# Make sure output folder exists
import os
if not os.path.exists("output_images"):
    os.makedirs("output_images")

gantt_fcfs, wt1, tat1 = fcfs(processes)
print("FCFS:", gantt_fcfs)
plot_gantt(gantt_fcfs, "FCFS")

gantt_sjf, wt2, tat2 = sjf(processes)
print("SJF:", gantt_sjf)
plot_gantt(gantt_sjf, "SJF")

gantt_rr = round_robin(processes)
print("Round Robin:", gantt_rr)
plot_gantt(gantt_rr, "Round Robin")
