#!/usr/bin/env python3
"""
Passive Tool Tester
-------------------
Simulates and validates output for traceroute and audit log passive tools.
Designed for use with GitHub Actions to verify CI environment and logic.
"""

import json
import random
import sys
from datetime import datetime, timedelta

# ---- Simulated data generators ----

def generate_traceroute_output():
    """Generate mock traceroute output with random latency values."""
    hops = []
    for i in range(1, 6):
        hops.append({
            "hop": i,
            "from_device": f"10.0.0.{i}",
            "to_device": f"10.0.0.{i+1}",
            "latency_ms": round(random.uniform(1.0, 50.0), 2)
        })
    return hops

def generate_audit_logs():
    """Generate mock audit logs with timestamps and actions."""
    base_time = datetime.now()
    logs = []
    for i in range(10):
        logs.append({
            "timestamp": (base_time - timedelta(minutes=i)).isoformat(),
            "user_id": f"user_{random.randint(1000, 9999)}",
            "action": random.choice(["LOGIN", "LOGOUT", "VIEW", "EDIT"]),
            "status": random.choice(["SUCCESS", "FAIL"])
        })
    return logs

# ---- Validators ----

def validate_traceroute(hops):
    """Check if all traceroute hops are within acceptable latency."""
    max_latency = 100  # ms threshold
    failed = [h for h in hops if h["latency_ms"] > max_latency]
    if failed:
        print("❌ High latency detected in traceroute:")
        for hop in failed:
            print(f"  Hop {hop['hop']}: {hop['latency_ms']} ms")
        return False
    print("✅ Traceroute latency OK")
    return True

def validate_audit(logs):
    """Check if audit logs contain any failed actions."""
    failed = [l for l in logs if l["status"] == "FAIL"]
    if failed:
        print(f"⚠️  {len(failed)} failed audit actions detected.")
        return False
    print("✅ All audit actions successful")
    return True

# ---- Main runner ----

def main():
    print("🔍 Running Passive Tool Tester...\n")

    traceroute = generate_traceroute_output()
    audit_logs = generate_audit_logs()

    print("Traceroute Sample Output:")
    print(json.dumps(traceroute, indent=2))
    print("\nAudit Log Sample Output:")
    print(json.dumps(audit_logs, indent=2))

    print("\n--- Validation Results ---")
    ok_trace = validate_traceroute(traceroute)
    ok_audit = validate_audit(audit_logs)

    all_ok = ok_trace and ok_audit
    print("\nOverall Status:", "✅ PASS" if all_ok else "❌ FAIL")

    sys.exit(0 if all_ok else 1)

if __name__ == "__main__":
    main()
