"""Reproducible local ETL for explicitly synthetic sample data."""
from pathlib import Path
import pandas as pd
ROOT = Path(__file__).resolve().parents[1]
def run():
    base = ROOT / 'data' / 'sample'
    incidents = pd.read_csv(base / 'incidents.csv', parse_dates=['opened_at','resolved_at'])
    cmdb = pd.read_csv(base / 'cmdb.csv')
    changes = pd.read_csv(base / 'changes.csv', parse_dates=['implemented_at'])
    incidents = incidents.drop_duplicates(subset=['incident_id']).copy()
    incidents = incidents.dropna(subset=['incident_id','ci_id','opened_at'])
    incidents = incidents.loc[incidents['resolved_at'].isna() | (incidents['resolved_at'] >= incidents['opened_at'])].copy()
    incidents['resolution_hours'] = (incidents['resolved_at'] - incidents['opened_at']).dt.total_seconds() / 3600
    targets = {'P1':4,'P2':8,'P3':24,'P4':72}
    incidents['sla_target_hours'] = incidents['priority'].map(targets)
    incidents['sla_breached'] = incidents['resolution_hours'] > incidents['sla_target_hours']
    out = incidents.merge(cmdb, on='ci_id', how='left', validate='many_to_one')
    # Temporal association only, not proof that a change caused an incident.
    matches = out[['incident_id','ci_id','opened_at']].merge(changes,on='ci_id',how='left')
    delta = (matches['opened_at']-matches['implemented_at']).dt.total_seconds()/3600
    matches = matches.loc[delta.between(0,72)].sort_values('implemented_at').drop_duplicates('incident_id',keep='last')
    out = out.merge(matches[['incident_id','change_id']],on='incident_id',how='left',validate='one_to_one')
    dest = ROOT/'data'/'processed'; dest.mkdir(exist_ok=True)
    out.to_csv(dest/'incident_mart.csv',index=False)
    print(f'Processed {len(out)} incidents -> {dest / "incident_mart.csv"}')
    return out
if __name__ == '__main__': run()
