import requests

fmc_ip = "192.168.1.10"

url = f"https://" + fmc_ip + "/api/fmc_platform/v1/info/serverversion"

print("FMC API URL:", url)