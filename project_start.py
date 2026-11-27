"""MDC 4153 Data Project: the starting program. Every Python listing of the project
drops into this file, in order. Set K to the day of the month of your birth.
Connection settings live in the shell:
PowerShell  $env:PGPASSWORD = "..."     Command Prompt  set PGPASSWORD=...
macOS or Linux  export PGPASSWORD=...
Add PGPORT the same way if your server listens on 5433.
Then run  python project_start.py"""
import json
import os
from decimal import Decimal

import matplotlib.pyplot as plt
import numpy as np
import psycopg2
from scipy import stats

K = 12                    # <-- your replicate: the day of the month of your birth
if K is None:
    raise SystemExit("Set K on the line above: the day of the month of your birth.")

env = os.environ.get        # settings come from the shell
try:
    conn = psycopg2.connect(host=env("PGHOST", "localhost"),
                            port=int(env("PGPORT", "5432")),
                            user=env("PGUSER", "postgres"),
                            dbname=env("PGDATABASE", "cdc"),
                            password=env("PGPASSWORD"))
except psycopg2.OperationalError as e:
    raise SystemExit(f"Could not connect: {e}\nSet PGPASSWORD in the shell, "
                     "and PGPORT if your server listens on 5433.")


def query(sql):
    """Run a query; return its columns as numpy arrays in a dictionary by name."""
    with conn.cursor() as cur:
        cur.execute(sql)
        names = [c[0] for c in cur.description]
        rows = cur.fetchall()
    out = {}
    for i, name in enumerate(names):
        values = [r[i] for r in rows]
        if values and isinstance(values[0], Decimal):   # AVG arrives as Decimal
            values = [float(v) for v in values]
        out[name] = np.array(values)
    return out


REP = f"MOD(birth_id, 75) = {K}"            # your replicate: the training sample
HOLD = f"MOD(birth_id, 75) = {K + 37}"      # a second replicate, kept for validation
OK = "birthweight_detail_grams::int BETWEEN 227 AND 8165"     # a stated birth weight

chk = query(f"SELECT COUNT(*) AS records, SUM(record_weight::int) AS births "
            f"FROM natality.births WHERE {REP}")
print(f"replicate {K}: {chk['records'][0]} records "
      f"standing for {chk['births'][0]} births")

tx = query("SELECT year, COUNT(*) AS records, SUM(record_weight::int) AS births "
           "FROM natality.births WHERE res_state = '44' GROUP BY year ORDER BY year")
for yy, nrec, nb in zip(tx["year"], tx["records"], tx["births"]):
    print(f"Texas residents {yy}: {nrec:7d} records, {nb:7d} births, "
          f"births per record {nb / nrec:.3f}")