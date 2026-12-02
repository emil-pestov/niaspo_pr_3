#!/usr/bin/env python3
import time
import urllib.request

time.sleep(2)
with urllib.request.urlopen("http://server:1234/") as fp:
    print(fp.read().decode("utf8"))
