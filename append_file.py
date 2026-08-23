import sys, base64
with open(sys.argv[1], 'ab') as f:
    fetched = base64.b64decode(sys.argv[2])
    f.write(fetched)
print(f'Appended {len(fetched)} bytes to {sys.argv[1]}')
