# Day 1 — Client-server architecture

## Run the server in Terminal 1

```bash
cd ~/Downloads/system_design
python3 server.py
```

Leave it running. Press Ctrl+C to stop.

## Check the responses in Terminal 2

```bash
curl -i http://127.0.0.1:8000/profile
# 200 OK
# {"name": "Alex", "age": 25}

curl -i http://127.0.0.1:8000/hello
# 404 Not Found
# {"error": "Sorry, No Path"}
```

The `-i` flag shows the status and headers alongside the body. Check that both responses include `Content-Type: application/json`.
