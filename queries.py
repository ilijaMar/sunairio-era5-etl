import sqlite3

conn = sqlite3.connect("era5_texas.db")
cur = conn.cursor()

print("Warmest hour & grid point in Texas, Dec 2024:")
cur.execute("""
    SELECT time_utc, lat, lon, t2m_c
    FROM era5_texas_t2m
    ORDER BY t2m_c DESC
    LIMIT 1;
""")
print(cur.fetchone())

print("\nColdest hour & grid point in Texas, Dec 2024:")
cur.execute("""
    SELECT time_utc, lat, lon, t2m_c
    FROM era5_texas_t2m
    ORDER BY t2m_c ASC
    LIMIT 1;
""")
print(cur.fetchone())

conn.close()
