#!/usr/bin/env python3
"""Sentinel-2 NDWI surface-water estimation for Udaipur lakes via Google Earth Engine.

STATUS: written, NOT YET RUN — no Earth Engine credentials were available during
the hackathon build. Dashboard satellite values are seeded synthetic demo data
until this script is executed and its dated outputs replace them. Do not present
seeded values as measurements.

Method
------
- Collection: COPERNICUS/S2_SR_HARMONIZED (Sentinel-2 Level-2A surface reflectance).
- Cloud masking: SCL band classes (3 cloud shadow, 8/9 cloud, 10 cirrus, 11 snow)
  plus QA60 opaque/cirrus bits as a belt-and-braces check.
- NDWI = (B3 - B8) / (B3 + B8)  (green, NIR). Water mask: NDWI > threshold (default 0.0).
- Area: sum of ee.Image.pixelArea() over water pixels inside the lake ROI,
  reduced at 10 m scale. This is surface-water AREA, not volume or depth.
- Two-date comparison: median composite per date window to reduce cloud gaps;
  report per-date area, cloud coverage, and scene IDs for traceability.

Setup (one time)
----------------
1. Register an Earth Engine project: https://earthengine.google.com/
   (non-commercial registration; note your Cloud project ID).
2. pip install earthengine-api
3. earthengine authenticate          # interactive OAuth, or use a service account
4. Set EE_PROJECT below / env var, then: python scripts/earth_engine_ndwi.py

Output: prints JSON rows matching the satellite_observations table and,
with --export, starts Drive export tasks for water-mask GeoTIFFs.
"""
from __future__ import annotations

import argparse
import json
import os
import sys

try:
    import ee
except ImportError:  # guarded: script must fail with instructions, not a traceback dump
    sys.exit(
        "earthengine-api not installed. Run: pip install earthengine-api\n"
        "Then register a project at https://earthengine.google.com/ and "
        "`earthengine authenticate` before re-running."
    )

# Approximate lake bounding polygons (lng, lat). Refine to surveyed boundaries
# before any scientific use; bounding boxes include shoreline land, which the
# NDWI mask excludes, but a tight ROI reduces false water (pools, shadows).
LAKES = {
    "Lake Pichola": [[73.665, 24.560], [73.695, 24.560], [73.695, 24.590], [73.665, 24.590]],
    "Fateh Sagar Lake": [[73.660, 24.585], [73.695, 24.585], [73.695, 24.610], [73.660, 24.610]],
}
NDWI_THRESHOLD = 0.0


def mask_clouds(image: "ee.Image") -> "ee.Image":
    scl = image.select("SCL")
    clear = (
        scl.neq(3).And(scl.neq(8)).And(scl.neq(9)).And(scl.neq(10)).And(scl.neq(11))
    )
    qa = image.select("QA60")
    qa_clear = qa.bitwiseAnd(1 << 10).eq(0).And(qa.bitwiseAnd(1 << 11).eq(0))
    return image.updateMask(clear.And(qa_clear))


def water_area_km2(roi: "ee.Geometry", start: str, end: str) -> dict:
    collection = (
        ee.ImageCollection("COPERNICUS/S2_SR_HARMONIZED")
        .filterBounds(roi)
        .filterDate(start, end)
        .filter(ee.Filter.lt("CLOUDY_PIXEL_PERCENTAGE", 40))
        .map(mask_clouds)
    )
    count = collection.size().getInfo()
    if count == 0:
        return {"scenes": 0, "estimated_area_km2": None, "note": "no cloud-screened scenes in window"}
    composite = collection.median().clip(roi)
    ndwi = composite.normalizedDifference(["B3", "B8"]).rename("NDWI")
    water = ndwi.gt(NDWI_THRESHOLD)
    area_m2 = (
        ee.Image.pixelArea()
        .updateMask(water)
        .reduceRegion(reducer=ee.Reducer.sum(), geometry=roi, scale=10, maxPixels=1e9)
        .get("area")
        .getInfo()
    )
    cloud = collection.aggregate_mean("CLOUDY_PIXEL_PERCENTAGE").getInfo()
    scene_ids = collection.aggregate_array("system:index").getInfo()
    return {
        "scenes": count,
        "scene_ids": scene_ids,
        "cloud_coverage_pct": round(float(cloud), 2) if cloud is not None else None,
        "estimated_area_km2": round(float(area_m2) / 1e6, 4) if area_m2 else None,
        "ndwi_threshold": NDWI_THRESHOLD,
        "_water_mask_image": water,  # internal, stripped before printing
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--project", default=os.environ.get("EE_PROJECT"),
                        help="Earth Engine Cloud project ID (or EE_PROJECT env)")
    parser.add_argument("--dates", nargs=2, metavar=("START", "END"),
                        default=["2025-01-01", "2026-01-31"],
                        help="Two observation windows are derived: first month and last month")
    parser.add_argument("--export", action="store_true",
                        help="Also start Drive export tasks for water-mask GeoTIFFs")
    args = parser.parse_args()
    if not args.project:
        sys.exit("Set --project or EE_PROJECT to your registered Earth Engine project ID.")

    ee.Initialize(project=args.project)

    # Two one-month windows: start month of range and end month of range.
    windows = [(args.dates[0], _add_month(args.dates[0])),
               (_sub_month(args.dates[1]), args.dates[1])]
    rows = []
    for lake, coords in LAKES.items():
        roi = ee.Geometry.Polygon([coords])
        for start, end in windows:
            result = water_area_km2(roi, start, end)
            mask = result.pop("_water_mask_image", None)
            rows.append({
                "water_body_name": lake,
                "observation_window": f"{start}..{end}",
                "imagery_source": "Sentinel-2 SR (COPERNICUS/S2_SR_HARMONIZED) via Earth Engine",
                "data_source": "public_dataset",
                **result,
            })
            if args.export and mask is not None:
                task = ee.batch.Export.image.toDrive(
                    image=mask.toByte(), description=f"ndwi_water_{lake}_{start}",
                    folder="dharohar-ai", region=roi, scale=10, maxPixels=1e9)
                task.start()
                print(f"Export started: ndwi_water_{lake}_{start}", file=sys.stderr)
    print(json.dumps(rows, indent=2))
    print("\nReminder: surface-water area only — not volume/depth, not live monitoring.",
          file=sys.stderr)


def _add_month(date: str) -> str:
    y, m, d = map(int, date.split("-"))
    return f"{y + (m == 12):04d}-{m % 12 + 1:02d}-{d:02d}"


def _sub_month(date: str) -> str:
    y, m, d = map(int, date.split("-"))
    return f"{y - (m == 1):04d}-{(m - 2) % 12 + 1:02d}-{d:02d}"


if __name__ == "__main__":
    main()
