from quart import Quart, Response, request, render_template, g
import os
import asyncio
import random
import time
import json

app = Quart(__name__)
BASE_DIR = os.path.abspath(".")

# -------- Verbose request/response logging --------
# @app.before_request
# async def _log_request():
#     g._t0 = time.perf_counter()  # per-request start time
#     body = await request.get_data(cache=True)  # safe to read; cached for handlers
#     log = {
#         "event": "request",
#         "client": request.remote_addr,
#         "method": request.method,
#         "path": request.path,
#         "query": {k: (v if len(v) > 1 else v[0]) for k, v in request.args.lists()},
#         "headers": dict(request.headers),
#         "body_len": len(body),
#     }
#     print(json.dumps(log, ensure_ascii=False), flush=True)

# @app.after_request
# async def _log_response(resp):
#     # Fallback if g._t0 wasn't set for some reason
#     t0 = getattr(g, "_t0", time.perf_counter())
#     dt_ms = int((time.perf_counter() - t0) * 1000)
#     log = {
#         "event": "response",
#         "status": resp.status_code,
#         "method": request.method,
#         "path": request.path,
#         "t_ms": dt_ms,
#     }
#     print(json.dumps(log, ensure_ascii=False), flush=True)
#     return resp

# -------- Your routes (unchanged behavior) --------

@app.route("/alltimes")
async def alltimes():
    char = request.args.get("char", "")
    arr = request.args.get("arr", "")
    if not char or not arr:
        return Response("Missing char or arr parameter.\n", mimetype="text/plain")
    try:
        arr = [int(x) for x in arr.split(",") if x.strip().isdigit()]
    except ValueError:
        return Response("Invalid arr parameter.\n", mimetype="text/plain")
    filename = os.path.join(BASE_DIR, "alltimes.log")
    with open(filename, "a") as f:
        f.write(f"{char}: {arr}\n")
    print(f"[Quart] Logged alltimes for char '{char}' to {filename}")
    return Response("Logged alltimes.\n", mimetype="text/plain")

@app.route("/verify/<token>")
async def verify(token):
    print("[Quart] /verify requested — sleeping for 50 min")
    await asyncio.sleep(50 * 60)
    return Response("Verification complete after 50 min/try.\n", mimetype="text/plain")

@app.route("/exploit.html")
async def exploit():
    return await render_template("exploit.html")

@app.route("/redirect.html")
async def redirect():
    return await render_template("redirect.html")

if __name__ == "__main__":
    print(f"[Quart] Serving from {BASE_DIR} on http://0.0.0.0:1338")
    app.run(host="0.0.0.0", port=1338, use_reloader=False)
