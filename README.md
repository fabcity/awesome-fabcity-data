# awesome-fabcity-data

> A curated, network-maintained inventory of open data sources for measuring distributed production at every scale — from a single fab lab to the planet.

Maintained by the **Fab City** network. Organised by the [**Full Stack Metrics Framework**](#the-taxonomy): four pillars — Environmental, Social, Economic, Governance — across five scales — Planet, Bioregion, Region, City, Community.

This list exists because the gap between Earth-scale instruments (Copernicus, NOAA, Aurora) and community-scale instruments (Smart Citizen, repair cafés, fab-lab logs) is *not* well covered by general-purpose data registries. Awesome lists like [`awesome-public-datasets`](https://github.com/awesomedata/awesome-public-datasets) carry the planet end and the research-archive end; community-tier instruments and material-flow accounting fall through. This list fills that gap, from the perspective of people who actually deploy the instruments.

It is opinionated. Inclusion means a member of the network has either *used* the source in production or *audited* it as fit-for-purpose for a fab-lab or partner-city use case. We are not aiming for completeness — we are aiming for honest, current, navigable.

---

## How to read this list

Every entry carries:

| Field | What it tells you |
| --- | --- |
| **Status** | `candidate` · `live` · `stale` · `paywalled` · `deprecated` · `planned` — `candidate` means verified but not yet read by anyone for a real place; `live` means a review file or an `adapter` exists. See [CONTRIBUTING](CONTRIBUTING.md#criterion-3-is-two-states). |
| **Pillar** | environmental · social · economic · governance |
| **Scale** | planet · bioregion · region · city · community |
| **License** | SPDX where possible (CC-BY-4.0, ODbL-1.0, CC0, MIT) |
| **Pilots** | which PLANETAI pilots have non-trivial coverage |
| **🔌 Adapter** | the code in a [PLANETAI node](https://github.com/fabcity/planetai-node) that reads the source: `core:<fn>` or `pack:<id>`. Checked by the node's lint against the snapshot of this list it vendors. See [CONTRIBUTING](CONTRIBUTING.md#2b-what-reads-it-adapter-not-wired_in_planetai). |
| **Reviewed** | `reviewed AB 2026-09` — initials and month of the newest usable review in [`reviews/`](reviews/) |

Entries live as YAML files under `data/{pillar}/{scale}/{slug}.yaml` — that's the source of truth. This README is generated from them by `scripts/build_readme.py`.

Two more folders describe the place a node sits in. `systems/energy/` holds power systems and `profiles/` holds one file per place, naming its system and its water utilities. A national line already covers the country of every place. A node will read these from a later release and reads its own copy today. [CONTRIBUTING](CONTRIBUTING.md#your-citys-power-system-and-water-utility) says how a city adds its own.

## The taxonomy

The four pillars × five scales come from the **Full Stack Metrics Framework** [Vivanco 2024, 2025], which operationalises *The Fab City Full Stack* [Diez, Niaros, Ferro 2024]. They are a way to organise *where measurement happens* in a distributed-production network.

```
                              ┌──────────────┐
                              │   Planet     │  Earth-system models, planetary boundaries
                              ├──────────────┤
                              │  Bioregion   │  Watersheds, food sheds, multi-city basins
                              ├──────────────┤
                              │   Region     │  Multi-city, state, province, autonomy
                              ├──────────────┤
                              │    City      │  Municipal jurisdiction
                              ├──────────────┤
                              │  Community   │  Neighbourhood, fab-lab shed, household
                              └──────────────┘
            Environmental │ Social │ Economic │ Governance
```

A dataset can be relevant at multiple scales. We classify by where its **strongest signal** lives — the resolution at which it actually reports.

## Pilots

Four bioregional pilots run by the [PLANETAI](https://planetai.fab.city/) program inside Fab City. Pilot tags on entries indicate non-trivial coverage:

- `barcelona` — Spain / Catalonia (Open Data BCN, Generalitat, Mercabarna, IAAC, Fab Lab BCN)
- `boston` — Massachusetts / New England (Analyze Boston, MassGIS, MIT CBA, Fab Foundation)
- `santiago` — Chile (datos.gob.cl, ChileCompra, UC Chile, Núcleo Milenio FAIR, CENIA)
- `bali` — Indonesia (Bali Satu Data, IT Del, CAST Foundation, Fab Lab Bali, MDG)
- `global` — meaningful planetary or cross-pilot coverage

---

<!-- BEGIN GENERATED -->

## Environmental

### Planet

- **[GLODAP v2.2023 — Global Ocean Data Analysis Project](https://glodap.info/index.php/merged-and-adjusted-data-product-v2-2023/)** — ✅ `live` · `Website content CC-BY-4.0; the data product is gated behind a Data Use Statement — data license UNCONFIRMED` · _★_
  Uniformly calibrated global open-ocean data product of inorganic carbon variables including DIC, total alkalinity and pH, merged from research cruises. Maintained by GEOMAR and the ICOS Ocean Thematic Centre, archived at NOAA NCEI.
- **[Google Flood Hub](https://sites.research.google/floods/)** — ✅ `live` · `Google Maps Platform terms (free tier)` · _BLI · BCN · SCL · ★_
  Riverine flood forecasts up to 7 days ahead for ~80 countries including Indonesia, Spain, Chile. Inundation maps + alerts via free public API (rate-limited).
- **[Microsoft Aurora](https://microsoft.github.io/aurora/)** — ✅ `live` · `MIT (model weights); CDS license for ERA5 training inputs` · _★_
  Earth-system foundation model from Microsoft Research. Hourly forecasts to 14 days for atmosphere, ocean wave, and air quality state. Model weights released under MIT.
- **[NASA GISTEMP v4 — surface temperature analysis](https://data.giss.nasa.gov/gistemp/)** — ✅ `live` · `No formal license — acknowledgement expected; credit NASA GISS/GISTEMP` · _★_
  NASA GISS land-ocean surface temperature anomaly analysis. Global, hemispheric and zonal CSV tables plus 2x2 degree gridded NetCDF and Zarr anomaly fields relative to a 1951-1980 baseline.
- **[NASA POWER](https://power.larc.nasa.gov/)** — ✅ `live` · `US Government work (public domain); NASA POWER asks for citation` · _★_ · 🔌 `core:power_climatology`
  NASA Langley's Prediction Of Worldwide Energy Resources: solar and meteorological parameters from MERRA-2 and CERES, hourly to climatology, for any point on Earth since 1981, via a key-free REST API.
- **[NOAA Global Monitoring Laboratory — CO2 trends](https://gml.noaa.gov/ccgg/trends/data.html)** — ✅ `live` · `No formal license — freely available to the public and the scientific community; citation requested` · _★_
  NOAA GML's canonical atmospheric CO2 record: Mauna Loa daily, weekly and monthly means plus the globally averaged marine surface annual mean, from the NOAA cooperative air sampling network.
- **[Open-Meteo](https://open-meteo.com/)** — ✅ `live` · `CC-BY-4.0` · _★_ · 🔌 `core:openmeteo`
  Free weather + climate API with no auth required. Backed by ECMWF + GFS + DWD + KNMI. Hourly forecasts to 14 days, historical reanalysis, climate projections, marine forecasts.
- **[Open-Meteo Air Quality API (Copernicus CAMS)](https://open-meteo.com/en/docs/air-quality-api)** — ✅ `live` · `CC-BY-4.0 (Open-Meteo) with mandatory attribution to CAMS / Copernicus as data provider` · _★_ · 🔌 `pack:air-quality`
  Key-free hourly air-quality forecasts and 92 days of history from the Copernicus CAMS global (0.4 deg) and European (0.1 deg) models: PM2.5, PM10, O3, NO2, SO2, CO, dust, aerosol optical depth, UV index, pollen (EU).
- **[UNEP IRP Global Material Flows Database](https://energydata.info/en/dataset/world-unep-irp-global-material-flows-database)** — ✅ `live` · `CC-BY-4.0` · _★_
  UNEP International Resource Panel material flow accounts: domestic extraction, direct trade and material footprint in raw-material equivalents by material category for 200+ countries. Compiled with CSIRO and WU Vienna.

#### Candidates — verified, not yet reviewed by anyone in the network

- **[Copernicus Climate Pulse (daily ERA5 global temperature and Niño indices)](https://pulse.climate.copernicus.eu/)** — 🌱 `candidate` · `CC-BY-4.0 (ERA5, Copernicus Climate Data Store); attribution to the Copernicus programme required` · _★_
  Daily global 2 m air temperature from 1940 and sea surface temperature from 1979 (60S-60N ocean and the Niño 1+2, 3, 3.4 and 4 boxes), from the ERA5 reanalysis, two days behind real time. Each chart downloads as a CSV with the 1991-2020 climatology and anomaly.
- **[Copernicus DEM GLO-30 (global 30 m surface elevation)](https://registry.opendata.aws/copernicus-dem/)** — 🌱 `candidate` · `Copernicus WorldDEM-30 licence (COP-DEM-GLO-30-F): reproduction, distribution and adaptation, free, worldwide, with a © notice and a no-liability sentence that pass to every later user. An open permission, not a named licence. See notes.` · 🔌 `pack:terrain`
  Heights of the Earth's land surface every 30 m, buildings and trees included, from the TanDEM-X radar mission. Published by the Copernicus programme as one-degree Cloud-Optimized GeoTIFFs on AWS. A node reads its own square to see where rain runs and where it stands.
- **[EDGAR non-CO2 greenhouse gases (CH4, N2O, F-gases)](https://edgar.jrc.ec.europa.eu/dataset_ghg2024)** — 🌱 `candidate` · `CC-BY-4.0` · _★_
  The JRC's global inventory of methane, nitrous oxide and fluorinated gases by country and sector, 1970–2023, plus 0.1° gridded maps. Scoped deliberately to the gases the European Union owns and licenses openly.
- **[Ember Yearly Electricity Data (generation, capacity, emissions and demand by country)](https://ember-energy.org/data/yearly-electricity-data/)** — 🌱 `candidate` · `CC-BY-4.0 (Ember states "released under a Creative Commons Attribution Licence (CC-BY-4.0)"); credit Ember` · _★_
  Yearly electricity generation, capacity, emissions and demand for over 200 geographies, from 2000, one row per area, year and electricity source (fuels, aggregates such as Fossil, and demand).
- **[Natural Earth](https://www.naturalearthdata.com)** — 🌱 `candidate` · `Public domain (Natural Earth terms of use)` · _★_
  Public-domain world base map at 1:10m, 1:50m and 1:110m: coastlines, land, countries, admin-1 units, rivers, lakes, populated places and relief. Run by NACIS volunteers.

### Bioregion

- **[Caravan — large-sample hydrology](https://github.com/kratzert/Caravan)** — ✅ `live` · `CC-BY-4.0` · _BLI · BCN · BOS · SCL_
  Community-curated large-sample hydrology benchmark dataset. Daily streamflow + meteorological forcing for ~7,000 catchments globally. Underlies most modern deep-learning hydrology research.
- **[ESA WorldCover](https://esa-worldcover.org/en/data-access)** — ✅ `live` · `CC-BY-4.0` · _★_
  ESA's 10 m global land cover map from Sentinel-1/2 with 11 classes including tree cover, shrubland, grassland, cropland and wetland. Delivered as Cloud-Optimized GeoTIFFs on a 1-degree grid.
- **[GBIF — Global Biodiversity Information Facility](https://www.gbif.org/)** — ✅ `live` · `CC-BY-4.0 (most records); some CC0; some CC-BY-NC` · _★_
  Aggregated species occurrence records from 2,000+ data publishers. ~3 billion records globally with a public REST API and bulk download via DOI. The de facto biodiversity backbone.
- **[Global Footprint Network — National Footprint & Biocapacity Accounts](https://www.footprintnetwork.org/licenses/public-data-package-free/)** — ✅ `live` · `CC-BY-SA-4.0 (registration and source acknowledgement required)` · _★_
  Free public data package of Ecological Footprint and biocapacity accounts for 195+ countries, run by Global Footprint Network. Carries per-capita gha footprint and biocapacity, land-type breakdown and data- quality scores.
- **[Global Forest Watch Data API — Hansen/UMD tree cover](https://data-api.globalforestwatch.org/datasets)** — ✅ `live` · `CC-BY-4.0 (per-dataset; other catalogue layers vary, several are non-commercial)` · _★_
  WRI's Global Forest Watch data API serving the Hansen/UMD 30 m global forest change products - annual tree cover loss and 2000/2010 tree cover density - plus a large catalogue of third-party layers.
- **[HydroSHEDS — HydroBASINS](https://www.hydrosheds.org/products/hydrobasins)** — ✅ `live` · `LicenseRef-HydroSHEDS-v1 (WWF licence agreement; not open: no stand-alone redistribution). Same polygons CC-BY-4.0 via hydroatlas-basinatlas` · _★_
  Global vector polygons of sub-basin boundaries, hierarchically nested across 12 levels with Pfafstetter coding and upstream/downstream topology. About 1.0 million sub-basin polygons covering 135 million square kilometres.
- **[ISRIC SoilGrids 2.0](https://www.isric.org/explore/soilgrids)** — ✅ `live` · `CC-BY-4.0` · _★_
  ISRIC World Soil Information's global digital soil mapping system. Machine-learned predictions of pH, organic carbon, bulk density, nitrogen, CEC and texture at 250 m across six standard depths.
- **[Open-Meteo Marine Weather API](https://open-meteo.com/en/docs/marine-weather-api)** — ✅ `live` · `CC-BY-4.0 (Open-Meteo) with mandatory attribution to the model providers (DWD, ECMWF, Meteo-France, NCEP)` · _BLI · BCN · BOS · SCL · ★_ · 🔌 `pack:coast`
  Key-free hourly marine forecasts to 16 days: wave height, period and direction (wind, swell, secondary swell), sea surface temperature, sea level with tides, ocean current. Backed by MFWAM, ECMWF WAM, GFS Wave, EWAM.
- **[UNEP GEMS/Water Global Freshwater Quality Archive](https://zenodo.org/records/14230628)** — ✅ `live` · `CC-BY-4.0 (open archive; additional data available under CC-BY-NC-4.0)` · _★_
  UNEP GEMS/Water's global freshwater quality archive: over 20 million measurements across 608 parameters from 13,660 monitoring stations. Hosted by the International Centre for Water Resources and Global Change at the German Federal Institute of Hydrology.
- **[WRI Aqueduct 4.0 — Global Water Risk Atlas](https://www.wri.org/data/aqueduct-global-maps-40-data)** — ✅ `live` · `Creative Commons (variant not specified on the source page - verify before publishing derived values)` · _★_
  WRI's global water risk framework: 13 baseline annual and 3 baseline monthly indicators covering water stress, depletion, variability and quality, plus CMIP6-driven projections for 2030, 2050 and 2080.

#### Candidates — verified, not yet reviewed by anyone in the network

- **[Copernicus EMS Rapid Mapping, flood delineations](https://mapping.emergency.copernicus.eu/activations/)** — 🌱 `candidate` · `Copernicus, Regulation (EU) 2021/696: "free, full and open access"; credit "Copernicus Emergency Management Service (© European Union, 2012-<year>)"`
  Mapped flood extents from Copernicus Emergency Management Service activations: observed flood, maximum extent and depth as GeoJSON and shapefiles per area of interest, with affected-area tables. Run by the European Commission's Joint Research Centre.
- **[FAO AQUASTAT, global information system on water and agriculture](https://data.apps.fao.org/aquastat/)** — 🌱 `candidate` · `CC BY 4.0 under FAO's Statistical Database Terms of Use (Annex 1 names AQUASTAT), with the clause against use in the promotion of a commercial enterprise; decided by Tomas Diez 2026-10-14 over the catalogue's CC BY-NC-SA label` · _★_
  FAO's country water statistics: renewable water resources (internal, external, total), the dependency ratio (the share flowing in from other countries), withdrawals by sector and source, irrigation and dams, for about 200 countries, with a symbol on every value saying whether it is official, estimated or imputed.
- **[GEOID-Flood (flood segmentation benchmark from Copernicus EMS Rapid Mapping)](https://huggingface.co/datasets/links-ads/geoid-flood)** — 🌱 `candidate` · `CC-BY-4.0`
  Mapped flood extents for 219 Copernicus EMS Rapid Mapping flood activations in 65 countries, 2016-2026, as 10 m tiles with Sentinel-1, Sentinel-2 and DEM layers and validated labels. Built by Fondazione LINKS (Turin) to train flood-mapping models.
- **[HydroATLAS — BasinATLAS v1.0](https://www.hydrosheds.org/hydroatlas)** — 🌱 `candidate` · `CC-BY-4.0` · _★_ · 🔌 `pack:hydro`
  HydroBASINS sub-basins at all 12 Pfafstetter levels, each with 281 hydro-environmental attributes (climate, land cover, soils, population, ecoregion). The same basin polygons as HydroBASINS, released under CC-BY 4.0.
- **[HydroATLAS — RiverATLAS v1.0 (HydroRIVERS)](https://www.hydrosheds.org/hydroatlas)** — 🌱 `candidate` · `CC-BY-4.0` · _★_ · 🔌 `pack:hydro`
  The world's rivers as 8.5 million reaches, wherever 10 km2 drains or 0.1 m3/s flows, with long-term discharge, Strahler order, upstream area and distance to the sea; RiverATLAS adds 281 attributes per reach. CC-BY 4.0.
- **[NASA FIRMS — active fire detections (VIIRS + MODIS)](https://firms.modaps.eosdis.nasa.gov/)** — 🌱 `candidate` · `CC0-1.0` · _BLI · SCL · BCN · BOS_ · 🔌 `pack:fire`
  NASA's Fire Information for Resource Management System: satellite-detected active fires and thermal anomalies from VIIRS (375 m) and MODIS (1 km), within about three hours of overpass, worldwide, with an archive back to 2000.
- **[OpenLandMap-soildb (30 m soil properties, 2000 to 2022)](https://openlandmap.org/)** — 🌱 `candidate` · `CC-BY-4.0`
  OpenGeoHub's global soil maps for Land & Carbon Lab: organic carbon, pH, bulk density, texture and soil type at 30 m, three depths to 1 m, in five steps from 2000 to 2022. Machine-learned, Cloud-Optimized GeoTIFFs, read anonymously.
- **[RESOLVE Ecoregions 2017](https://ecoregions.appspot.com/)** — 🌱 `candidate` · `CC-BY-4.0` · _★_
  The world's 846 terrestrial ecoregions in 14 biomes and 8 realms (Dinerstein et al. 2017), with each one's Nature Needs Half category. One shapefile, the revision of the 2001 WWF map. Names the ecoregion a place sits in.
- **[Sentinel-2 Level-2A (10 m surface reflectance, every 2 to 5 days)](https://planetarycomputer.microsoft.com/dataset/sentinel-2-l2a)** — 🌱 `candidate` · `Copernicus Sentinel data: free, full and open access under Regulation (EU) No 377/2014 and Commission Delegated Regulation (EU) No 1159/2013, for reproduction, distribution, communication to the public and adaptation, with a source notice. An open permission, not a named licence. See notes.`
  Surface reflectance from the two Copernicus Sentinel-2 satellites, every few days since 2015, at 10 to 60 m, with a per-pixel scene classification. Cloud-Optimized GeoTIFFs on Microsoft Planetary Computer, read anonymously.
- **[USGS Earthquake Catalog (ComCat) — real-time feeds and FDSN event API](https://earthquake.usgs.gov/earthquakes/search/)** — 🌱 `candidate` · `US public domain (USGS-authored data)` · _SCL · BLI · ★_
  The US Geological Survey's comprehensive earthquake catalogue: location, depth, magnitude, felt reports and shaking estimates for events worldwide, as key-free GeoJSON feeds refreshed every minute and a query API over the full archive.

### Region

- **[Bhutan 186 Watershed Boundaries (NSDI)](https://nsdi.systems.gov.bt/portal/sharing/rest/content/items/565e1b5cac0046e9b2f64b76d8c4bca0?f=json)** — ✅ `live` · `Open (Geo-Information Policy 2018 §6.3.1 open tier: "Open data shall be openly and freely accessible")`
  The 186-unit watershed delineation of Bhutan published by the Department of Water. Finer-grained than basin boundaries and usable as a sub-dzongkhag environmental reporting unit.
- **[Bhutan Land Use Land Cover 2020 (NSDI)](https://nsdi.systems.gov.bt/portal/sharing/rest/content/items/e9db104416b74226839b72b226cb3ae6?f=json)** — ✅ `live` · `Open (Geo-Information Policy 2018 §6.3.1 open tier: "Open data shall be openly and freely accessible")`
  National land use and land cover for Bhutan derived from Sentinel-2 imagery with random-forest classification, 87% overall accuracy, showing 69% forest cover. Published by the National Land Commission Secretariat.
- **[Bhutan National Solar Energy Roadmap Sites (NSDI)](https://nsdi.systems.gov.bt/portal/sharing/rest/content/items/3fdb11bd00d645ea9cd92ffdf708d4ce?f=json)** — ✅ `live` · `Open (Geo-Information Policy 2018 §6.3.1 open tier: "Open data shall be openly and freely accessible")`
  Candidate and planned solar generation sites identified under Bhutan's National Solar Energy Roadmap, published by the Department of Energy. Points, so this is a renewable-capacity siting layer.
- **[Bhutan River Basin Boundaries (NSDI)](https://nsdi.systems.gov.bt/portal/sharing/rest/content/items/547f76f1a5d54c5a9ddd6536baad7dd2?f=json)** — ✅ `live` · `Open (Geo-Information Policy 2018 §6.3.1 open tier: "Open data shall be openly and freely accessible")`
  River basin boundary polygons for Bhutan published by the Department of Water on the national spatial data infrastructure. Provides the hydrological regional frame for water-resource indicators.
- **[BMKG Prakiraan Cuaca (Indonesia public weather forecast API)](https://data.bmkg.go.id/prakiraan-cuaca/)** — ✅ `live` · `BMKG terms of use; attribution "Sumber: BMKG" mandatory; repackaging into third-party applications and commercial use require written permission from BMKG (Ketentuan Penggunaan s.9.3)` · _BLI_ · 🔌 `pack:forecast`
  Indonesia's meteorological agency publishes a three-day, 3-hourly forecast for every kelurahan and desa in the country, keyed by the level-IV administrative code, refreshed twice daily. Key-free JSON, 60 req/min/IP.
- **[GeoStat Environment Statistics (PxWeb) - Georgia](https://pc-axis.geostat.ge/PXWeb/pxweb/en/Database/Environment%20Statistics)** — ✅ `live` · `GeoStat open terms of use - download, use, adapt, modify, create derivative works, disseminate and share for any purpose including commercial, without prior permission; attribution to GEOSTAT required`
  Georgia's national environment statistics - air pollution, waste, water resources, forests, protected areas and environmental-economic accounts - queryable through a live PxWeb REST API run by GeoStat.
- **[Occitanie — Panorama des énergies renouvelables](https://www.data.gouv.fr/datasets/panorama-des-energies-renouvelables)** — ✅ `live` · `Licence Ouverte / Open Licence version 2.0`
  Time series of renewable energy production in Occitanie, 2008-2024, compiled by the region from RTE, SDeS and ENEDIS sources. Serves the renewable generation row of the FCI Environmental|Region cell.

#### Candidates — verified, not yet reviewed by anyone in the network

- **[BMKG hourly SYNOP observations on WMO WIS2](https://wis2-gdc.weather.gc.ca/collections/wis2-discovery-metadata/items/urn:wmo:md:id-bmkg:surface-based-observations)** — 🌱 `candidate` · `WMO Unified Data Policy, core data (free and unrestricted)` · _BLI_
  Hourly observations from BMKG's synoptic stations across Indonesia (temperature, humidity, pressure, wind, rain, cloud, visibility), published as WMO core data through WIS2 global brokers and caches, key-free.
- **[CORINE Land Cover and CLC+ Backbone (Copernicus Land Monitoring Service)](https://land.copernicus.eu/en/products/corine-land-cover)** — 🌱 `candidate` · `Copernicus, Delegated Regulation (EU) 1159/2013: "free, full and open"; credit the source and state any modification` · _BCN_
  Europe's reference land-cover inventory: 44 classes, 25 ha minimum mapping unit, for 1990 to 2018 plus change layers. CLC+ Backbone adds a 10 m raster with 11 classes for 2018, 2021 and 2023. Run by the EEA.
- **[E-OBS_EU daily gridded observations (Copernicus C3S)](https://cds.climate.copernicus.eu/datasets/insitu-gridded-observations-europe)** — 🌱 `candidate` · `CC-BY-4.0 for the E-OBS_EU subset from the Copernicus CDS only; whole-Europe E-OBS and the ecad.eu copy are non-commercial (excluded)` · _BCN_
  Daily temperature, precipitation, pressure, humidity, wind and radiation on a 0.1 and 0.25 degree grid from 1950, interpolated from ECA&D station series. The EU, Norway, Switzerland, Iceland and UK subset is the open one.
- **[EIA-923 Power Plant Operations Report (with EIA-860 plant locations)](https://www.eia.gov/electricity/data/eia923/)** — 🌱 `candidate` · `US public domain: EIA states US government publications are in the public domain and not subject to copyright protection.`
  Net generation and fuel use for every US power plant above 1 MW, monthly and annual, from the US Energy Information Administration. Joined to EIA-860 for each plant's county.
- **[Generalitat de Catalunya — Parcel·les i cultius de les explotacions (DUN) (uwe8-jqcu)](https://analisi.transparenciacatalunya.cat/d/uwe8-jqcu)** — 🌱 `candidate` · `Llicència oberta d'ús d'informació – Catalunya (reuse, redistribution and derived works; cite the source and the date of last update; do not alter or distort; no sublicensing)` · _BCN_
  Every agricultural parcel declared in Catalonia's annual farm declaration (DUN), 2023–2025, as polygons with the declared crop, variety, irrigation, cover and net area. Published by the Departament d'Agricultura, Ramaderia, Pesca i Alimentació.
- **[Global Power Plant Database v1.3.0 (WRI)](https://datasets.wri.org/dataset/globalpowerplantdatabase)** — 🌱 `candidate` · `CC-BY-4.0` · _BCN · BOS · SCL · BLI_
  WRI's open list of the world's power plants: 34,936 geolocated plants in 167 countries with capacity in MW, primary fuel, commissioning year, owner and reported or estimated annual generation 2013-2019. Frozen at v1.3.0; WRI says it is no longer maintained.
- **[USGS National Land Cover Database (NLCD), MRLC](https://www.mrlc.gov/data)** — 🌱 `candidate` · `US public domain: MRLC describes NLCD as public domain information on the nation's land cover; the WCS declares no fees and no access constraints.`
  30 m land cover for the conterminous US in 16 classes from Landsat, by the Multi-Resolution Land Characteristics consortium led by USGS. Served as bulk downloads and through a keyless WCS.

### City

- **[AlphaEarth Foundations - Satellite Embedding V1 (Google DeepMind)](https://developers.google.com/earth-engine/datasets/catalog/GOOGLE_SATELLITE_EMBEDDING_V1_ANNUAL)** — ✅ `live` · `CC-BY-4.0 (attribution required)` · _★_ · 🔌 `pack:earth`
  Annual 10 m global embeddings (64 dimensions per pixel) learned from Sentinel-1/2, Landsat, GEDI, ERA5 and more, 2017-2024. A general-purpose land representation: change, similarity and classification without labels.
- **[ARSO hourly air quality measurements (Slovenia)](http://www.arso.gov.si/xml/zrak/ones_zrak_urni_podatki_zadnji.xml)** — ✅ `live` · `CC-BY-4.0`
  Hourly XML feed from Slovenia's national air quality network - 24 stations, three of them in Ljubljana, reporting PM10, PM2.5, NO2, O3, SO2, benzene, CO and NOx with coordinates and elevation.
- **[Boston - Greenhouse Gas Emissions inventory](https://data.boston.gov/dataset/greenhouse-gas-emissions)** — ✅ `live` · `Open Data Commons Public Domain Dedication and License (PDDL)` · _BOS_
  Annual citywide greenhouse gas inventory for Boston covering 2005 to 2021, published as three CSVs: community-wide emissions, local government operations emissions, and local government fuels.
- **[Emissions de GES de la collectivite montrealaise (GPC)](https://donnees.montreal.ca/dataset/emissions-ges-collectivite-montrealaise)** — ✅ `live` · `CC-BY-4.0`
  Community-scale greenhouse gas inventory for Montreal built on the GPC protocol, carrying GPC reference numbers and Scope 1/2/3 across stationary energy, transport, waste, IPPU and AFOLU.
- **[Geoportal Kvaliteta zraka Grada Zagreba](https://data.gov.hr/ckan/dataset/geoportal-kvaliteta-zraka)** — ✅ `live` · `Otvorena dozvola (OD)`
  Inventory of Zagreb's urban air-quality monitoring stations - location, substances measured, operating institution and competent authority - served as CSV, GeoJSON, KML and SHP from the city's ArcGIS Hub.
- **[Google Air Quality API](https://developers.google.com/maps/documentation/air-quality)** — 💲 `paywalled` · `Google Maps Platform terms (free quota tier available)` · _★_
  500m-resolution PM2.5 + AQI grid derived from regulatory stations, satellite, and modelling. Global coverage with hourly updates.
- **[Kamakura Waste and Recycling Open Data (鎌倉市 ごみ・資源オープンデータ)](https://www.city.kamakura.kanagawa.jp/gomi/shigen.html)** — ✅ `live` · `CC-BY-4.0`
  Four CSV series on Kamakura's municipal waste system: incineration tonnage and waste generation split household/commercial, recycling rate, and resource collection volume. The recycling rate series runs FY2010-FY2024, rising 46.5% to 59.8%.
- **[Local authority collected waste management - annual results (England)](https://www.gov.uk/government/statistics/local-authority-collected-waste-management-annual-results)** — ✅ `live` · `Open Government Licence v3.0`
  Per-authority and regional waste tonnage, recycling rates and household waste per person for England, 2024/25 with a back-series to 2012-13, published as ODS spreadsheets from WasteDataFlow returns.
- **[Luchtmeetnet / Landelijk Meetnet Luchtkwaliteit (RIVM)](https://api-docs.luchtmeetnet.nl/)** — ✅ `live` · `CC-BY-4.0`
  The Dutch national air quality monitoring network, run by RIVM with regional environment agencies. Open JSON API serving station metadata and hourly concentrations for NO2, PM10, PM2.5, O3 and more.
- **[OpenAQ](https://openaq.org/)** — ✅ `live` · `CC-BY-4.0` · _BCN · BOS · SCL · BLI · ★_
  Reference-grade air quality aggregator. Pulls from ~10k+ regulatory monitoring stations globally and harmonises to a common schema. Free API; v3 needs a free key from an OpenAQ account.
- **[RSQA - Indice de la qualite de l'air, temps reel (Montreal)](https://donnees.montreal.ca/dataset/rsqa-indice-qualite-air)** — ✅ `live` · `CC-BY-4.0`
  Hourly air quality index per monitoring station from Montreal's RSQA network, covering SO2, CO, O3, NO2 and PM2.5. Published as a rolling daily CSV, updated about ten minutes past each hour.
- **[Sensor.Community](https://sensor.community/)** — ✅ `live` · `DbCL-1.0` · _BCN · ★_
  Citizen-science air quality sensor network rooted in Germany, active across the EU. ~30k SDS011-based PM sensors with public API and bulk archive download.
- **[Seoul Daily Average Air Environment Information (서울시 기간별 일평균 대기환경 정보)](https://data.seoul.go.kr/dataList/OA-2220/S/1/datasetView.do)** — ⛔ `deprecated` · `공공누리 1유형 : 출처표시 (상업적 이용 및 변경 가능) - KOGL Type 1`
  Daily-average air quality index, PM10, ozone, NO2, CO and SO2 for Seoul, with a series running from 1987 to 2025. The ~38-year depth is exceptional for an urban air-quality record.
- **[Seoul GHG Inventory by Direct/Indirect (서울시 온실가스 인벤토리 직간접별 현황)](https://data.seoul.go.kr/dataList/OA-21082/S/1/datasetView.do)** — ⛔ `deprecated` · `공공누리 1유형 : 출처표시 (상업적 이용 및 변경 가능) - KOGL Type 1`
  Seoul's annual greenhouse gas inventory split by direct and indirect emissions, published by the city's Climate and Environment Bureau. Companion dataset OA-21081 gives the same inventory broken out by sector.
- **[SYKE municipal and regional greenhouse gas emissions (ALas)](https://paastot.hiilineutraalisuomi.fi/)** — ✅ `live` · `CC-BY-4.0`
  Per-municipality and per-region GHG emissions by sector for Finland under the ALas/Hinku model - electricity, heating, transport, industry, agriculture, waste - downloadable as Excel tables. Run by SYKE.
- **[UK local authority and regional greenhouse gas emissions statistics](https://www.gov.uk/government/statistics/uk-local-authority-and-regional-greenhouse-gas-emissions-statistics-2005-to-2024)** — ✅ `live` · `Open Government Licence v3.0`
  Annual territorial GHG emissions for every UK local authority and region, 2005-2024, as an 82.6 MB CSV plus Excel tables. Excludes aviation, shipping, military transport and fluorinated gases.

#### Candidates — verified, not yet reviewed by anyone in the network

- **[ADEME SINOE — Chiffres-clés DMA (déchets ménagers et assimilés) par département](https://www.data.gouv.fr/datasets/sinoe-r-chiffres-cles-dma-hors-gravats/)** — 🌱 `candidate` · `Licence Ouverte / Open Licence v2.0 (Etalab)`
  Household and similar waste (DMA) per département, tonnes and kg per inhabitant, from ADEME's SINOE waste observatory. This series runs 2009–2017.
- **[Eurostat Urban Audit — Municipal waste generated (urb_cenv, EN4008V)](https://ec.europa.eu/eurostat/databrowser/view/urb_cenv/default/table)** — 🌱 `candidate` · `Eurostat reuse policy (Commission Decision 2011/833/EU), reuse authorised with acknowledgement`
  Municipal waste generated (domestic and commercial) per city, in thousand tonnes, for the Urban Audit cities of the EU and EFTA, 2007–2024.
- **[Generalitat de Catalunya — Estadístiques de residus municipals (69zu-w48s)](https://analisi.transparenciacatalunya.cat/d/69zu-w48s)** — 🌱 `candidate` · `Llicència oberta d'ús d'informació – Catalunya (reuse, redistribution and derived works; cite the source and the date of last update; do not alter or distort)` · _BCN_
  Municipal waste for every Catalan municipality, 2000–2024: tonnes and kg per inhabitant, separate collection by stream, and where the residual fraction went (landfill, incineration, mechanical-biological treatment).
- **[Landsat Collection 2 Level-2 surface temperature (USGS, via Microsoft Planetary Computer)](https://planetarycomputer.microsoft.com/dataset/landsat-c2-l2)** — 🌱 `candidate` · `US public domain (USGS-authored data)` · _BLI · ★_
  USGS Landsat Collection 2 Level-2 products, including the surface temperature band (ST_B10) at 30 m, resampled from 100 m thermal pixels; Landsat 8 and 9 together revisit every 8 days. Served by Microsoft Planetary Computer as Cloud-Optimised GeoTIFFs behind a STAC API.
- **[MODIS Land Surface Temperature MOD11A1/MYD11A1 v061 (NASA, via Microsoft Planetary Computer)](https://planetarycomputer.microsoft.com/dataset/modis-11A1-061)** — 🌱 `candidate` · `CC0-1.0` · _BLI · ★_
  NASA's daily 1 km land surface temperature and emissivity from MODIS on Terra (~10:30 and 22:30 local) and Aqua (~13:30 and 01:30), day and night, since 2000. Served by Microsoft Planetary Computer as Cloud-Optimised GeoTIFFs behind a STAC API.
- **[RETC Chile — Generación municipal de residuos no peligrosos (SINADER)](https://datosretc.mma.gob.cl/dataset/generacion-municipal-de-residuos-no-peligrosos)** — 🌱 `candidate` · `CC-BY-4.0` · _SCL_
  Non-hazardous municipal waste declared through SINADER for every Chilean comuna, 2014–2024, in tonnes, with the destination (sanitary landfill, other disposal, recovery).
- **[Statistikamt Nord — Abfallentsorgung in Hamburg, Teil 3 Einsammlung von Abfällen (Q II 9)](https://suche.transparenz.hamburg.de/dataset/abfallentsorgung-in-hamburg-2024-teil-3-einsammlung-von-abfaellen)** — 🌱 `candidate` · `dl-de-by-2.0`
  Waste collected by Hamburg's public collection, 2012–2024, in tonnes and kg per inhabitant, split into residual household and bulky waste, separately collected organics, recyclables (Wertstoffe), electrical equipment and other waste.
- **[US EPA AirData pre-generated files (AQS)](https://aqs.epa.gov/aqsweb/airdata/download_files.html)** — 🌱 `candidate` · `US public domain: EPA data is in the public domain by default under 17 U.S.C. 105 unless otherwise specified.`
  Annual and daily summaries from every regulatory air monitor in the US, exported from EPA's Air Quality System as yearly zip files. Keyless.
- **[Ville de Paris — Quantité de déchets produits et triés par habitant et par an](https://opendata.paris.fr/explore/dataset/quantite-de-dechets-produits-et-tries-par-habitant-et-par-an/)** — 🌱 `candidate` · `Licence Ouverte (Etalab)`
  Household waste per Parisian per year, 2019–2024, split into residual waste and the sorted streams (packaging, glass, biowaste, occasional waste).

### Community

- **[AirGradient](https://www.airgradient.com/)** — ✅ `live` · `CC-BY-4.0 (data) + custom open (hardware)` · _★_ · 🔌 `pack:airgradient`
  Open-hardware indoor + outdoor air quality monitoring network with public REST API. PM2.5, PM10, CO2, TVOC, NOx, temperature, humidity. ~10k+ devices deployed globally; transparent pricing for the open variant.
- **[Bali Air Dispatch](https://baliairdispatch.com/)** — ✅ `live` · `Public-interest archive; redistribution encouraged with attribution to Bali Air Dispatch and to the originating network named in each row. Upstream readings remain under their networks' terms.` · _BLI_ · 🔌 `pack:bali-air-dispatch`
  Island-wide PM2.5 archive for Bali aggregating eight sensor networks (Nafas, IQAir, PurpleAir, AQICN, OpenAQ, AirGradient, Smart Citizen, Airly) into one key-free, read-only API with raw and humidity-corrected values.
- **[iNaturalist](https://www.inaturalist.org/)** — ✅ `live` · `CC-BY-NC (default per-observation; varies by uploader)` · _★_
  Community species observation platform. ~200M+ research-grade observations globally with photo verification by community identifiers. Used as the de facto biodiversity citizen-science layer.
- **[Smart Citizen](https://smartcitizen.me/)** — ✅ `live` · `CC-BY-SA-4.0 (data) + GPL-3.0 (firmware/hardware)` · _BCN · ★_ · 🔌 `pack:smartcitizen`
  Open-hardware community sensor network from Fab Lab Barcelona / IAAC. ~25k kits deployed globally measuring PM2.5, sound, temperature, humidity, light, CO2. FOSS hardware + firmware, public REST API.

#### Candidates — verified, not yet reviewed by anyone in the network

- **[CoCoRaHS (Community Collaborative Rain, Hail and Snow Network)](https://www.cocorahs.org/)** — 🌱 `candidate` · `CC-BY-4.0` · _BOS_
  Volunteers read a standard rain gauge every morning and report rain, hail and snow. Run by the Colorado Climate Center; covers the United States, Canada and the Bahamas, with a key-free daily export.
- **[OpenLitterMap](https://openlittermap.com/)** — 🌱 `candidate` · `ODbL-1.0` · _★_
  Citizen-science map of litter and plastic pollution: geotagged photos, each tagged by object, material and brand, verified by people before they reach the map. Open source (GPL-3.0), data under ODbL.
- **[openSenseMap](https://opensensemap.org/)** — 🌱 `candidate` · `PDDL-1.0` · _★_
  Citizen sensor stations worldwide, mostly senseBox and Sensor.Community kits, reporting temperature, humidity, pressure and PM2.5/PM10 every few minutes. Run by the senseBox team in Münster, key-free API.


## Social

### Planet

- **[UNDP Human Development Report — composite indices time series](https://hdr.undp.org/data-center/documentation-and-downloads)** — ✅ `live` · `Not formally stated — UNDP commits to free public accessibility of key statistics; licence UNCONFIRMED` · _★_
  UNDP Human Development Report Office composite indices as a single tidy CSV covering 1990-2023: HDI, inequality-adjusted HDI, Gender Development Index and Gender Inequality Index for around 193 countries.
- **[UNESCO Institute for Statistics (UIS) API](https://api.uis.unesco.org/api/public/versions)** — ✅ `live` · `Could not be verified — UNESCO data is commonly CC-BY-SA-3.0-IGO but neither the terms page nor the disclaimer carried licence text` · _★_
  UNESCO's official statistics API for education, science, culture and demographics. Indicator CR.3 gives upper-secondary completion rate and CR.3.GPIA its gender parity index, matching the framework's education- access and gender indicators directly.
- **[WHO Global Health Observatory (GHO) OData API](https://ghoapi.azureedge.net/api/WHOSIS_000001)** — ✅ `live` · `Not retrievable from the API endpoint — WHO GHO is generally CC-BY-NC-SA-3.0-IGO but this is UNVERIFIED` · _★_
  WHO's official global health statistics service exposed as an open OData API. Indicator WHOSIS_000001 carries life expectancy at birth by country, year and sex with confidence intervals; hundreds of other indicators share the interface.
- **[World Bank Poverty and Inequality Platform (PIP)](https://pip.worldbank.org/)** — ✅ `live` · `CC-BY-4.0 (World Bank dataset terms)` · _★_
  The World Bank's authoritative poverty and distributional statistics engine, computed from harmonised household surveys. Serves headcount, poverty gap, Gini, MLD and full income deciles per country-year with survey provenance.

### Bioregion

- **[Glottolog](https://glottolog.org/meta/downloads)** — ✅ `live` · `CC-BY-4.0` · _★_
  The Max Planck Institute for Evolutionary Anthropology's catalogue of the world's languages, dialects and families, with geographic coordinates per languoid and full bibliographic references. Openly licensed and versioned with DOIs.
- **[LandMark — Global Platform of Indigenous and Community Lands](https://www.landmarkmap.org/data-methods/access-data)** — ✅ `live` · `CC-BY-SA-4.0 (plus assent to LandMark Terms of Service)` · _★_
  The only global georeferenced platform mapping Indigenous and community lands, run by a WRI-originated steering group. Carries community-level polygons plus national tenure-security scoring against ten legal indicators.

#### Candidates — verified, not yet reviewed by anyone in the network

- **[US Census Gazetteer, American Indian / Alaska Native / Native Hawaiian Areas](https://www.census.gov/geographies/reference-files/time-series/geo/gazetteer-files.html)** — 🌱 `candidate` · `No named licence. US federal work, no domestic copyright; the Bureau names no licence of its own (same position as us-census-acs).`
  Land and water area and an internal point for every federally and state-recognised American Indian, Alaska Native and Native Hawaiian area, from the Census Bureau's TIGER geography.

### Region

- **[Bhutan Education Centers - Schools (NSDI)](https://nsdi.systems.gov.bt/portal/sharing/rest/content/items/4959d9acb1e141e0a363b8dd91ac803b?f=json)** — ✅ `live` · `Open (Geo-Information Policy 2018 §6.3.1 open tier: "Open data shall be openly and freely accessible")`
  Point locations of schools and colleges across Bhutan published by the National Land Commission Secretariat. Supports education-access indicators when joined to gewog and dzongkhag boundaries.
- **[GDELT — Global Database of Events, Language & Tone](https://www.gdeltproject.org/)** — ✅ `live` · `CC-BY-4.0` · _★_
  Real-time news event + tone time series in 100+ languages. Parses global news media to extract entities, themes, sentiment. ~150M events per year. Bulk download + BigQuery integration.
- **[IHME Global Burden of Disease](https://ghdx.healthdata.org/gbd-2021)** — ✅ `live` · `custom open (registration required)` · _★_
  Mortality + morbidity by cause × geography × age × year for ~370 diseases and injuries across ~200 countries. The de facto global health-burden time series.
- **[Japan 2020 Census Workplace/School Location Tabulation (従業地・通学地集計)](https://www.e-stat.go.jp/stat-search/files?page=1&layout=datalist&lid=000001296018)** — ✅ `live` · `政府標準利用規約（第2.0版）- explicitly CC BY 4.0 compatible`
  The 2020 Census tabulation of population by place of residence cross-tabulated against place of work or school at municipality level - a true municipality-to-municipality origin-destination commuting matrix, plus daytime and night-time population.
- **[Occitanie — lycées et offre de formation](https://www.data.gouv.fr/organizations/region-occitanie)** — ✅ `live` · `Licence Ouverte / Open Licence version 2.0`
  Occitanie's open datasets on its upper-secondary schools and their training offer, including the mapped school register, the 2025-26 school-year list and the evolution of vocational course provision.
- **[WHO Open Data Repository](https://data.who.int/)** — ✅ `live` · `CC-BY-NC-SA-3.0-IGO` · _★_
  World Health Organization global health observatory + indicator repository. ~2,000 indicators across countries, themes, time.

#### Candidates — verified, not yet reviewed by anyone in the network

- **[ILOSTAT](https://ilostat.ilo.org/)** — 🌱 `candidate` · `CC-BY-4.0 for databases and datasets published from 3 May 2023. Anything produced before that date is NOT automatically Creative Commons and must be checked per work; microdata is excluded entirely. See notes.` · _BLI · SCL · ★_
  The ILO's labour statistics: employment, unemployment, informality, working time and wages for some 190 countries, by sex and age, with a key-free query API returning CSV or JSON.
- **[WorldPop](https://hub.worldpop.org/)** — 🌱 `candidate` · `CC-BY-4.0` · _★_
  Gridded population estimates for every country at 100 m, 2000–2020, built by dasymetric redistribution of census counts. The open population denominator for places whose census is a decade old.

### City

- **[Barcelona - Resultats electorals per seccio censal](https://opendata-ajuntament.barcelona.cat/data/api/action/package_show?id=est-eleccions-locals-seccio-censal)** — ✅ `live` · `CC-BY-4.0` · _BCN_
  Historical results for municipal, autonomic and general elections in Barcelona, published at census-section granularity - the finest official spatial unit below the district.
- **[Cambridge - Housing stock, permits and code violations](https://data.cambridgema.gov/Housing/Housing-Stock-and-Residential-Properties-by-Neighb/wiba-69ua)** — ✅ `live` · `Open Data Commons Public Domain Dedication and License (PDDL)` · _BOS_
  City of Cambridge housing series: housing stock and residential properties by neighbourhood, residential permits from 1996, housing code violations, and foreclosure filings from 2003.
- **[CBS Kerncijfers wijken en buurten](https://www.cbs.nl/nl-nl/cijfers/detail/85984NED)** — ✅ `live` · `Verveelvoudiging is toegestaan, mits het CBS als bron wordt vermeld (CC-BY-4.0 site-wide)`
  Statistics Netherlands' core indicators for every Dutch municipality, district and neighbourhood - population, household composition, income, housing, cars, energy use, distance to services - via the StatLine OData API.
- **[INE Spain — Tempus3 JSON API](https://www.ine.es/)** — ✅ `live` · `CC-BY-4.0` · reviewed TD 2026-09 · _BCN · ★_
  Spain's national statistics office: official municipal population, census, labour and price statistics for all 8,000-plus municipalities, through a key-free JSON API.
- **[Seoul Employment Indicators (서울시 고용지표 통계)](https://data.seoul.go.kr/dataList/OA-475/S/1/datasetView.do)** — ⛔ `deprecated` · `공공누리 1유형 : 출처표시 (상업적 이용 및 변경 가능) - KOGL Type 1`
  Monthly unemployment rate, employment rate and labour-force participation rate for Seoul, broken out by sex. Sourced from KOSIS and republished by the city on its open data portal.
- **[Seoul Living Population by Administrative Dong (행정동 단위 서울 생활인구)](https://data.seoul.go.kr/dataList/OA-14991/S/1/datasetView.do)** — ⛔ `deprecated` · `공공누리 1유형 : 출처표시 (상업적 이용 및 변경 가능) - KOGL Type 1`
  Hourly estimates of the population actually present in each Seoul administrative dong, built by fusing city administrative data with telecom data. Daily updates from 2017 to the present.

#### Candidates — verified, not yet reviewed by anyone in the network

- **[Eurostat Urban Audit (urb_* — cities and greater cities)](https://ec.europa.eu/eurostat/web/cities)** — 🌱 `candidate` · `Commission Decision 2011/833/EU — reuse for commercial or non-commercial purposes authorised with the source acknowledged. NOT CC-BY-4.0, which covers the site's editorial content only. See notes for the non-commercial exception.` · _BCN · ★_
  Eurostat's city-level statistics: population, living conditions, labour, housing and environment for 969 European cities and greater cities, each with an official Urban Audit code that joins to LAU.
- **[IBGE SIDRA / servicodados API (Brazil)](https://servicodados.ibge.gov.br/api/docs)** — 🌱 `candidate` · `No named licence. Open by Decreto nº 8.777/2016, the Brazilian federal Open Data Policy, which IBGE's own Dados Abertos page cites and under which it publishes its Plano de Dados Abertos. No Creative Commons statement anywhere on that page or the API docs.` · _★_
  Brazil's statistics institute: population, census, agriculture and economic aggregates for all 5,570 municipalities through a key-free API, with the official municipal code and its full territorial hierarchy on every row.
- **[INE Chile — Estimaciones y proyecciones de población 2002–2035 por comuna (base 2017)](https://www.ine.gob.cl/estadisticas-por-tema/demografia-y-poblacion/estimaciones-y-proyecciones-de-poblacion)** — 🌱 `candidate` · `CC-BY-SA-4.0` · _SCL_
  Population for every Chilean comuna, by sex, urban/rural area and age group, for 30 June of each year 2002–2035, projected from the 2017 census.
- **[INEGI Censo de Población y Vivienda 2020 — ITER (Mexico)](https://www.inegi.org.mx/programas/ccpv/2020/)** — 🌱 `candidate` · `Términos de Libre Uso de la Información del INEGI — copying, distribution, adaptation and commercial exploitation are all permitted with attribution. An open permission governed by Mexican law, not a named licence; no SPDX id exists for it.` · _★_
  Mexico's 2020 census, published down to the locality: population, housing, education and services for every locality in the country, with official geostatistical codes and coordinates, as open CSV.
- **[JRC Global Human Settlement Layer (GHSL)](https://human-settlement.emergency.copernicus.eu/)** — 🌱 `candidate` · `CC-BY-4.0` · _★_
  The European Commission's global record of where people and buildings are: population, built-up surface and a settlement classification on a 100 m grid from 1975 to 2030, plus a city-by-city Urban Centre Database.
- **[Kontur Population (400 m H3 hexagons)](https://www.kontur.io/datasets/population-dataset/)** — 🌱 `candidate` · `CC BY, version not stated; see notes` · _★_
  Population counts for every inhabited H3 hexagon on Earth at resolution 8 (about 0.7 km2 each), fused by Kontur from GHSL, Facebook HRSL, Microsoft buildings and OpenStreetMap. Published on HDX, globally and per country.
- **[Mobility Database (MobilityData)](https://mobilitydatabase.org)** — 🌱 `candidate` · `Catalogue metadata CC0-1.0; each feed under its agency's own licence (urls.license), and an empty field does not pass` · _BCN_
  Catalogue of about 8,000 public transport and shared-mobility feeds (GTFS, GTFS Realtime, GBFS) in more than 99 countries, run by MobilityData. It replaced TransitFeeds, which was deprecated in December 2025.
- **[US Census Bureau American Community Survey (ACS) API](https://www.census.gov/data/developers/data-sets/acs-5year.html)** — 🌱 `candidate` · `No named licence. Published as open data under OMB M-10-06 and EO 13642; the API terms require a specific attribution notice, quoted in notes. US federal works carry no domestic copyright, which is the usual basis — but the Bureau names no licence of its own.` · _BOS · ★_
  The United States' rolling household survey: population, income, housing, commuting and employment down to block group, five-year estimates, queried by FIPS geography through a public API.

### Community


#### Candidates — verified, not yet reviewed by anyone in the network

- **[GeoNames](https://www.geonames.org)** — 🌱 `candidate` · `CC-BY-4.0` · _★_
  Global gazetteer of about 13 million named places (towns, neighbourhoods, hills, rivers) with coordinates, feature class, admin codes and population where known. Daily dumps per country.


## Economic

### Planet

- **[Appropedia](https://www.appropedia.org/)** — ✅ `live` · `CC-BY-SA-4.0 (site default; proprietary licences allowed only on approval)` · _★_ · 🛠 design
  The wiki of appropriate technology and sustainable development: build instructions, project pages and research for tools people make and repair locally. The largest openly licensed body of practical how-to on the web.
- **[Atlas of Economic Complexity (Harvard Growth Lab)](https://atlas.hks.harvard.edu/)** — ✅ `live` · `CC0-1.0` · _★_
  Global trade + economic-complexity indicators (ECI, product-space, diversification metrics) for ~250 countries × ~6,000 products. Public GraphQL API plus bulk tables on Harvard Dataverse.
- **[Climate Funds Update](https://climatefundsupdate.org/data-dashboard/)** — ✅ `live` · `Not stated on the source page — freely downloadable, licence UNDECLARED` · _★_
  Independent monitor of multilateral climate finance run by ODI and Heinrich Boell Stiftung. Tracks money pledged, deposited and approved by fund, contributor country and recipient country, downloadable as Excel.
- **[Field Ready — humanitarian supply solutions](https://www.fieldready.org/)** — ✅ `live` · `CERN-OHL variant per catalogue metadata on 156 of 193 items — the organisation's own site says All rights reserved. Confirmation pending, see notes.` · _★_ · 🛠 design
  Designs for parts and tools made where they are needed instead of shipped: medical fittings, water and sanitation parts, shelter hardware. Built for aid contexts where the supply chain is the failure.
- **[OHM — Open Hardware Manager](https://www.openhardwaremanager.org/)** — ✅ `live` · `not stated` · _★_ · 🛠 match
  A matcher between open hardware designs and the workshops that could build them: pick a design, rank facilities by capability with a domain-aware match, export the chosen workshops' contact details. It holds no facilities of its own — it reads them from Maps of Making.
- **[OKH-LOSH — Library of Open Source Hardware](https://github.com/iop-alliance/OpenKnowHow)** — 📋 `planned` · `not stated` · _★_ · 🛠 design
  The Linked-Data successor to Open Know-How v1: an ontology and graph database for open hardware design metadata, maintained by Open Source Ecology Germany and re-integrated into the Internet of Production Alliance in May 2024.
- **[Open Know-How Search (Internet of Production Alliance)](https://search.openknowhow.org/)** — ✅ `live` · `Creative Commons — version and variant not stated by the publisher (see notes)` · _★_ · 🛠 design
  A federated index of Open Know-How manifests — machine-readable descriptions of hardware designs, each naming its own files, processes and licence. The closest thing open hardware has to a card catalogue.
- **[Open Lab Starter Kit (OLSK)](https://www.inmachines.net/open-lab-starter-kit)** — ✅ `live` · `CERN-OHL-W-2.0 on eight of the nine repositories; OLSK-Large-3D-Printer is GPL-3.0. Per-repository, verified 2026-09-22 — see notes.` · _★_ · 🛠 design
  Eight open-source digital fabrication machines with full build files — two lasers, two CNC mills, two 3D printers, a vinyl cutter and a 3D scanner, plus shared electronics. How a lab gets its machines rather than buys them.
- **[OSHWA Open Source Hardware Certification](https://certification.oshwa.org/)** — ✅ `live` · `CC-BY-SA-4.0` · _★_ · 🛠 design
  The register of hardware certified as open source by the Open Source Hardware Association — each entry a project that has committed to publishing its design files under an open licence, with a certification UID to cite.
- **[Our World in Data — grapher CSV endpoints](https://ourworldindata.org/grapher/food-supply-kcal.csv)** — ✅ `live` · `CC-BY-4.0 for OWID's processing; upstream licences still apply to underlying values` · _★_
  OWID republishes FAOSTAT, World Bank and other series as clean, tidy, versioned CSVs at a stable URL pattern. Useful as the machine-readable escape hatch when an upstream agency's own API is unreachable.
- **[Things That Work (Fab City Foundation)](https://ttw.fab.city/)** — ✅ `live` · `CC-BY-SA-4.0 (content); MIT (code); third-party assets under their own terms` · _★_ · 🛠 design
  A curated index of solutions for when services fail — drinkable water when the tap is cut, light in a blackout, a part to print when the supply chain is gone. Tagged by what each one does and which scarcity it answers.
- **[World Bank What a Waste 2.0](https://datacatalog.worldbank.org/search/dataset/0039597)** — ✅ `live` · `CC-BY-4.0` · _★_
  Municipal solid waste accounts: per-capita generation, composition, collection and treatment for ~217 economies, plus a city-level table.
- **[World Bank World Development Indicators](https://datacatalog.worldbank.org/search/dataset/0037712/World-Development-Indicators)** — ✅ `live` · `CC-BY-4.0` · _★_
  The World Bank's flagship cross-country indicator database served through a free unauthenticated REST API. Carries global and national GDP, value added by sector, adjusted net savings and natural-resource depletion rents.

### Bioregion

- **[Eurostat — Circular Material Use Rate (cei_srm030)](https://ec.europa.eu/eurostat/api/dissemination/statistics/1.0/data/cei_srm030)** — ✅ `live` · `Eurostat re-use policy (Commission Decision 2011/833/EU) — free re-use with attribution` · _BCN · ★_
  Eurostat's circularity headline indicator: the share of material recycled and fed back into the economy as a fraction of total material use. The only officially compiled, openly licensed, machine-readable circularity-share series in existence.
- **[Eurostat — Environmental Goods and Services Sector (EGSS)](https://ec.europa.eu/eurostat/databrowser/view/env_ac_egss1/default/table?lang=en)** — ✅ `live` · `Eurostat re-use policy (Commission Decision 2011/833/EU) — free re-use with attribution, equivalent to CC-BY-4.0` · _BCN · ★_
  Eurostat's official green-jobs account: employment in full-time equivalents, value added and output for the environmental goods and services sector, split by NACE industry and CEPA/CReMA environmental purpose, for EU and EFTA countries.
- **[Eurostat — Municipal waste by waste management operations (env_wasmun) and recycling rate (cei_wm011)](https://ec.europa.eu/eurostat/databrowser/view/env_wasmun/default/table)** — ✅ `live` · `Eurostat reuse policy (Commission Decision 2011/833/EU), reuse authorised with acknowledgement` · reviewed TD 2026-09 · _BCN_
  Municipal waste per country, generated and by treatment (recycling, composting, energy recovery, incineration, landfill), in tonnes and kg per inhabitant, 1995–2024, with the recycling rate derived from it (2000–2024).
- **[EXIOBASE 3 — multi-regional environmentally extended input-output tables](https://zenodo.org/records/5589597)** — ✅ `live` · `CC-BY-SA-4.0 for v3.8.2 — NOTE v3.9.6 and later are non-commercial only, see notes` · _★_
  Global multi-regional environmentally extended input-output database covering 44 countries plus 5 rest-of-world regions and 163 industries, with employment, material, land and emissions satellite accounts alongside monetary flows.
- **[FAOSTAT Food Balance Sheets](https://www.fao.org/faostat/en/#data/FBS)** — ✅ `live` · `CC-BY-4.0 (FAO standard database licence — not confirmable from the pages fetched; verify at download)` · _★_
  FAO Food Balance Sheets: production, imports, exports, stock change, feed, seed, losses and food supply per commodity per country. The canonical basis for any food self-sufficiency ratio.
- **[materialflows.net (UN International Resource Panel)](https://www.materialflows.net/)** — ✅ `live` · `custom open (UN IRP terms)` · _★_
  Economy-wide material flow accounts published by the UN International Resource Panel. National-level material extraction, imports, exports, consumption by category.
- **[OECD Green Growth Indicators (SDMX)](https://sdmx.oecd.org/public/rest/dataflow/OECD.ENV.EPI/all/latest)** — ✅ `live` · `OECD terms — CC-BY-4.0 for most OECD statistical data, not restated on the SDMX endpoint; verify per dataflow` · _★_
  OECD's green growth indicator set delivered over a public SDMX REST API with no key. Carries green jobs, environmental goods and services trade, environmental taxation, fossil-fuel support and resource productivity for OECD and partner economies.
- **[OECD Material Flow Accounts (SDMX)](https://sdmx.oecd.org/public/rest/dataflow/OECD.ENV.EPI/all/latest)** — ✅ `live` · `OECD terms — CC-BY-4.0 for most OECD statistical data, not restated on the endpoint` · _★_
  OECD economy-wide material flow accounts by material category covering metals, non-metallic minerals, biomass and fossil energy carriers. Includes domestic material consumption and material footprint, the consumption-based measure needed for honest circularity accounting.
- **[UN SEEA Global Data Collection](https://seea.un.org/en/data/global-data-collection)** — 📋 `planned` · `Not stated` · _★_
  UN Statistics Division's environmental-economic accounting programme. Currently a country-implementation tracker plus an Excel questionnaire collection; a compiled global account database is announced but not yet published.
- **[World Bank Carbon Pricing Dashboard](https://datacatalog.worldbank.org/search/dataset/0042051)** — ✅ `live` · `CC-BY-4.0` · _★_
  World Bank register of carbon taxes and emissions trading systems worldwide with prices, coverage and revenues by jurisdiction, at both national and sub-national level. Companion to the annual State and Trends of Carbon Pricing report.
- **[World Bank Changing Wealth of Nations (CWON)](https://datacatalog.worldbank.org/search/dataset/0042066)** — ✅ `live` · `CC-BY-4.0` · _★_
  World Bank wealth accounts measuring produced, human and natural capital as stocks per country. The only globally consistent open natural-capital valuation series, machine-readable through the Data360 API.

#### Candidates — verified, not yet reviewed by anyone in the network

- **[BTS T-100 Air Carrier Statistics (freight by airport)](https://www.transtats.bts.gov/Tables.asp?QO_VQ=EEE)** — 🌱 `candidate` · `US public domain: data.bts.gov, BTS's own catalogue, lists it as Public Domain U.S. Government. bts.gov's own pages could not be read (403).`
  Monthly passengers, freight and mail carried by every airline on every US airport pair, domestic and international, from the Bureau of Transportation Statistics.
- **[Eurostat — Trade in waste by type of material and partner (env_wastrdmp)](https://ec.europa.eu/eurostat/databrowser/view/env_wastrdmp/default/table)** — 🌱 `candidate` · `Eurostat reuse policy (Commission Decision 2011/833/EU), reuse authorised with acknowledgement` · _BCN_
  Imports and exports of waste by material (paper, plastics, rubber, wood, textiles, glass, organic, mineral and metals) per country, by partner, in tonnes and euros, 2004–2025, including trade within and outside the EU.
- **[OECD Trade in Value Added (TiVA) 2025, SDMX](https://www.oecd.org/en/data/datasets/trade-in-value-added.html)** — 🌱 `candidate` · `OECD Terms and Conditions, Data, Permitted Use: any purpose including commercial, credit the OECD, same acknowledgment carried into sub-licences` · _★_
  OECD trade in value added indicators from its inter-country input-output tables, 1995-2022, about 80 economies. FD_VA_SH with the country as its own counterpart is the share of what the country buys that was made at home, by industry.

### Region

- **[Asian KLEMS](http://www.asiaklems.net/)** — ✅ `live` · `custom open` · _BLI_
  Sectoral productivity database for 12 Asian economies including Indonesia. Capital, Labour, Energy, Materials, Services at the industry level.
- **[BMF Datenportal - Bundeshaushalt Gesamtuebersicht (S05)](https://www.bundesfinanzministerium.de/Datenportal/Daten/offene-daten/haushalt-oeffentliche-finanzen/s05-bundeshaushalt-Gesamtuebersicht/s05-bundeshaushalt-Gesamtuebersicht.html)** — ✅ `live` · `dl-de/by-2-0 (Datenlizenz Deutschland - Namensnennung - Version 2.0)`
  The German federal budget overview as open data from the Federal Ministry of Finance: revenue, expenditure and their development over time, released as CSV and XLSX alongside the ministry's other fiscal series.
- **[Budget de depenses du Quebec - Secretariat du Conseil du tresor](https://www.donneesquebec.ca/recherche/dataset/budget-de-depenses)** — ✅ `live` · `CC-BY-4.0`
  Quebec's annual expenditure budget tabled at the Assemblee nationale, as CSV - ministry credits, transfer credits by project and beneficiary, special funds and non-budgetary bodies. 2021-22 to 2026-27.
- **[CBS Gemeentebegrotingen; baten en lasten naar regio en grootteklasse](https://www.cbs.nl/nl-nl/cijfers/detail/83641NED)** — ✅ `live` · `Verveelvoudiging is toegestaan, mits het CBS als bron wordt vermeld (CC-BY-4.0 site-wide)`
  Budgeted revenue and expenditure of Dutch municipalities per taakveld (policy field), in millions of euro and euro per inhabitant, broken down by province and municipality size class. 2017-2026, annual, via StatLine OData.
- **[Core Responsibilities as per Public Accounts of Canada](https://open.canada.ca/data/en/dataset/c9675417-100a-433a-92d4-79b710408def)** — ✅ `live` · `Open Government Licence - Canada`
  Canadian federal expenditure broken out by departmental core responsibility in CSV and XML - the closest published analogue to a functional or COFOG-style classification of federal spending.
- **[DGFiP — Balances comptables des régions depuis 2010](https://www.data.gouv.fr/datasets/balances-comptables-des-regions-depuis-2010)** — ✅ `live` · `Licence Ouverte / Open Licence version 2.0`
  Accounting balances of every French region's principal and annexe budgets, 2010 onward, published by DGFiP. Fills the region rung of the public-budget ladder for all French Fab City members from one national file.
- **[Fabriqué en Occitanie — artisans et entreprises affiliés](https://www.data.gouv.fr/datasets/artisans-et-entreprises-affilies-a-la-marque-fabrique-en-occitanie)** — ✅ `live` · `Licence Ouverte / Open Licence version 2.0`
  Register of artisans and firms certified under Occitanie's regional made-here mark, with an accompanying product list. A rare open, named registry of locally manufacturing producers at regional scale.
- **[GeoStat National Accounts (PxWeb) - Georgia](https://pc-axis.geostat.ge/PXWeb/pxweb/en/Database/National%20Accounts)** — ✅ `live` · `GeoStat open terms of use - download, use, adapt, modify, create derivative works, disseminate and share for any purpose including commercial, without prior permission; attribution to GEOSTAT required`
  Georgia's national accounts database, split by methodology into SNA 1993 and SNA 2008 branches, served through GeoStat's live PxWeb REST API under an open attribution licence.
- **[Idescat external trade of Catalonia by province (comest)](https://www.idescat.cat/pub/?id=comest&lang=en)** — ✅ `live` · `Idescat reuse conditions: reuse allowed if the source is cited, the content is not altered and the update date is stated (no named licence)` · reviewed TD 2026-09 · _BCN_
  Imports and exports of goods for Catalonia and its four provinces, in value and weight, by partner country, TARIC product and transport mode, monthly from 1994 and annual 1994-2025, from AEAT customs records via Idescat.
- **[Kanagawa Prefectural Economic Accounts (神奈川県県民経済計算)](https://catalog.opendata.pref.kanagawa.jp/dataset/e73a198f6ebb90f4ef6c570a995fc8ff)** — ✅ `live` · `CC-BY-4.0`
  Kanagawa's SNA-consistent regional accounts: gross prefectural product by economic activity (nominal and real chain-linked), income distribution, expenditure-side GDP, integrated accounts, and employment by economic activity.
- **[Kanagawa Prefecture Transaction-Level Expenditure (神奈川県 1件ごとの支出情報)](https://catalog.opendata.pref.kanagawa.jp/dataset/92b4932f5f41d4ba0750bde96b6b1bdf)** — ✅ `live` · `CC-BY-4.0`
  Transaction-level expenditure records for Kanagawa Prefecture's general and special accounts, published monthly as XLSX by the prefectural Accounting Bureau under CC BY 4.0. Individual payments, not aggregates.
- **[Korea Local Finance Yearbook - Budget (지방재정365 지방재정연감(예산))](https://www.data.go.kr/data/15138678/fileData.do)** — ✅ `live` · `이용허락범위 제한 없음 (no restriction on scope of use)`
  Annual budget totals and itemised detail for every Korean local government, explicitly including 특별·광역시도, 도, 시, 군 and 자치구, so Seoul and all 25 of its districts are in scope. The bulk route to the gu tier.
- **[Korea Local Fiscal Independence Ratio, Final (지방재정365 재정자립도(최종))](https://www.data.go.kr/data/15058102/openapi.do)** — ✅ `live` · `이용허락범위 제한 없음 (no restriction on scope of use)`
  The share of each Korean local authority's budget it can fund from its own revenue sources, computed on the year-end final budget. A direct fiscal-autonomy indicator comparable across all Korean municipalities from FY2010.
- **[Korea National Revenue/Expenditure Settlement by Account (회계별 세입/세출결산 현황)](https://www.data.go.kr/data/15056702/openapi.do)** — ✅ `live` · `이용허락범위 제한 없음 (no restriction on scope of use)`
  Korean central-government revenue and expenditure settlement by accounting type, alongside national bond status, tax revenue, tax burden ratio and supplementary budget trends. The national rung of the Korean budget ladder.
- **[KOSIS Indicator Information API (국가데이터처 KOSIS 지표정보 조회 서비스)](https://www.data.go.kr/data/15127763/openapi.do)** — ✅ `live` · `공공저작물 : 출처표시 (제 1유형) - KOGL Type 1, attribution only`
  REST access to the KOSIS 100 major national indicators spanning population, employment, economic trends and prices, plus North Korea and G20 series. The general-purpose route into Korea's national statistics database.
- **[LAKLEMS — Latin America KLEMS](http://www.iadb.org/research/latin-american-klems-database)** — ⏳ `stale` · `custom open (IDB terms)` · _SCL_
  Sectoral productivity database for 18 Latin American economies. Capital, Labour, Energy, Materials, Services inputs at industry level. Maintained by IDB and partner institutions.
- **[Main Estimates - Treasury Board of Canada Secretariat](https://search.open.canada.ca/opendata/)** — ✅ `live` · `Open Government Licence - Canada`
  Canada's annual appropriation estimates by department and vote, published as CSV per fiscal year running 1 April to 31 March. Each year is a separate CKAN package, discoverable through the open API.
- **[Metroverse (Harvard Growth Lab)](https://metroverse.hks.harvard.edu/)** — ✅ `live` · `CC-BY-4.0` · _BCN · BOS · SCL_
  City-level economic-complexity dashboard covering ~1,200 metro areas. Industry employment, knowledge clusters, peer-city benchmarks, growth predictions.
- **[Presupuesto Abierto Argentina](https://www.presupuestoabierto.gob.ar/sici/datos-abiertos)** — ✅ `live` · `CC-BY-4.0`
  Argentina's national budget credit, revenue, physical execution and cross-cutting financial analysis, published by the Secretaría de Hacienda. Queryable through a documented v1 REST API and as bulk open data.
- **[Profil financier des municipalites locales - MAMH Quebec](https://www.donneesquebec.ca/recherche/dataset/profil-financier-des-municipalites-locales)** — ✅ `live` · `Creative Commons 4.0 Attribution (CC-BY) licence - Quebec (qc-cc-by)`
  Derived financial and fiscal profiles with computed ratios for Quebec municipalities, pre-aggregated to municipality, MRC, administrative region, population class and province. CSV and XLSX, 2018-2025.
- **[Public Expenditure Statistical Analyses (PESA) - HM Treasury](https://www.gov.uk/government/statistics/public-expenditure-statistical-analyses-2026)** — ✅ `live` · `Open Government Licence v3.0`
  HM Treasury's annual analysis of UK public spending by function, department and economic category, published as chapter and annex Excel tables plus a 246-page report. The UK national budget rung.
- **[Rapport financier des organismes municipaux - MAMH Quebec](https://www.donneesquebec.ca/recherche/dataset/rapport-financier-des-organismes-municipaux-et-autres-documents)** — ✅ `live` · `Creative Commons 4.0 Attribution (CC-BY) licence - Quebec (qc-cc-by)`
  Annual financial returns filed by every Quebec municipality, MRC, metropolitan community, transit body and regie, keyed on COD_GEO. 189 resources in XLSX and CSV covering 2015-2026.
- **[Région Occitanie — budgets primitifs, supplémentaires et comptes administratifs](https://www.data.gouv.fr/organizations/region-occitanie)** — ✅ `live` · `Licence Ouverte / Open Licence version 2.0`
  Occitanie's own voted budgets (primitif and supplémentaire) and executed comptes administratifs, published as M57 line-item files split between payment credits and multi-year programme authorisations.
- **[SICONFI DCA - Declaracao de Contas Anuais (estados e municipios)](https://www.tesourotransparente.gov.br/ckan/dataset/api-extrato-entes)** — ✅ `live` · `Open Data Commons Open Database License (ODbL)`
  Brazil's National Treasury annual accounts declaration for states and municipalities as a JSON API, keyed on the IBGE code. Gives the state-tier budget rung - gross realised revenue, deductions and transfers down.
- **[StatFin - General government expenditure by function (COFOG)](https://pxdata.stat.fi/PxWeb/api/v1/en/StatFin/jmete)** — ✅ `live` · `CC-BY-4.0`
  Finnish general government expenditure classified by COFOG function, served through Statistics Finland's PxWeb REST API. The only verified COFOG-coded public spending series for Finland.
- **[StatFin - Regional accounts (altp)](https://pxdata.stat.fi/PxWeb/api/v1/en/StatFin/altp)** — ✅ `live` · `CC-BY-4.0`
  Finnish regional accounts - GDP, gross value added and industry composition at maakunta level, including Pohjois-Pohjanmaa (code 17), the region containing Oulu. Served via Statistics Finland's PxWeb API.
- **[STATISTIK AUSTRIA open.data](https://data.statistik.gv.at/web/catalog.jsp)** — ✅ `live` · `CC-BY-4.0`
  Statistics Austria's open data catalogue: national and regional statistics on labour, prices, trade, regional and national accounts, tourism, transport, demography, health and education, in CSV and JSON with some OGC services.
- **[vulekamali - South African Budget Data Portal](https://vulekamali.gov.za/datasets)** — ✅ `live` · `National Treasury Terms and Conditions - use, download, copy, publish, distribute and transmit freely including commercially; attribution to National Treasury plus date of publication and disclosure of modifications required`
  National Treasury and Imali Yethu budget portal carrying national and provincial estimates of revenue and expenditure, budgeted-versus-actual spending, division of revenue and appropriation acts.
- **[Yucatan Datos Abiertos - Egresos y Cuenta Publica del Estado](https://transparencia.yucatan.gob.mx/datos_abiertos.php)** — ✅ `live` · `Datos digitales puestos a disposicion de cualquier persona para ser usados, reutilizados y redistribuidos libremente`
  The State of Yucatan's expenditure data as open CSV: annual Cuenta Publica 2021-2024 and quarterly execution reports 2021-2025, each shipped with a data dictionary. Published by the state transparency office.

#### Candidates — verified, not yet reviewed by anyone in the network

- **[BPS Bali average monthly spending per person by non-food group (Susenas)](https://bali.bps.go.id/id/statistics-table/2/MzA1IzI=/rata-rata-pengeluaran-per-kapita-sebulan-menurut-kelompok-bukan-makanan-provinsi-bali--rupiah-.html)** — 🌱 `candidate` · `BPS website terms (bps.go.id/id/term-of-use): free, worldwide, perpetual, non-exclusive use including commercial, copying, distribution and derivatives, with citation; content stays subject to copyright and BPS may change the terms without notice. The BPS WebAPI (non-commercial, key) is excluded. Used from the website only by maintainer decision (Tomas Diez, 2026-09-27)` · reviewed TD 2026-09 · _BLI_
  Average monthly spending per person in Bali by non-food group (housing, energy, health, education, transport, clothing and footwear, durable goods and others), in rupiah, from BPS's Susenas household survey, 2019 onwards; a matching table covers food groups.
- **[BPS Bali exports by main commodity group (HS 2-digit)](https://bali.bps.go.id/id/statistics-table/1/NDEjMQ==/-ekspor-provinsi-bali-menurut-kelompok-komoditas-utama--2017-2025.html)** — 🌱 `candidate` · `BPS website terms (bps.go.id/id/term-of-use): free, worldwide, perpetual, non-exclusive use including commercial, copying, distribution and derivatives, with citation; content stays subject to copyright and BPS may change the terms without notice. The BPS WebAPI (non-commercial, key) is excluded. Used from the website only by maintainer decision (Tomas Diez, 2026-09-27)` · _BLI_
  Exports of Bali province by its main HS 2-digit commodity groups, 2017-2025: volume in kilograms, value in US dollars and share, top groups plus the rest.
- **[BPS Bali value of output by major industrial group (large and medium industry)](https://bali.bps.go.id/id/statistics-table/1/NzcjMQ==/nilai-output-menurut-golongan-pokok-industri-di-provinsi-bali--2018-2021.html)** — 🌱 `candidate` · `BPS website terms (bps.go.id/id/term-of-use): free, worldwide, perpetual, non-exclusive use including commercial, copying, distribution and derivatives, with citation; content stays subject to copyright and BPS may change the terms without notice. The BPS WebAPI (non-commercial, key) is excluded. Used from the website only by maintainer decision (Tomas Diez, 2026-09-27)` · _BLI_
  Value of output of Bali's large and medium manufacturing establishments (IBS survey) by KBLI 2-digit division, 2018-2021, in million rupiah: goods produced, industrial services, change in stocks, other income and total.
- **[ComexStat Brazilian exports by state of production and ISIC division (MDIC/SECEX)](https://comexstat.mdic.gov.br/)** — 🌱 `candidate` · `Open government data under Decreto 8.777/2016 (reuse limited to crediting the source). The gov.br site footer reads CC BY-ND 3.0; read as the website's editorial licence, not the data's, by maintainer decision (Tomas Diez, 2026-09-27)`
  Brazil's foreign trade statistics from MDIC/SECEX: exports and imports by product (NCM, SH, ISIC, CUCI), state and municipality, monthly from 1997, FOB US dollars and kilograms, with a key-free API.
- **[Destatis foreign trade by federal state (Statistischer Bericht Außenhandel)](https://www.destatis.de/DE/Themen/Wirtschaft/Aussenhandel/Publikationen/Downloads-Aussenhandel/statistischer-bericht-aussenhandel-2070100251125.html)** — 🌱 `candidate` · `Destatis: reproduction and distribution, also in extracts, permitted with source attribution; GENESIS-Online content under dl-de/by-2-0`
  Monthly statistical report on German foreign trade, with exports and imports for each of the 16 Länder, monthly and annual, in thousand euro, published as an XLSX with machine-readable CSV sheets.
- **[Eurostat maritime transport of goods by port](https://ec.europa.eu/eurostat/web/transport/database)** — 🌱 `candidate` · `Eurostat reuse policy: commercial and non-commercial reuse authorised with acknowledgement (Decision 2011/833/EU)` · _BCN_
  Gross weight of goods handled in EU and EFTA ports, inwards and outwards, by cargo type and partner port, quarterly and annual, from Eurostat's maritime transport statistics (Directive 2009/42/EC).
- **[Eurostat Structural Business Statistics by NUTS 2 region](https://ec.europa.eu/eurostat/web/structural-business-statistics)** — 🌱 `candidate` · `Commission Decision 2011/833/EU — reuse for commercial or non-commercial purposes authorised with the source acknowledged. NOT CC-BY-4.0, which covers the site's editorial content only. See notes.` · _BCN · ★_
  Enterprises, local units and persons employed by NUTS 2 region and NACE activity: how much manufacturing capacity a European region actually has, and how many people it employs.
- **[Eurostat — Freight and mail air transport by main airports (avia_gooa)](https://ec.europa.eu/eurostat/databrowser/view/avia_gooa/default/table)** — 🌱 `candidate` · `Eurostat reuse policy (Commission Decision 2011/833/EU), reuse authorised with acknowledgement` · _BCN_
  Freight and mail loaded and unloaded at each main EU and EFTA airport, in tonnes, monthly, quarterly and annual, by national, intra-EU and extra-EU transport.
- **[French customs regional foreign trade (DGDDI, le kiosque)](https://lekiosque.finances.gouv.fr/site_fr/regions/Region_index.asp)** — 🌱 `candidate` · `DGDDI: reuse allowed with the integrity of the data respected and the source and reference date cited (Licence Ouverte not named)`
  Exports and imports of goods for each French region and département, in thousand euro, by A129 product and partner country, annual and quarterly, from the customs directorate's statistics site.
- **[IBGE annual industrial survey by state and CNAE division (PIA-Empresa, SIDRA 1849)](https://sidra.ibge.gov.br/tabela/1849)** — 🌱 `candidate` · `IBGE terms: data from IBGE publications and databases may be used by third parties with IBGE cited as the source; a transformed table must say who transformed it`
  Brazil's annual industrial survey, local units with 5 or more persons employed, by state (UF) and CNAE 2.0 division, 2007-2023: gross value of industrial production, net sales revenue, industrial net sales and persons employed, in thousand reais.
- **[IBGE household budget survey 2017-2018, spending by type and state (POF, SIDRA 6715 and 6972)](https://sidra.ibge.gov.br/tabela/6715)** — 🌱 `candidate` · `IBGE terms: data from IBGE publications and databases may be used by third parties with IBGE cited as the source; a transformed table must say who transformed it`
  Average monthly household spending by type of expenditure and state (UF) from IBGE's Pesquisa de Orçamentos Familiares 2017-2018: food at and away from home, clothing, medicines, furniture and household articles, appliances, phones, toys, in reais per family, with the number of families (table 6977).
- **[Idescat industrial turnover by destination of sales (EIE)](https://www.idescat.cat/indicadors/?id=aec&n=15464&lang=en)** — 🌱 `candidate` · `Idescat reuse conditions: reuse allowed if the source is cited, the content is not altered and the update date is stated (no named licence); built on INE's Structural Business Statistics, CC BY 4.0 at INE` · _BCN_
  Turnover of industrial companies in Catalonia by activity group (CCAE-2009) and geographic destination of sales (Spain, rest of the EU, rest of the world), in thousand euro, annual 1999-2024, from Idescat's Structural Business Statistics in the Industrial Sector, based on INE's survey.
- **[Idescat material flow accounts of Catalonia (CFM)](https://www.idescat.cat/pub/?id=cfm&lang=en)** — 🌱 `candidate` · `Idescat reuse conditions: reuse allowed if the source is cited, the content is not altered and the update date is stated (no named licence)` · _BCN_
  Economy-wide material flow accounts for Catalonia, annual 2000-2023, in tonnes: domestic extraction, imports and exports split into abroad and the rest of Spain, domestic material consumption (DMC), direct material input and material productivity, following Eurostat's MFA methodology with interregional trade added.
- **[INE Chile annual industrial survey, establishment microdata (ENIA)](https://www.ine.gob.cl/estadisticas-por-tema/industria-energia-y-construccion)** — 🌱 `candidate` · `INE Chile's terms: CC BY-SA 4.0 (ine.gob.cl/terminos-de-uso-y-licencia-de-datos-abiertos), with a rule against re-identifying people or firms in microdata; datos.gob.cl's cc-nc label contradicts the publisher` · _SCL_
  Chile's census-type annual industrial survey (Encuesta Nacional Industrial Anual), one row per manufacturing establishment with region and CIIU Rev.4 industry: gross value of production, total income and export income, inputs and employment. CSV 2017-2024, Access back to 1995.
- **[INE Chile household budget survey, Gran Santiago spending by COICOP group (EPF)](https://www.ine.gob.cl/estadisticas-por-tema/sociedad-y-condiciones-de-vida/encuesta-de-presupuestos-familiares)** — 🌱 `candidate` · `INE Chile's terms: CC BY-SA 4.0 (ine.gob.cl/terminos-de-uso-y-licencia-de-datos-abiertos); datos.gob.cl's cc-nc label contradicts the publisher` · _SCL_
  INE Chile's Encuesta de Presupuestos Familiares: mean household spending per month by COICOP division, group and product for Gran Santiago and the other regional capitals, with households and persons. VIII EPF (2016-17, COICOP 1999) and IX EPF (2021-22, COICOP 2018); tables and microdata.
- **[OECD Regional and Metropolitan Database](https://data-explorer.oecd.org/)** — 🌱 `candidate` · `OECD Terms and Conditions (last updated 1 July 2024) — reuse for any purpose including commercial, with attribution that must be passed on to sub-licensees. An open permission, not a named licence. See notes.` · _BCN · BOS · SCL · ★_
  OECD's sub-national statistics: GDP, labour, demography and climate exposure for regions (TL2/TL3) and functional urban areas across member and partner countries, served as SDMX.
- **[Servicio Nacional de Aduanas (Chile) — import and export declarations](https://datos.gob.cl/organization/servicio_nacional_de_aduanas)** — 🌱 `candidate` · `ODC-By-1.0 (2019+ and most imports); ODbL-1.0 for some 2009–2018 years; CC-BY for aggregates` · _SCL_
  Chile's customs service publishes every import and export declaration line as monthly files on datos.gob.cl: port of loading and unloading, HS code, partner country, weight and FOB/CIF value, 2003 to 2026.
- **[Statistikamt Nord exports and imports of Hamburg (G III 1 / G III 3)](https://suche.transparenz.hamburg.de/dataset?q=G_III_1_G_III_3)** — 🌱 `candidate` · `dl-de-by-2.0 on the Transparenzportal; the files' own imprint permits extracts with attribution and reserves other rights`
  Annual and quarterly exports and imports of the Land Hamburg in thousand euro, by product group and by partner country, from the Statistical Office for Hamburg and Schleswig-Holstein, published through the Transparenzportal.
- **[Statistikamt Nord manufacturing in Hamburg (E I 1, annual)](https://www.statistik-nord.de/fileadmin/Dokumente/E_I_1_j22_HH.xlsx)** — 🌱 `candidate` · `Statistikamt Nord imprint: extracts may be reproduced and distributed with attribution, all other rights reserved. Not on the Transparenzportal, so no dl-de-by-2.0. Used under these terms by maintainer decision (Tomas Diez, 2026-09-27)`
  Annual report on manufacturing, mining and quarrying in Hamburg: establishments, persons employed, gross pay, turnover, foreign turnover and export share, and (from 2022) turnover from own production, by WZ 2008 division, for establishments with 20 or more persons employed. XLSX, final results.
- **[US Census Bureau international trade by port (intltrade porths)](https://www.census.gov/foreign-trade/data/index.html)** — 🌱 `candidate` · `US public domain (Census Bureau work; API terms require a no-endorsement notice)` · _BOS_
  Monthly US imports and exports by port of entry or exit and HS commodity, with value in dollars and shipping weight split by vessel, air and containerised cargo, from the Census Bureau's international trade API.
- **[US Census County Business Patterns (CBP)](https://www.census.gov/programs-surveys/cbp.html)** — 🌱 `candidate` · `No named licence. US federal work, no domestic copyright; the Bureau names no licence of its own (same position as us-census-acs).`
  Annual establishments, mid-March employment and payroll for every US county by NAICS industry, from the Census Bureau's Business Register.
- **[US Census exports by metropolitan area](https://www.census.gov/foreign-trade/statistics/state/index.html)** — 🌱 `candidate` · `US public domain (Census Bureau work, 17 USC 105)` · _BOS_
  Quarterly and annual US goods exports for each metropolitan statistical area, in million US dollars, published by the Census Bureau as one XLSX per quarter (metroqQYYYY.xlsx).

### City

- **[Barcelona - Cens d'activitat economica i padro de l'IAE](https://opendata-ajuntament.barcelona.cat/data/api/action/package_show?id=cens-locals-planta-baixa-act-economica)** — ✅ `live` · `CC-BY-4.0` · _BCN_
  Two complementary Barcelona business registers: a census of ground-floor commercial premises by activity, and the padro of the economic activities tax (IAE) by activity type. Together a business-density signal.
- **[Barcelona - Pressupost municipal i execucio](https://opendata-ajuntament.barcelona.cat/data/api/action/package_show?id=evolucio-despeses-per-capitols-i-articles)** — ✅ `live` · `CC-BY-4.0` · _BCN_
  Ajuntament de Barcelona publishes its municipal budget and its settled execution as annual CSV series - revenue and expenditure, planned (inicial) and liquidated, by chapter, article and programme.
- **[Boston - Capital Plan](https://data.boston.gov/dataset/capital-budget)** — ✅ `live` · `Open Data Commons Public Domain Dedication and License (PDDL)` · _BOS_
  City of Boston five-year capital investment plan, FY27-31, roughly 4.4 billion USD, published as bulk CSV with a PDF data dictionary and refreshed annually.
- **[Boston - Checkbook Explorer](https://data.boston.gov/dataset/checkbook-explorer)** — ✅ `live` · `Open Data Commons Public Domain Dedication and License (PDDL)` · _BOS_
  Actual executed City of Boston expenditure by vendor and department, transaction level, published as per-fiscal-year CSVs from FY2012 onward and refreshed monthly.
- **[Boston - Operating and Revenue Budget](https://data.boston.gov/dataset/operating-budget)** — ✅ `live` · `Open Data Commons Public Domain Dedication and License (PDDL)` · _BOS_
  City of Boston adopted operating budget and revenue budget, published as bulk CSV with a PDF data dictionary, by department and programme for the General Fund.
- **[Budget de fonctionnement - Ville de Montreal](https://donnees.montreal.ca/dataset/budget)** — ✅ `live` · `CC-BY-4.0`
  Annual operating budget for the Ville de Montreal and the agglomeration, tabled each autumn for the following calendar year. XLSX series 2013-2026, published by the Service des finances.
- **[Cambridge - Capital budget](https://data.cambridgema.gov/d/9chi-2ed3)** — ✅ `live` · `Open Data Commons Public Domain Dedication and License (PDDL)` · _BOS_
  City of Cambridge capital budget project funding by fiscal year, FY2020 to FY2031, with per-project latitude and longitude for each funded capital project.
- **[Cambridge - Operating budget, revenues and expenditures](https://data.cambridgema.gov/d/ixyv-mje6)** — ✅ `live` · `Open Data Commons Public Domain Dedication and License (PDDL)` · _BOS_
  City of Cambridge annual operating budget as two paired Socrata datasets - budgeted revenues by source and budgeted expenditures by department and division - covering FY2011 to FY2027.
- **[DGFiP Balances comptables des communes](https://www.data.gouv.fr/datasets/balances-comptables-des-communes-en-2024/)** — ✅ `live` · `Licence Ouverte / Open Licence version 2.0`
  Full DGFiP accounting balances for every French commune, covering principal and ancillary budgets (budgets principaux et budgets annexes), published yearly by the French finance ministry as CSV, JSON and ZIP.
- **[DGFiP Comptes individuels des communes (fichier global)](https://data.economie.gouv.fr/explore/dataset/comptes-individuels-des-communes-fichier-global-2023-2024/)** — ✅ `live` · `Licence Ouverte 2.0`
  DGFiP annual individual accounts for every French commune, published as one global file per year cohort on the Ministry of Finance open-data portal. Carries revenue, expenditure, debt and balance-sheet aggregates per commune.
- **[DGFiP — Balances comptables des groupements à fiscalité propre depuis 2010](https://www.data.gouv.fr/datasets/balances-comptables-des-groupements-a-fiscalite-propre-depuis-2010)** — ✅ `live` · `Licence Ouverte / Open Licence version 2.0`
  Accounting balances of French intercommunal groupings (EPCI — métropoles, communautés d'agglomération, communautés de communes), 2010 onward, from DGFiP. The only open source covering the EPCI fiscal tier nationally.
- **[INEGI DENUE - Directorio Estadistico Nacional de Unidades Economicas](https://www.inegi.org.mx/servicios/api_denue.html)** — ✅ `live` · `INEGI Terminos de Libre Uso de la Informacion`
  Mexico's national business register as a geocoded REST API: over five million establishments with activity code, employee-size band, address and coordinates. Run by INEGI, free token required.
- **[INEGI EFIPEM - Estadistica de Finanzas Publicas Estatales y Municipales](https://www.inegi.org.mx/programas/finanzas/)** — ✅ `live` · `INEGI Terminos de Libre Uso de la Informacion`
  INEGI's annual revenue-and-expenditure series for every Mexican state government, municipality, Mexico City and its 16 demarcaciones, 1989-2025, keyed on the INEGI state and municipality clave.
- **[Japan 2021 Economic Census for Business Activity (経済センサス-活動調査)](https://www.e-stat.go.jp/stat-search/files?tstat=000001145590)** — ✅ `live` · `政府標準利用規約（第2.0版）- explicitly CC BY 4.0 compatible`
  Japan's full-coverage census of every business establishment and enterprise, giving number of establishments, employees and sales by industry down to municipality level. Survey reference June 2021, published 2023-06-27, updated through December 2025.
- **[Kamakura City Budget and Settlement Open Data (鎌倉市 予算・決算オープンデータ)](https://www.city.kamakura.kanagawa.jp/zaisei/yosan.html)** — ✅ `live` · `CC-BY-4.0`
  Kamakura City publishes initial budget and final settlement, each split into revenue and expenditure, as annual CSV files covering FY2004-FY2024 under CC BY 4.0. Classified by the Japanese statutory 目的別 (purpose) and 性質別 (nature) schemes.
- **[Kota Denpasar - APBD (Ringkasan dan konsistensi RKPD-APBD)](https://satudata.denpasarkota.go.id/dataset?q=APBD)** — ✅ `live` · `Lainnya (Domain Publik)` · _BLI_
  Kota Denpasar publishes its annual budget summaries and RKPD-to-APBD consistency documents as CKAN datasets, mostly from BPKAD, in CSV with a public-domain licence.
- **[Local authority revenue expenditure and financing England - Revenue Outturn multi-year data set](https://www.gov.uk/government/statistics/local-authority-revenue-expenditure-and-financing-england-revenue-outturn-multi-year-data-set)** — ✅ `live` · `Open Government Licence v3.0`
  Per-authority English local government revenue expenditure and financing from statutory RO returns, 2017-18 to 2024-25, as one CSV time series on CIPFA SeRCOP service lines. Covers Plymouth.
- **[Local Government Finance Survey, Japan (地方財政状況調査)](https://www.e-stat.go.jp/stat-search/files?toukei=00200251&tstat=000001077755)** — ✅ `live` · `政府標準利用規約（第2.0版）- explicitly CC BY 4.0 compatible`
  Japan's standardised annual fiscal survey of every local authority, FY1990-FY2025, with 4,973 tables in the municipal section alone, keyed on 団体コード so municipalities are directly comparable. The federatable cross-municipal fiscal series for Japan.
- **[Municipal Money (South Africa National Treasury)](https://municipaldata.treasury.gov.za/)** — ✅ `live` · `National Treasury Terms of Use - free commercial and non-commercial reuse, redistribution permitted, attribution to National Treasury plus date of publication required`
  National Treasury's municipal finance API for all 292 South African municipalities: budgeted and audited income, expenditure, cash flow, capital and grants, 2008-09 to 2025-26. Built with OpenUp.
- **[Municipal Settlement Status Survey, Japan (市町村別決算状況調)](https://www.soumu.go.jp/iken/zaisei/r06_shichouson.html)** — ✅ `live` · `公共データ利用規約（第1.0版）PDL1.0 - explicitly CC BY 4.0 compatible`
  MIC's pre-tabulated annual settlement tables for all Japanese municipalities, FY2002-FY2024, as ten Excel files per year split 市部/町村 covering summary, revenue breakdown, expenditure by purpose and by nature, and outstanding local debt.
- **[ONS Regional gross domestic product - local authorities](https://www.ons.gov.uk/economy/grossdomesticproductgdp/datasets/regionalgrossdomesticproductlocalauthorities)** — ✅ `live` · `Open Government Licence v3.0`
  Balanced UK regional GDP 1998-2023 in current prices and chained volume measures for local authority districts, unitary authorities, Scottish council areas and ITL regions. Excel.
- **[Paris - Budgets votes et comptes administratifs](https://opendata.paris.fr/api/explore/v2.1/catalog/datasets?where=theme%3D%22Administration%20et%20Finances%20Publiques%22)** — ✅ `live` · `Open Database License (ODbL)`
  The City of Paris finance corpus on its own open-data portal - voted budgets (planned) and comptes administratifs (executed) for principal and ancillary budgets, plus debt, fixed assets, grants paid and the balance sheet.
- **[Paris - Etats speciaux d'arrondissement (sub-municipal budgets)](https://opendata.paris.fr/api/explore/v2.1/catalog/datasets?where=search%28%22etats%20speciaux%22%29)** — ✅ `live` · `Open Database License (ODbL)`
  Paris publishes the etats speciaux d'arrondissement - the budget delegated to each of its arrondissements - as open data, both voted and executed. A rare case of public finance published BELOW the municipal tier.
- **[Poslovni register Slovenije (AJPES business register)](https://podatki.gov.si/publisher/agencija_republike_slovenije_za_javnopravne_evidence_in_storitve)** — ✅ `live` · `CC-BY-4.0`
  Slovenia's national business register from AJPES - every registered entity with its seat municipality, giving business density and sector composition for Ljubljana. CSV, XML and a programmatic interface.
- **[Presupuesto Abierto Chile — Pagos municipales](https://presupuestoabierto.gob.cl/municipalities)** — ✅ `live` · `CC-BY-SA-4.0` · _SCL_
  Transaction-level payments made by every Chilean municipality, keyed on the official comuna code (CUT). Run by DIPRES (Dirección de Presupuestos, Ministerio de Hacienda). Served as filterable CSV over a public REST API.
- **[Proracun Grada Zagreba](https://data.zagreb.hr/dataset/proracun-grada-zagreba-2026)** — ✅ `live` · `Otvorena dozvola (OD)`
  Consolidated City of Zagreb budget - planned revenue and expenditure by year, published as XLSX and CSV on the city open data portal. Two datasets cover 2026 (plus 2027-2028 projections) and 2022-2025.
- **[Reddition de comptes financiere - Ville de Montreal](https://donnees.montreal.ca/dataset/reddition-comptes-financiere)** — ✅ `live` · `CC-BY-4.0`
  Budget-versus-actual financial accountability reporting for Montreal, allowing comparison of fiscal and budgetary data for the same year. Eight annual XLSX files covering 2018-2025.
- **[Regionaldatenbank Deutschland - Kommunale Kassenergebnisse (71517)](https://www.regionalstatistik.de/genesis/online?operation=statistic&code=71517)** — ✅ `live` · `dl-de/by-2-0 (Datenlizenz Deutschland - Namensnennung - Version 2.0)`
  Cash results for German municipal government: gross revenue and gross expenditure of Gemeinden and Kreise, published at individual municipality resolution by the Laender statistical offices via IT.NRW.
- **[Rennes - Budgets primitifs et comptes administratifs](https://data.rennesmetropole.fr/api/explore/v2.1/catalog/datasets?where=search%28%22budget%22%29)** — ✅ `live` · `Open Database License (ODbL)`
  Ville de Rennes publishes its budget primitif (planned) and compte administratif (executed) as separate yearly datasets from 2008 onward, split into principal budget, annexes and grants to associations.
- **[SCB Rakenskapssammandrag - municipal costs and revenues by function](https://api.scb.se/OV0104/v1/doris/sv/ssd/OE/OE0107/OE0107B/KostnDR)** — ✅ `live` · `CC0-1.0`
  Costs and revenues for all 290 Swedish municipalities across 65 functional areas, 2011-2025, in thousands of SEK at current prices, via Statistics Sweden's PxWeb API. Lund is kommunkod 1281.
- **[Seoul Expenditure Operations - Projects and Budget (서울시 세출운용 사업 및 예산 정보)](https://data.seoul.go.kr/dataList/OA-13269/S/1/datasetView.do)** — ⛔ `deprecated` · `이용허락범위 제한 없음 (no restriction on scope of use)`
  Project-level Seoul metropolitan expenditure showing current available budget, amount spent and unexecuted balance side by side, classified by 분야/부문 (functional field and sector) and by department. Updated daily.
- **[SICONFI RREO - Relatorio Resumido da Execucao Orcamentaria (municipios)](https://www.tesourotransparente.gov.br/ckan/dataset/api-rreo-entes)** — ✅ `live` · `Open Data Commons Open Database License (ODbL)`
  Brazil's National Treasury bimonthly budget-execution report for every one of the 5,570 municipalities, as a JSON API keyed on the IBGE municipality code. Carries planned and executed revenue and expenditure-by-function in one schema.
- **[Somerville - Capital Investment Plan FY16-26](https://data.somervillema.gov/d/wz6k-gm5k)** — ⏳ `stale` · `Open Data Commons Open Database License (ODbL)` · _BOS_
  City of Somerville ten-year capital investment plan - infrastructure, building improvements, park redesigns and equipment - with per-project addresses, coordinates, funding source and year-by-year amounts.
- **[Sredstva mjesne samouprave Grada Zagreba](https://data.zagreb.hr/dataset/sredstva-mjesne-samouprave-2001-2023)** — ✅ `live` · `Otvorena dozvola (OD)`
  Funds allocated to Zagreb's sub-municipal self-government units (gradske cetvrti and mjesni odbori) for small communal works, 2001-2024, roughly EUR 1.094 billion in total. CSV and XLSX.
- **[Toulouse Metropole - Budgets primitifs et comptes administratifs](https://data.toulouse-metropole.fr/api/explore/v2.1/catalog/datasets?where=theme%3D%22Finance%22)** — ✅ `live` · `Licence Ouverte v2.0 (Etalab)`
  218 finance datasets on Toulouse Metropole's portal: budgets primitifs (planned) and comptes administratifs both alloue and realise (executed), for the city, the metropole and several member communes and their satellite budgets.

#### Candidates — verified, not yet reviewed by anyone in the network

- **[BEA GDP by County and Metropolitan Area (CAGDP)](https://apps.bea.gov/regional/downloadzip.htm)** — 🌱 `candidate` · `US public domain: BEA states its web information is in the public domain unless stated otherwise; a citation is requested.`
  The US Bureau of Economic Analysis's gross domestic product for every county, 2001 onwards, current and chained dollars, by industry. Keyless zip downloads; the API needs a UserID.
- **[Croatian Bureau of Statistics (DZS), Table 1, Zagreb](https://podaci.dzs.hr/2023/hr/58279)** — 🌱 `candidate` · `DZS permits copying, publication, distribution, communication and adaptation, including commercial and non-commercial reuse, with source attribution. Obveze korisnika: navođenje izvora podataka. https://dzs.gov.hr/pravo-na-pristup-informacijama/149`
  Croatian Bureau of Statistics (DZS), Table 1, Zagreb, the source Zagreb named for its figure on businesses by activity, at the finest activity code published, reading R6 of the Fab City Index.

### Community

- **[Fab Lab Activity Index (Boeing 2024)](https://link.springer.com/chapter/10.1007/978-3-658-44114-2_9)** — ✅ `live` · `CC-BY-4.0 (chapter, Open Access)` · _★_
  Per-lab activity baseline derived from the Fab Lab Census and fablabs.io registry. The first peer-reviewed quantitative index of distributed-production capacity at the community tier.
- **[Fab Lab Network Data — the labs.json archive](https://gitlab.fabcloud.org/fl-management/fablab-network-data)** — ✅ `live` · `No licence published — the repository has none, and the records are fablabs.io's, under its Terms of Use. See economic/community/fablabs-io.` · _★_ · 🔌 `pack:make` · 🛠 facility
  Forty-eight dated freezes of the fablabs.io lab directory, monthly since 2025, kept in a public Fab Foundation repository. The same records as the live endpoint, but pinnable: a dated file instead of a moving target.
- **[fablabs.io — Fab Lab Network directory](https://www.fablabs.io/)** — ✅ `live` · `NOT OPEN — no data licence published. Platform ToS §7.4 restricts mass harvesting, §7.5 restricts commercial use, §8.1 leaves copyright with each lab. See notes.` · _★_ · 🔌 `pack:make` · 🛠 facility
  The Fab Foundation's directory of fab labs: name, coordinates, activity status and a six-token capability vocabulary, self-entered by the labs themselves. The closest thing the network has to a census of where things can be made.
- **[HackerspaceWiki — List of ALL Hacker Spaces](https://wiki.hackerspaces.org/List_of_ALL_Hacker_Spaces)** — ✅ `live` · `not stated` · _★_ · 🛠 facility
  The hackerspace movement's own wiki: 2,601 space pages with structured coordinates, member counts, equipment and a status vocabulary that records closures as well as openings. Queryable through Semantic MediaWiki.
- **[Maps of Making](https://mapsofmaking.org/)** — ✅ `live` · `not stated` · _★_ · 🛠 facility
  A map of 3,193 workshops, fab labs and open workshops aggregated from the fab lab network, the German Verbund Offener Werkstaetten and the SpaceAPI Directory, served as one static GeoJSON. A v0.2 demo, and the records are harvested rather than contributed.
- **[OpenStreetMap (Overpass API)](https://www.openstreetmap.org/)** — ✅ `live` · `ODbL-1.0` · _★_ · 🔌 `pack:place`
  The collaborative world map: buildings, roads, land use, shops, workshops, amenities, with a free query API (Overpass). The densest open record of what a neighbourhood physically contains, edited by the people who live in it.
- **[Precious Plastic Community map](https://community.preciousplastic.com/map)** — ✅ `live` · `NOT OPEN — the Terms reserve database rights to Precious Plastic. The MIT licence covers the platform code only. See notes.` · _★_ · 🛠 facility
  The Precious Plastic movement's map of distributed plastic-recycling: 1,203 workspaces, collection points, community points and machine builders, plus 2,502 individual members, each a self-entered profile with coordinates.
- **[Repair Café International directory](https://www.repaircafe.org/en/visit/)** — 📋 `planned` · `not stated` · _★_ · 🛠 repair
  The International Repair Café Foundation's directory of 4,015 repair cafés: name and street address for each, worldwide. The only network-scale record of where a person can take a broken thing and be helped to fix it.
- **[SpaceAPI Directory](https://spaceapi.io/)** — ✅ `live` · `not stated` · _★_ · 🛠 facility
  A curated list of 251 hacker-, maker- and fab spaces that publish a SpaceAPI JSON endpoint. The Directory itself is a name-to-URL map; each space's own endpoint carries its location, contact details and whether it is open right now.

#### Candidates — verified, not yet reviewed by anyone in the network

- **[Overture Maps Places](https://docs.overturemaps.org/guides/places/)** — 🌱 `candidate` · `CDLA-Permissive-2.0 AND Apache-2.0 AND CC0-1.0, per source; see notes` · reviewed TD 2026-11 · _★_
  88 million points of interest worldwide (shops, workshops, repair, services), merged by the Overture Maps Foundation from Meta, Microsoft, Foursquare, BrightQuery, AllThePlaces and others. Monthly GeoParquet release.


## Governance

### Planet

- **[Global Data Barometer (2nd edition, 2024)](https://globaldatabarometer.org/open-data/)** — ✅ `live` · `CC-BY-4.0` · _★_
  Country-level assessment of data governance, capability and availability across eight thematic clusters including public procurement, public finance, land management and political integrity. Hosted by D4D.net and ILDA with IDRC funding.
- **[IATI Datastore API](https://docs.datastore.iatistandard.org/en/latest/api/)** — ✅ `live` · `Per-publisher — IATI publisher data is generally released openly but the licence is set by each publisher and was NOT verified here` · _★_
  Solr-backed query layer over all published IATI activity, transaction and budget data - the largest machine-readable register of aid and development finance flows, including climate-tagged spend, published by donors and implementers themselves.
- **[OONI — Open Observatory of Network Interference](https://ooni.org/)** — ✅ `live` · `CC-BY-NC-SA-4.0` · _★_
  Country-level measurement of internet censorship and traffic interference. Open data archive of probes from ~30k volunteers across 200+ countries. The empirical baseline for measuring state-level interference with the data substrate a federation runs on.
- **[Open Government Partnership — Open Data](https://www.opengovpartnership.org/open-data/)** — ✅ `live` · `CC-BY-4.0` · _★_
  OGP's commitment-level databases covering national and local action plans, with Independent Reporting Mechanism assessments of ambition, completion and early results. Run by the OGP Support Unit.
- **[Sustainable Development Report / SDG Index (SDSN)](https://dashboards.sdgindex.org/downloads)** — ✅ `live` · `Not stated on the downloads page — licensing questions directed to info@sdgindex.org; UNCONFIRMED` · _★_
  SDSN and Bertelsmann's annual index scoring 193 UN member states on all 17 SDGs, with per-indicator values, goal scores and trend arrows indicating whether a country is on track to meet each goal by 2030.

#### Candidates — verified, not yet reviewed by anyone in the network

- **[World Bank Worldwide Governance Indicators (WGI)](https://datacatalog.worldbank.org/search/dataset/0038026)** — 🌱 `candidate` · `CC-BY-4.0` · _★_
  Six governance dimensions — voice and accountability, political stability, government effectiveness, regulatory quality, rule of law, control of corruption — for over 200 economies, 1996 to 2024, with confidence intervals.

### Bioregion

- **[ChileCompra](https://www.chilecompra.cl/)** — ✅ `live` · `public domain` · _SCL_
  Chilean national public-procurement portal. All government procurement lifecycle: bases de licitacion, ofertas, adjudicaciones. Public REST API + bulk download.
- **[LKPP / SPSE — Indonesian National Procurement](https://www.lkpp.go.id/)** — ✅ `live` · `public (Indonesian government)` · _BLI_
  Indonesian Lembaga Kebijakan Pengadaan Barang/Jasa Pemerintah (LKPP) operates SPSE, the national e-procurement system. Public tender data for central government and most regional bodies including Bali province.
- **[Ramsar Sites Information Service (RSIS)](https://rsis.ramsar.org/)** — ✅ `live` · `Open access statement only — the Secretariat provides open access to promote conservation and wise use; no reuse terms, no SPDX identifier` · _★_
  Convention on Wetlands database of 2,000+ internationally important wetland sites across 160+ Contracting Parties, with wetland type, ecology, land use, threats, hydrological values and a Ramsar Information Sheet per site.
- **[TED — Tenders Electronic Daily](https://ted.europa.eu/)** — ✅ `live` · `CC-BY-4.0` · _BCN_
  Every public-tender notice published in the EU. Full procurement lifecycle: notice published, bid deadline, award, completion. Bulk download via Open Data Portal of the EU; daily updates.
- **[TFDD International Freshwater Treaties Database](https://transboundarywaters.ceoas.oregonstate.edu/international-freshwater-treaties-database)** — ⏳ `stale` · `None stated — OSU copyright applies; translations described as unofficial and for informational and academic purposes only` · _★_
  Over 800 international freshwater agreements from 1820 to 2021, coded by basin, signatory countries, date, topic, allocation measures, conflict- resolution mechanisms and non-water linkages. The canonical dataset for water-sharing agreements between jurisdictions.
- **[TFDD International River Basin Organization Database](https://transboundarywaters.ceoas.oregonstate.edu/international-river-basin-organization-database)** — ⏳ `stale` · `None stated — OSU copyright applies` · _★_
  Institutional-design data for more than 120 river basin organisations across more than 110 internationally shared watercourses, coded for membership, functional scope, legal foundation, financing, decision- making, data sharing, monitoring and dispute resolution.
- **[TFDD Transboundary Freshwater Spatial Database — 313 international river basins](https://transboundarywaters.ceoas.oregonstate.edu/spatial-datasets)** — ✅ `live` · `Not copyrighted; wide use encouraged with attribution to the Transboundary Freshwater Diplomacy Database, OSU CEOAS` · _★_
  Shapefiles of the world's 313 international river basins plus basin country units (basin by country intersections) with a codebook of biophysical, social and political attributes. Maintained by Oregon State University's Program in Water Conflict Management and Transformation.

### Region

- **[Bhutan NSDI Geospatial Catalogue (ArcGIS Portal API)](https://nsdi.systems.gov.bt/portal/sharing/rest/search?q=type%3A%22Feature%20Service%22&f=json&num=25)** — ✅ `live` · `Open (Geo-Information Policy 2018 §6.3.1 open tier: "Open data shall be openly and freely accessible")`
  The anonymous ArcGIS Enterprise catalogue API for Bhutan's National Spatial Data Infrastructure, returning 193 feature services with per-item licence category across 22 contributing agencies. The only machine-readable government data catalogue in Bhutan.
- **[Catalogo de Datos Abiertos del Estado de Nuevo Leon](http://catalogodatos.nl.gob.mx/dataset/)** — ✅ `live` · `Open Data Commons Attribution License (105 datasets) / Creative Commons Attribution (19)`
  Nuevo Leon's state open data catalogue, CKAN 2.10, 127 datasets published by named state secretariats and agencies, every one of them under an open licence. The region rung for Monterrey.
- **[Data.overheid.nl](https://data.overheid.nl/)** — ✅ `live` · `CC0-1.0`
  The Netherlands' national open data register, run by KOOP. CKAN-backed DCAT catalogue indexing datasets from ministries, provinces, water boards and municipalities, including ones with no portal of their own.
- **[Datos Argentina (datos.gob.ar)](https://datos.gob.ar/)** — ✅ `live` · `Los datos publicados acá son públicos y se pueden reutilizar libremente citando la fuente.`
  Argentina's national open data portal, running CKAN 2.11.5. Indexes roughly 1,285 datasets from about 45 national organisations, including the budget classifiers and the geographic normalisation service.
- **[Donnees Quebec](https://www.donneesquebec.ca/recherche/dataset)** — ✅ `live` · `CC-BY-4.0`
  Quebec's CKAN 2.11.3 provincial catalogue, federating state and municipal publishers - 1609 datasets with 1549 under CC BY 4.0. Its largest single publisher is a municipality, Ville de Montreal.
- **[e-Gov Data Portal (e-Govデータポータル), Japan national open data catalogue](https://data.e-gov.go.jp/data/api/3/action/package_list)** — ✅ `live` · `公共データ利用規約（第1.0版）PDL1.0 - explicitly CC BY 4.0 compatible`
  Japan's national CKAN open data catalogue, successor to data.go.jp, exposing roughly 2,800 government datasets through a working CKAN Action API under the Public Data License 1.0.
- **[ENTSO-E Transparency Platform](https://transparency.entsoe.eu/)** — ✅ `live` · `custom open (ENTSO-E terms; free for non-commercial)` · _BCN_
  European electricity grid data: generation by source, consumption, cross-border flows, balancing, day-ahead prices. Hourly resolution for all EU + UK + Norway + Switzerland.
- **[Find a Tender Service - OCDS API (UK)](https://www.find-tender.service.gov.uk/Developer/Documentation)** — ✅ `live` · `Open Government Licence v3.0`
  UK national procurement notice register under the Procurement Act 2023, from 24 February 2025, serving OCDS 1.1.5 JSON release and record packages. Also carries a payments transparency register.
- **[Generalitat de Catalunya — Dades Obertes](https://analisi.transparenciacatalunya.cat/)** — ✅ `live` · `Llicència oberta d'ús d'informació – Catalunya (reuse, redistribution and derived works; cite the source and the date of last update; do not alter or distort)` · _BCN_
  Catalan regional open data portal. Includes Estadistiques de residus municipals (per-capita waste, all 947 Catalan municipalities), Idescat IPC (consumer prices), Mercabarna figures, energy mix.
- **[Georef — Servicio de Normalización de Datos Geográficos (Argentina)](https://datosgobar.github.io/georef-ar-api/)** — ✅ `live` · `CC-BY-4.0`
  Argentina's official API for resolving and normalising administrative units — provincias, departamentos, municipios, localidades and addresses — to their national identifier codes. Run by Datos Argentina on IGN base data.
- **[Georgia State Procurement Agency OCDS feed](https://data.open-contracting.org/en/publication/24)** — ⛔ `deprecated` · `CC0-1.0`
  Open Contracting Data Standard release of Georgia's unified e-procurement system - 275,439 tender records across planning, tender, award and contract stages, CC0 licensed, but frozen at June 2019.
- **[Kanagawa Open Data Catalogue (神奈川県オープンデータカタログサイト)](https://catalog.opendata.pref.kanagawa.jp/dataset)** — ✅ `live` · `CC-BY-4.0 (763 datasets); CC-BY-NC (24 datasets)`
  Kanagawa Prefecture's CKAN open data catalogue and the regional data-sharing platform for the Kamakura administrative chain, holding 811 datasets of which 763 are CC-BY and 24 are CC-BY-NC.
- **[KONEPS Open Data Standard Service (나라장터 공공데이터개방표준서비스)](https://www.data.go.kr/data/15058815/openapi.do)** — ✅ `live` · `이용허락범위 제한 없음 (no restriction on scope of use)`
  Bid, award and contract records from KONEPS, Korea's national e-procurement system, structured to the Ministry of the Interior and Safety open-data standard. The spend-side counterpart to the Korean budget ladder.
- **[KONEPS Tender Notice Information Service (나라장터 입찰공고정보서비스)](https://www.data.go.kr/data/15129394/openapi.do)** — ✅ `live` · `이용허락범위 제한 없음 (no restriction on scope of use); 무료`
  Tender announcements across goods, services, construction and foreign procurement in Korea, with base amounts, licence restrictions and eligible-region information. Regional filtering is possible via 참가가능지역정보.
- **[Korea Administrative Standard Code - Legal Dong Code (행정표준코드 법정동코드)](https://www.data.go.kr/data/15077871/openapi.do)** — ✅ `live` · `이용허락범위 제한 없음 (no restriction on scope of use)`
  The authoritative Korean administrative code register, resolving the full chain from 시도 through 시군구 to 읍면동. The canonical join key for every other Korean dataset in the Fab City Index matrix.
- **[Korea Local Government Fiscal Disclosure Index (지방재정365 우리 지자체 재정공시)](https://www.data.go.kr/data/15138709/openapi.do)** — ✅ `live` · `이용허락범위 제한 없음 (no restriction on scope of use)`
  A machine-readable index of every Korean local authority's statutory fiscal disclosure, covering revenue, expenditure, local bonds, funds and investment projects. It harmonises where to look across municipalities rather than publishing the figures.
- **[MassGIS](https://www.mass.gov/orgs/massgis-bureau-of-geographic-information)** — ✅ `live` · `public` · _BOS_
  Massachusetts state geospatial data: parcels, buildings, transit network, hydrography, environmental constraints, election districts. Bulk download via state portal + ArcGIS REST services.
- **[Open Government Portal - Government of Canada](https://search.open.canada.ca/opendata/)** — ✅ `live` · `Open Government Licence - Canada`
  Canada's federal CKAN catalogue, uniformly licensed under the Open Government Licence - Canada, with a fully open API. Over 1200 budget-related datasets and the reference source for federal fiscal data.
- **[Portal otvorenih podataka Republike Hrvatske (data.gov.hr)](https://data.gov.hr/ckan/dataset)** — ✅ `live` · `Otvorena dozvola (OD)`
  Croatia's national open data portal, CKAN-based, run by Sredisnji drzavni ured za razvoj digitalnog drustva. 3,874 datasets from ministries, agencies, counties, towns and municipalities.
- **[Région Auvergne-Rhône-Alpes — données essentielles de la commande publique](https://www.data.gouv.fr/organizations/region-auvergne-rhone-alpes)** — ✅ `live` · `Licence Ouverte`
  Auvergne-Rhône-Alpes' statutory public-procurement award register, published continuously as one small JSON record per notified contract following the Etalab commande-publique schema.
- **[South African eTenders OCDS API](https://ocds-api.etenders.gov.za/)** — ✅ `live` · `CC-BY-4.0`
  National Treasury procurement releases for South African national and provincial government in Open Contracting Data Standard format, drawn from the eTender portal, BAS and the Central Supplier Database.
- **[Systeme electronique d'appel d'offres (SEAO) - Quebec](https://www.donneesquebec.ca/recherche/dataset/systeme-electronique-dappel-doffres-seao)** — ✅ `live` · `CC-BY-4.0`
  Quebec's public tender and awarded-contract register, covering government, health, education and municipal bodies. Weekly and monthly files, XML from 2009 and JSON from March 2021.
- **[TenderNed - Aankondigingen van overheidsopdrachten](https://data.overheid.nl/dataset/aankondigingen-van-overheidsopdrachten---tenderned)** — ✅ `live` · `CC0-1.0`
  Every Dutch public procurement notice - market consultations, contract notices, awards, modifications and early terminations - published by PIANOo via TenderNed, downloadable in bulk and available as feeds and a webservice.

#### Candidates — verified, not yet reviewed by anyone in the network

- **[geoBoundaries](https://www.geoboundaries.org)** — 🌱 `candidate` · `Per file: read boundaryLicense. gbOpen mostly CC-BY-4.0 with ODbL and CC-BY-SA files; gbHumanitarian CC-BY-3.0-IGO; gbAuthoritative non-commercial (excluded)` · _★_
  Administrative boundaries for every country, ADM0 to ADM5, as GeoJSON, TopoJSON and shapefile, from William & Mary's geoLab. Three release types: gbOpen, gbHumanitarian and gbAuthoritative.
- **[NC OneMap](https://www.nconemap.gov)** — 🌱 `candidate` · `NC OneMap terms: free and unrestricted use, no release agreement required or issued. No named licence; quoted in notes.`
  North Carolina's statewide geospatial data portal (ArcGIS Hub), run by the State's Center for Geographic Information and Analysis. 455 datasets from state agencies, counties and municipalities, under a free and unrestricted use policy.

### City

- **[Amsterdam Open Data / DataPunt API](https://data.amsterdam.nl/catalogus/)** — ✅ `live` · `CC0-1.0`
  Gemeente Amsterdam's data catalogue and its DataPunt REST API, which serves roughly 100 versioned dataset collections (BAG, trees, ecology, waste, gas-free zones) as JSON, plus WFS and MVT layers.
- **[Analyze Boston](https://data.boston.gov/dataset)** — ✅ `live` · `Open Data Commons Public Domain Dedication and License (PDDL)` · _BOS_ · 🔌 `core:ckan`
  City of Boston open data portal, CKAN-based. 235 datasets covering 311 service requests, budget and spending, building permits, employee earnings, food inspections, traffic and public safety.
- **[Bali Satu Data (provincial)](https://balisatudata.baliprov.go.id/search-data)** — ✅ `live` · `not stated` · _BLI_ · 🔌 `core:ckan`
  Provinsi Bali's Satu Data portal. Reachable and responding, but its search returns an empty state with no datasets listed by default, so its actual holdings could not be established.
- **[Barcelona - Perfil del contractant i relacio de contractistes](https://opendata-ajuntament.barcelona.cat/data/api/action/package_show?id=perfil-contractant)** — ✅ `live` · `CC-BY-4.0` · _BCN_
  Barcelona's public procurement register: tenders, bids, awards and contract formalisations from the last five years, updated daily, plus a contractors list with tax identifiers and amounts running back to 2012.
- **[Boston - Procurement and discretionary spending](https://data.boston.gov/dataset/city-of-boston-contract-award)** — ✅ `live` · `Open Data Commons Public Domain Dedication and License (PDDL)` · _BOS_
  City of Boston procurement transparency set: awarded contracts with equitable procurement reporting, a forward-looking buying plan, and departmental discretionary spending.
- **[Cambridge - Participatory budgeting](https://data.cambridgema.gov/d/54vd-wdqj)** — ✅ `live` · `Open Data Commons Public Domain Dedication and License (PDDL)` · _BOS_
  Resident-submitted ideas and final ballot projects from the City of Cambridge participatory budgeting cycles, published as open datasets on the city Socrata portal.
- **[Cambridge Open Data](https://data.cambridgema.gov/)** — ✅ `live` · `Open Data Commons Public Domain Dedication and License (PDDL)` · _BOS_
  City of Cambridge, Massachusetts open data portal on Socrata, carrying 447 datasets across budget, housing, energy disclosure, inspections and participatory budgeting, with a full SODA API and discovery catalogue.
- **[Dados Abertos Belo Horizonte](https://dados.pbh.gov.br/dataset)** — ✅ `live` · `Creative Commons Attribution (564 of 606); Open Data Commons ODbL (23 of 606)`
  Belo Horizonte's municipal open data portal, CKAN 2.10.5. 606 datasets across planning, finance, mobility, health, education and environment, with a working CKAN action API and real-time consolidated revenue and expenditure feeds.
- **[Dados Abertos Recife](http://dados.recife.pe.gov.br/dataset)** — ✅ `live` · `Open Data Commons Open Database License (ODbL)`
  Recife's municipal open data portal, CKAN 2.11.5. 222 datasets, every one of them under ODbL, weighted towards health, mobility and education, published by named municipal secretariats.
- **[Data Place Plymouth](https://plymouth.thedata.place/dataset)** — ✅ `live` · `Open Government Licence v3.0`
  Plymouth's CKAN open data portal - 174 datasets from 10 publishers including the city council, public health, a CCG, the police and Plymouth Marine Laboratory. 144 under OGL, the rest CC-BY and ODbL.
- **[data.gv.at - Stadt Linz](https://data.linz.gv.at/)** — ✅ `live` · `CC-BY-4.0`
  Linz publishes its open data as a publishing body on data.gv.at, Austria's national open government data portal, rather than on a portal of its own: 823 datasets covering mobility, statistics, planning, tourism and procurement.
- **[datos.gob.cl](https://datos.gob.cl/)** — ✅ `live` · `not stated` · _SCL_ · 🔌 `core:ckan`
  Chile's national open data portal, CKAN 2.10.4, publishing 3,211 datasets from 272 institutions including central government and many municipalities. Used as the Santiago pilot's open-data substrate.
- **[Donnees ouvertes - Ville de Montreal](https://donnees.montreal.ca/dataset)** — ✅ `live` · `CC-BY-4.0`
  Montreal's CKAN 2.11.5 open data catalogue - 404 datasets, 394 under CC BY 4.0 and 284 carrying a CSV. Hosts non-municipal publishers alongside the city. Catalogue breadth and licence openness are themselves governance indicators.
- **[Fab City pledged cities](https://gitlab.fabcloud.org/fl-management/fablab-network-data/-/blob/main/data/fabcity.xlsx)** — ✅ `live` · `No licence published — the repository carries none. The Foundation's own list, and the one source here it could license with a sentence.` · _★_ · 🛠 network
  The cities, regions and countries that have pledged to produce most of what they consume by 2054, with the year each one signed. The Fab City commitment as a list rather than a map on a website.
- **[Kolada v3 - Swedish municipal and regional KPI database](https://www.kolada.se/om-oss/api/)** — ✅ `live` · `Free of charge, no agreement required, commercial use permitted; attribution "Kalla, Kolada" required unless the data has been substantially processed`
  Sweden's municipal KPI database - roughly 6000 indicators across finance, schools, care, environment and governance for every kommun and region, with an open JSON API. Lund is municipality_id 1281.
- **[Odprti podatki Mestne obcine Ljubljana (ArcGIS Hub)](https://mol-ljubljana.hub.arcgis.com/)** — ✅ `live` · `CC-BY-4.0`
  Ljubljana's municipal open data portal on ArcGIS Hub - geospatial layers for roads, cycle paths, parking, sports, schools, health network and heritage, downloadable as CSV, GeoJSON and KML.
- **[Offene Daten Wuppertal](https://offenedaten-wuppertal.de/)** — ✅ `live` · `CC-BY-4.0`
  Wuppertal's municipal open data portal, run on DKAN and hosted for the city by Stadt Koeln. Around 290 datasets across geodata, population, budget, mobility, environment and elections for the largest city of the Bergisches Staedtedreieck.
- **[ONS Open Geography Portal - ArcGIS REST services](https://services1.arcgis.com/ESMARspQHYMw9BZ9/arcgis/rest/services)** — ✅ `live` · `Open Government Licence v3.0`
  Queryable ArcGIS FeatureServers for UK statistical geography, serving vintaged GSS codes and boundaries from output area to country. Around 600 vintage-suffixed services, no key, no authentication.
- **[Open Data BCN](https://opendata-ajuntament.barcelona.cat/data/api/action/package_search)** — ✅ `live` · `CC-BY-4.0` · _BCN_ · 🔌 `core:ckan`
  Barcelona municipal open data portal, CKAN-based. 555 datasets covering mobility, environment, demographics, economy, governance and urban fabric, entirely under CC-BY-4.0.
- **[Open Data Paris](https://opendata.paris.fr/api/explore/v2.1/catalog/datasets)** — ✅ `live` · `Open Database License (ODbL)`
  The City of Paris open-data portal (OpenDataSoft), 476 datasets across eight themes, every one of them under an open licence. Carries the city's budgets, procurement, workforce, environment and mobility data.
- **[Open Data Rennes Metropole](https://data.rennesmetropole.fr/api/explore/v2.1/catalog/datasets)** — ✅ `live` · `Open Database License (ODbL)`
  Rennes and Rennes Metropole's open-data portal (OpenDataSoft), roughly 600 datasets, ODbL-dominant. One of the oldest French municipal open-data programmes and the source of the city's 2008-onward open budget series.
- **[Open Data Toulouse Metropole](https://data.toulouse-metropole.fr/api/explore/v2.1/catalog/datasets)** — ✅ `live` · `Licence Ouverte v2.0 (Etalab)`
  Toulouse Metropole's open-data portal (OpenDataSoft), 835 datasets and entirely openly licensed. The largest municipal catalogue found in the French wave, with a 218-dataset finance theme and a dedicated circular-economy theme.
- **[open.bydata - Stadt Augsburg](https://augsburg.bydata.de/)** — ✅ `live` · `Declared per distribution in DCAT-AP.de; sampled distribution is CC0-1.0`
  Augsburg's open data, published as two sub-catalogues of open.bydata, the Bavarian state open data portal: the city catalogue and the city statistics office catalogue, together the largest municipal holding on that portal.
- **[Paris - Marches publics (procurement register)](https://opendata.paris.fr/api/explore/v2.1/catalog/datasets?where=search%28%22marches%22%29)** — ✅ `live` · `Open Database License (ODbL)`
  Register of public contracts awarded by the Paris collectivite, plus the separate register for CASVP, the city's social-action agency. Published as open data on the city's own portal.
- **[Plymouth City Council spend over 500 pounds (2015 archive)](https://www.data.gov.uk/dataset/9e9b0128-9095-4bde-b24b-d04e60789016/plymouth-spend-over-f500-2015)** — ⛔ `deprecated` · `Open Government Licence v3.0`
  Transaction-level council payments above 500 pounds for four months of 2015, as CSV. Statutory transparency data, but the open-data publication stopped in 2015 while the council kept publishing elsewhere.
- **[Portal otvorenih podataka Grada Zagreba](https://data.zagreb.hr/dataset)** — ✅ `live` · `Otvorena dozvola (OD)`
  City of Zagreb open data portal, CKAN-based. 199 datasets covering city budget, local self-government funding, transport, utilities, kindergartens, air quality geodata and council composition.
- **[Portal Satu Data Denpasar](https://satudata.denpasarkota.go.id/dataset)** — ✅ `live` · `Lainnya (Domain Publik)` · _BLI_
  Kota Denpasar's municipal open data portal, CKAN 2.8.3, roughly 1,028 datasets across departmental organisations, published almost entirely under a public-domain licence.
- **[Seoul Participatory Budget - Project Execution (서울시 시민참여예산사업 예산집행 정보)](https://data.seoul.go.kr/dataList/OA-15413/S/1/datasetView.do)** — ⛔ `deprecated` · `이용허락범위 제한 없음 (no restriction on scope of use)`
  Links each citizen-proposed Seoul project to its allocated amount, its actual expenditure and its execution date, with plan documents and result reports attached. Covers proposal through allocation to spend in one table.
- **[Somerville - Participatory budgeting](https://data.somervillema.gov/d/brrj-v9a4)** — ✅ `live` · `Open Data Commons Open Database License (ODbL)` · _BOS_
  Full record of the City of Somerville participatory budgeting cycle: resident-submitted ideas with coordinates, voting results, and voter and submitter demographics.
- **[Somerville Open Data](https://data.somervillema.gov/)** — ✅ `live` · `Open Data Commons Open Database License (ODbL)` · _BOS_
  City of Somerville, Massachusetts open data portal on Socrata: a small, 52-dataset catalogue licensed ODbL, notable for participatory budgeting and the long-running municipal wellbeing survey.
- **[Statistics Finland Classification API](https://data.stat.fi/api/classifications/v2/)** — ✅ `live` · `CC-BY-4.0`
  Authoritative register of Finnish administrative codes as a REST API, versioned by year - kuntanumero (municipality), maakunta (region) and their correspondence tables. Returns per-code items as JSON.
- **[Transparenzportal Hamburg](https://suche.transparenz.hamburg.de/)** — ✅ `live` · `Datenlizenz Deutschland - Namensnennung - 2.0 (dl-de/by-2-0), declared per record`
  The Free and Hanseatic City of Hamburg's transparency portal: a CKAN catalogue that publishes datasets and, unusually, the administrative documents the Hamburgisches Transparenzgesetz compels the city and its bodies to disclose.

<!-- END GENERATED -->

---

## Distributed-production network

Sources specific to the fab-lab + maker network. Not in the four-pillar taxonomy because they describe the *infrastructure* doing the measuring rather than the phenomena being measured. Listed here for completeness.

- **[fablabs.io](https://www.fablabs.io/)** — registry of ~2,700 Fab Labs globally. Wired in PLANETAI.
- **[Wikifactory](https://wikifactory.com/)** — open hardware project repository.
- **[Precious Plastic Community Map](https://community.preciousplastic.com/map)** — distributed plastic-recycling workshops.
- **[Internet of Production Alliance — OKH/OKW](https://www.internetofproduction.org/)** — Open Know-How + Open Know-Where standards.
- **[OSHWA — Open Source Hardware Association](https://certification.oshwa.org/)** — certified open hardware registry.

---

## Contributing

We welcome contributions from anyone in the Fab City network — fab-lab managers, partner-city open-data leads, researchers, and anyone deploying instruments at any scale.

See [CONTRIBUTING.md](CONTRIBUTING.md) for the workflow. Short version: each entry is a YAML file. Validation runs in CI. The README is regenerated from the YAML by `scripts/build_readme.py`.

If you spot a stale entry, broken link, or licensing change, open an issue. Honest curation matters more than completeness.

To read a source for your place without touching YAML, see [REVIEWING.md](REVIEWING.md): a review is a form, and a workflow turns it into the pull request. Working with an AI agent? Point it at [AGENTS.md](AGENTS.md) or [llms.txt](llms.txt); `CONTRIBUTING.md` and `REVIEWING.md` each carry a brief written for one. You stay the contributor, and the agent is named in `assisted_by`.

## License

The curation work in this repository — entries, taxonomy, README — is licensed under [CC-BY-4.0](LICENSE). The build scripts in `scripts/` are MIT.

The datasets *linked from* this list are governed by their own respective licenses; see each entry's `license` field.

## Acknowledgements

This list is built on the shoulders of [`awesome-public-datasets`](https://github.com/awesomedata/awesome-public-datasets), the Fab City network's ten-plus years of metric-infrastructure work (Fab City Index 2018, 2024; Fab City Full Stack 2024; PLANETAI 2026), and the open-data communities of Barcelona, Boston, Santiago de Chile, and Bali. The Full Stack Metrics Framework [Vivanco 2024] underpins the taxonomy.

Maintained by [Fab City Foundation](https://fab.city/) and program contributors.
