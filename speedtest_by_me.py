import subprocess
import re
import time
import requests
from matplotlib import pyplot as plt
import seaborn as sns
from scipy.ndimage import uniform_filter1d

############
### PING ###
############

result = subprocess.run(
    ['ping', '-n', '8', '8.8.8.8'],
    capture_output=True, text=True).stdout

mean_latency = re.search(r'Average = (\d*)ms', result)
if mean_latency:
    mean_latency = float(mean_latency.group(1))

loss = re.search(r'Lost = (\d+)\s\((\d+)', result)
if loss:
    loss_no, loss_pct = loss.groups((1, 2))
    loss_no = int(str(loss_no))
    loss_pct = float(str(loss_pct))

print(f'Latency: {mean_latency}ms')
print(f'Lost packets: {loss_no} ({loss_pct}%)')

################
## THROUGHPUT ##
################

url = 'http://speedtest.tele2.net/100MB.zip'
size = 0
start = time.time()

res = requests.get(url, stream=True)

speeds = []

size = 0
last_time = time.time()
start_time = last_time

for chunk in res.iter_content(2 ** 20):
    if not chunk:
        continue

    now = time.time()
    elapsed = now - last_time
    size += len(chunk)

    if elapsed > 0:
        mbps = (len(chunk) * 8) / (elapsed * 10 ** 6)
        speeds.append(mbps)
        print(f"Instant speed: {mbps:.2f} Mbps")

    last_time = now

elapsed = last_time - start_time
print(f"\nAverage speed: {(size * 8) / (elapsed * 10 ** 6):.2f} Mbps")

fig, ax = plt.subplots()
sns.lineplot(uniform_filter1d(speeds, 5), ax = ax)
plt.show()
