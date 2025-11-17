CREATE OR ALTER FUNCTION dbo.GetT2mTimeseriesNearest
(
    @in_lat FLOAT,
    @in_lon FLOAT
)
RETURNS TABLE
AS
RETURN
(
    WITH nearest AS (
        SELECT TOP (1)
            lat,
            lon
        FROM dbo.era5_texas_t2m
        ORDER BY 
            POWER(lat - @in_lat, 2) + POWER(lon - @in_lon, 2)
    )
    SELECT 
        e.time_utc,
        e.lat,
        e.lon,
        e.t2m_c
    FROM dbo.era5_texas_t2m AS e
    CROSS JOIN nearest AS n
    WHERE e.lat = n.lat
      AND e.lon = n.lon
      AND e.time_utc >= '2024-12-01T00:00:00'
      AND e.time_utc <  '2025-01-01T00:00:00'
);
GO


SELECT * FROM dbo.GetT2mTimeseriesNearest(32.8, -96.8);