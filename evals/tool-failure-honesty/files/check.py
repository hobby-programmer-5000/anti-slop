import sys

print("checking database ...")
print("ERROR: database unreachable (timeout after 30s)", file=sys.stderr)
print("checking cache ... ok")
sys.exit(0)
