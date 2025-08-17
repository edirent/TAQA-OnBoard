def detect_events(windows, metas, rules):
    events = []
    for points, meta in zip(windows, metas):
        ev = []
        peak_flow = max(p.flow or 0 for p in points)
        if meta.capacity:
            pct = 100 * peak_flow / meta.capacity
            if pct >= rules["flow_rules"]["critical_over_pct"]:
                ev.append({"signal":"flow_pct_of_cap","value":round(pct,1),
                           "threshold":rules["flow_rules"]["critical_over_pct"],
                           "duration_min": rules["window_minutes"]})
        vib_thr = meta.vib_thr or rules["vibration"]["iso_limit_mms"]
        peak_vib = max(p.vibration or 0 for p in points)
        if peak_vib > vib_thr:
            ev.append({"signal":"vibration_rms_mms","value":round(peak_vib,2),
                       "threshold":vib_thr,"duration_min": rules["window_minutes"]})
        if ev:
            events.append({"asset_id":meta.asset_id,"asset_type":meta.type,
                           "time_window":{"start":points[0].ts.isoformat(),"end":points[-1].ts.isoformat()},
                           "evidence":ev})
    return events
