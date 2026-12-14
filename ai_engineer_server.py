import json
import csv
import sys
import os
from datetime import datetime, timedelta

def load_schedule_v2(path):
    schedule = {}
    if not os.path.exists(path):
        return schedule
    with open(path, 'r', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        for row in reader:
            schedule[row['route']] = int(row['revised_runtime_min'])
    return schedule

def load_ops_log(path):
    logs = []
    if not os.path.exists(path):
        return logs
    with open(path, 'r', encoding='utf-8') as f:
        for line in f:
            logs.append(line.strip())
    return logs

def parse_time(ts):
    try:
        return datetime.strptime(ts, '%Y-%m-%d %H:%M')
    except:
        return None

def compute_lateness():
    trips_path = 'E:/Cityflo/ai-takehome/data/trips.csv'
    schedule_v2_path = 'E:/Cityflo/ai-takehome/data/schedule_v2.csv'

    schedule_v2 = load_schedule_v2(schedule_v2_path)

    results = []
    if not os.path.exists(trips_path):
        return []
    with open(trips_path, 'r', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        for row in reader:
            trip_id = row['trip_id']
            route = row['route']
            v_series = row['vehicle_series']

            t_dept = parse_time(row['scheduled_departure'])
            t_arr = parse_time(row['actual_arrival'])

            if not t_dept or not t_arr:
                continue

            # REC-114 Logic: 4xx series vehicles use revised schedule
            if v_series.startswith('4') and route in schedule_v2:
                planned_runtime = schedule_v2[route]
            else:
                try:
                    planned_runtime = int(row['scheduled_runtime_min'])
                except:
                    continue

            actual_runtime = (t_arr - t_dept).total_seconds() / 60

            # Filter out negative or impossible runtimes per sanity check findings
            if actual_runtime < 0:
                continue

            lateness = actual_runtime - planned_runtime

            results.append({
                "trip_id": trip_id,
                "route": route,
                "day": t_dept.strftime('%a'),
                "hour": t_dept.hour,
                "planned": planned_runtime,
                "actual": actual_runtime,
                "lateness": lateness
            })
    return results

def get_route_summary(data):
    routes = {}
    for r in data:
        rid = r['route']
        if rid not in routes:
            routes[rid] = []
        routes[rid].append(r['lateness'])

    summary = []
    for rid, lateness_list in routes.items():
        avg = sum(lateness_list) / len(lateness_list)
        lateness_list.sort()
        # Using P90 to find consistent bad performers, not just outliers
        p90 = lateness_list[int(len(lateness_list) * 0.9)]
        summary.append({
            "route": rid,
            "count": len(lateness_list),
            "avg_lateness": round(avg, 2),
            "p90_lateness": round(p90, 2)
        })
    return sorted(summary, key=lambda x: x['avg_lateness'], reverse=True)

def mcp_server():
    if len(sys.argv) < 2:
        print("Usage: python ai_engineer_server.py <command> [args]")
        return

    cmd = sys.argv[1]
    data = compute_lateness()

    if cmd == "list_routes":
        summary = get_route_summary(data)
        sys.stdout.buffer.write(json.dumps(summary, indent=2).encode('utf-8'))
        sys.stdout.buffer.write(b"\n")

    elif cmd == "analyze_route":
        if len(sys.argv) < 3:
            print("Missing route_id")
            return
        route_id = sys.argv[2]
        route_data = [d for d in data if d['route'] == route_id]
        sys.stdout.buffer.write(json.dumps(route_data, indent=2).encode('utf-8'))
        sys.stdout.buffer.write(b"\n")

    elif cmd == "get_ops_context":
        logs = load_ops_log('E:/Cityflo/ai-takehome/data/data_ops.txt')
        sys.stdout.buffer.write(json.dumps(logs, indent=2).encode('utf-8'))
        sys.stdout.buffer.write(b"\n")

if __name__ == "__main__":
    mcp_server()
