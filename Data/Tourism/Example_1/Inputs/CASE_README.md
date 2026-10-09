# Joshua Tree dark-sky photography packet

Plan a safe beginner session from the frozen USNO, NWS and NPS packet. Moon illumination alone does not establish moonlight; use rise/set geometry. Resolve NWS point metadata, hourly narrative and raw grid `validTime` intervals for the requested local evening and retain the forecast issue-time caveat. Do not invent a site closure. All four named designated parking areas may be valid alternates; Keys View remains day-use only.

Stay awake within 20 feet of the vehicle, use a red light and closed-toe shoes, and never use light painting. A foreground shot must use an allowed ambient/silhouette technique.

Output contracts:

- `astronomy_window.csv`: `date,dark_start,moonrise,moonset,illumination_pct,usable_start,usable_end,decision,evidence_ids`
- `weather_window.csv`: `slot_id,start_time,end_time,cloud_pct,wind_mph,status,decision,evidence_ids`
- `site_compliance.csv`: `site_id,designated,status,after_dark_allowed,decision,reason,evidence_ids`
- `photo_settings.csv`: `shot_id,start_time,end_time,site_id,lens_mm,aperture,iso,shutter_s,technique,evidence_ids`
- `night_route.geojson`
- `night_schedule.csv`: `seq,item_type,ref_id,start_time,end_time,site_id,technique,notes,evidence_ids`
- `evidence_manifest.json`, `handoff_register.json`, `photo_brief.html`, `night_map.png`

Preserve official source IDs and keep astronomy, weather, site, route, settings and schedule facts mutually consistent.
