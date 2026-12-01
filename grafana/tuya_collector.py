import re
#!/usr/bin/env python3
import json, logging, os, sys, time, threading
import tinytuya
from influxdb_client import InfluxDBClient, Point, WritePrecision
from influxdb_client.client.write_api import SYNCHRONOUS

INFLUX_URL    = os.getenv("INFLUX_URL",    "http://localhost:8086")
INFLUX_TOKEN  = os.getenv("INFLUX_TOKEN",  "REPLACE_WITH_TOKEN")
INFLUX_ORG    = os.getenv("INFLUX_ORG",    "grafana")
INFLUX_BUCKET = os.getenv("INFLUX_BUCKET", "energy")
DEVICES_FILE  = os.getenv("DEVICES_FILE",  "/etc/tuya/devices.json")
POLL_INTERVAL = int(os.getenv("POLL_INTERVAL", "30"))
TUYA_VERSION  = float(os.getenv("TUYA_VERSION", "3.4"))
SYNTHETIC_FILE = os.getenv("SYNTHETIC_FILE", "/var/lib/tuya_collector/synthetic_energy.json")

DP_MAP = {
    "17": ("kWh", 1000.0, "total_energy"),
    "18": ("A",   1000.0, "current"),
    "19": ("W",   10.0,   "power"),
    "20": ("V",   10.0,   "voltage"),
}

logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s", stream=sys.stdout)
log = logging.getLogger("tuya_collector")

# Synthetic energy state: {base_name: kWh}
_synthetic_lock = threading.Lock()
_synthetic_energy = {}


def load_synthetic():
    global _synthetic_energy
    try:
        if os.path.exists(SYNTHETIC_FILE):
            with open(SYNTHETIC_FILE) as f:
                _synthetic_energy = json.load(f)
            log.info("Loaded synthetic energy for %d devices", len(_synthetic_energy))
    except Exception as e:
        log.warning("Could not load synthetic energy file: %s", e)


def save_synthetic():
    try:
        os.makedirs(os.path.dirname(SYNTHETIC_FILE), exist_ok=True)
        with open(SYNTHETIC_FILE, "w") as f:
            json.dump(_synthetic_energy, f, indent=2)
    except Exception as e:
        log.warning("Could not save synthetic energy: %s", e)


def load_devices(path):
    with open(path) as f:
        raw = json.load(f)
    return raw if isinstance(raw, list) else raw.get("devices", [])


def build_device(dev):
    dev_id  = dev.get("id") or dev.get("devId")
    dev_key = dev.get("key") or dev.get("localKey")
    dev_ip  = dev.get("ip")
    name    = dev.get("name", dev_id)
    if not (dev_id and dev_key and dev_ip):
        log.debug("Skipping %s - missing id/key/ip", name)
        return None
    d = tinytuya.OutletDevice(dev_id, dev_ip, dev_key)
    d.set_version(float(dev.get("version", TUYA_VERSION)))
    d.set_socketTimeout(5)
    d.name = name
    return d


def sanitise_name(name):
    slug = name.lower().replace(" ", "_").replace("-", "_")
    return re.sub(r"^(circuit_breaker_|breaker_)", "", slug)


def poll_device(d):
    try:
        status = d.status()
        if status and "dps" in status:
            return status["dps"]
        log.warning("%s: unexpected response %s", d.name, status)
    except Exception as e:
        log.warning("%s: poll error - %s", d.name, e)
    return None


def maybe_add_synthetic(base_name, dps):
    """If dp17 missing but dp19 present, integrate power into synthetic kWh counter."""
    has_dp17 = dps.get("17") is not None or dps.get(17) is not None
    raw_power = dps.get("19") or dps.get(19)
    if has_dp17 or raw_power is None:
        return dps
    try:
        watts = float(raw_power) / 10.0
        delta_kwh = (watts / 1000.0) * (POLL_INTERVAL / 3600.0)
        with _synthetic_lock:
            current = _synthetic_energy.get(base_name, 0.0)
            new_val = current + delta_kwh
            _synthetic_energy[base_name] = new_val
            save_synthetic()
        # Inject as raw integer (kWh * 1000) so DP_MAP scale applies correctly
        dps = dict(dps)
        dps["17"] = int(new_val * 1000)
        log.debug("%s: synthetic energy %.4f kWh (+%.6f)", base_name, new_val, delta_kwh)
    except Exception as e:
        log.warning("%s: synthetic energy error - %s", base_name, e)
    return dps


def write_points(write_api, bucket, org, base_name, dps):
    points = []
    for dp_str, (meas, scale, suffix) in DP_MAP.items():
        raw = dps.get(dp_str) or dps.get(int(dp_str))
        if raw is None:
            continue
        try:
            value = float(raw) / scale
        except (TypeError, ValueError):
            continue
        entity_id = f"circuit_breaker_{base_name}_{suffix}"
        p = (Point(meas).tag("entity_id", entity_id).field("value", value)
             .time(int(time.time()), WritePrecision.S))
        points.append(p)
    if points:
        write_api.write(bucket=bucket, org=org, record=points)
        log.debug("%s: wrote %d points", base_name, len(points))


def poll_and_write(dev, write_api):
    dps = poll_device(dev)
    if dps:
        base_name = sanitise_name(dev.name)
        dps = maybe_add_synthetic(base_name, dps)
        write_points(write_api, INFLUX_BUCKET, INFLUX_ORG, base_name, dps)


def main():
    if not os.path.exists(DEVICES_FILE):
        log.error("Devices file not found: %s", DEVICES_FILE)
        sys.exit(1)
    load_synthetic()
    devices = [d for d in (build_device(r) for r in load_devices(DEVICES_FILE)) if d]
    log.info("Loaded %d devices with IPs", len(devices))
    client = InfluxDBClient(url=INFLUX_URL, token=INFLUX_TOKEN, org=INFLUX_ORG)
    write_api = client.write_api(write_options=SYNCHRONOUS)
    log.info("Polling every %ds with %d threads", POLL_INTERVAL, len(devices))
    from concurrent.futures import ThreadPoolExecutor
    while True:
        with ThreadPoolExecutor(max_workers=20) as ex:
            for dev in devices:
                ex.submit(poll_and_write, dev, write_api)
        time.sleep(POLL_INTERVAL)


if __name__ == "__main__":
    main()
