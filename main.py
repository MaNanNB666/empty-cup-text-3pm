LINE = '3:04 PM, still empty. Your spreadsheet got refills; I got a view.'

print(LINE)
try:
    import os
    os.makedirs('/output', exist_ok=True)
    open('/output/entry.txt','w').write(LINE+'\n')
except OSError:
    pass
