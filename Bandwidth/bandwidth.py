file_size_mb = 100

bandwidths = [10, 50, 100, 1000]

for bandwidth in bandwidths:

    download_time = (file_size_mb * 8) / bandwidth

    print(f"{bandwidth} Mbps: {download_time} seconds")