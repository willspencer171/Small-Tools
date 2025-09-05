import subprocess
import re
import time
import requests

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

for chunk in res.iter_content(2**20):
    if chunk:
        size += len(chunk)

end = time.time()

mbps = (size * 8) / (end - start) / 10**6

print(f'Download speed: {mbps:.2f}Mbps')
