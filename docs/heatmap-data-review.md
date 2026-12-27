# Heatmap data review

Use this checklist when reviewing activity data before it is shown in a heatmap. It helps catch date, grouping, and privacy problems before readers draw conclusions from the colours.

## Check the source data

- Confirm the date range and time zone used for every activity record.
- Look for duplicate records, missing days, and values outside the expected range.
- Check whether activity from different accounts or devices should be combined.
- Remove private details that are not needed to build the heatmap.

## Check the display

1. Compare a few known days with the source data.
2. Confirm that empty days are shown differently from days with no recorded activity.
3. Check that the colour scale has a clear legend and does not hide small changes.
4. Test the layout on a narrow screen so labels remain readable.
5. Confirm that tooltips or labels give exact values where precision matters.

## Interpret with care

A darker cell shows more recorded activity, not necessarily better work or higher quality. Note holidays, outages, imports, and changes in tracking when explaining unusual patterns.

## Reporting a problem

Include the date range, time zone, expected value for one affected day, the value shown, and a screenshot with private details removed.
