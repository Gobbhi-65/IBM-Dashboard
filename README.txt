INDIAN AIR QUALITY ANALYSIS - SUBMISSION PACKAGE

Project title
Air Quality Trends Across Indian Cities: A Pandas and IBM Cognos Analysis

Contents
1. data/raw/city_day.csv
   Original city-level daily dataset downloaded from Kaggle.

2. data/processed/india_air_quality_cleaned.csv
   Cleaned dataset uploaded to IBM Cognos.

3. data/processed/india_air_quality_pollutants_long.csv
   Long-format pollutant table for pollutant comparison visuals.

4. scripts/clean_india_air_quality.py
   Pandas cleaning and feature-engineering script.

5. presentation/indian_air_quality_cognos_presentation.pdf
   Six-slide presentation PDF.

6. dashboard/dashboard_screenshot.png
   Screenshot of the IBM Cognos dashboard.

7. dashboard/dashboard_link.txt
   Direct link to the IBM Cognos dashboard.

Cleaning summary
- Removed duplicate records.
- Converted Date and numerical pollutant/AQI fields to correct data types.
- Removed records with missing City, Date, or AQI.
- Added Year, Month, Quarter, Season, and AQI_Category fields.
- Retained raw AQI values above 500 and labelled them Severe.

Dataset summary
- 29,531 raw records
- 24,850 cleaned city-day records
- 26 Indian cities
- Date range: 2015-01-01 to 2020-07-01

Dashboard link
https://ap2.ca.analytics.ibm.com/bi/?perspective=dashboard&pathRef=.my_folders%2FNew%2Bdashboard&action=view&mode=dashboard&subView=model000001a203d99954_00000006&nav_filter=true
