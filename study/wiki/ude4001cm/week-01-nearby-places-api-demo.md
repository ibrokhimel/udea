---
title: "Week 1: Module intro and the Nearby Places Finder API demo"
module: ude4001cm
week: 1
type: week
sources:
  - raw/ude4001cm/01-tw-1/index.html.md
  - raw/ude4001cm/01-tw-1/search.php.md
  - raw/ude4001cm/01-tw-1/geocode.php.md
  - raw/ude4001cm/01-tw-1/ude4001cm-software-design.pdf.md
---

# Week 1: Module intro + "Nearby Places Finder" web demo

## What was posted
1. The **module descriptor** (aims, outcomes, content, assessment). It is the same document as the Module info file; summarised in [ude4001cm/overview](overview.md). (raw/ude4001cm/01-tw-1/ude4001cm-software-design.pdf.md)
2. A small working web application of three files: `index.html`, `search.php`, `geocode.php`. Its subtitle reads **"PHP + JavaScript + Geoapify Places API + OpenStreetMap"**. (raw/ude4001cm/01-tw-1/index.html.md)

No slides were posted, so the purpose of the demo is not stated in words. It fits the descriptor topic **"Out of process communication: use of existing APIs to add functionality"** (raw/ude4001cm/01-tw-1/ude4001cm-software-design.pdf.md). That link is an interpretation, not stated in the files.

## What the app does (user's view)
- Page title: **Nearby Places Finder**.
- Two inputs: **Organization type** (default `restaurant`, placeholder "restaurant, pharmacy, bar...") and **Location** (default `Tashkent, Uzbekistan`).
- A **Find Nearby** button.
- An interactive map (centred at first on lat 41.3111, lon 69.2797, which is Tashkent, zoom 13) with a "Search location" marker.
- You can also **click the map** to move the search marker; the status line then says "Location selected on map. Click Find Nearby."
- After searching, up to 20 places appear as **markers on the map** and as a **numbered list** with name, address and distance in km ("Found N result(s), ordered by distance."). Clicking a list item zooms the map (zoom 17) to that place and opens its popup.

(raw/ude4001cm/01-tw-1/index.html.md)

## Key concepts first
- **API (Application Programming Interface):** a service another program can call to get data or functionality. Here: Geoapify's Geocoding API and Places API.
- **Geocoding:** turning a text address ("Tashkent, Uzbekistan") into coordinates (latitude/longitude).
- **Front end vs back end:** `index.html` runs in the browser (HTML, CSS, JavaScript); the `.php` files run on the web server.
- **JSON:** the text data format used for every message in this app.
- **fetch / async-await:** the JavaScript way to send an HTTP request and wait for the reply without freezing the page.
- **cURL (in PHP):** a library PHP uses to make HTTP requests to other servers.
- **Proxy pattern in practice:** the browser never talks to Geoapify directly. It talks to *our* PHP files, which add the secret API key and forward the request. This keeps the key off the user's browser. (The key is hard-coded inside both PHP files, marked "PUT YOUR GEOAPIFY API KEY HERE".) (raw/ude4001cm/01-tw-1/search.php.md; raw/ude4001cm/01-tw-1/geocode.php.md)

## How it works: the full data flow
```
User clicks "Find Nearby"
  -> JS searchPlaces()
     STEP 1: POST {address} to geocode.php
        geocode.php -> GET api.geoapify.com/v1/geocode/search?text=...&limit=1&apiKey=...
        <- returns {lat, lon, formatted}
     JS moves map + marker to (lat, lon)
     STEP 2: POST {query, lat, lon, radius: 5000} to search.php
        search.php -> GET api.geoapify.com/v2/places?categories=...&filter=circle:lon,lat,radius&limit=20&bias=proximity:lon,lat&apiKey=...
        <- returns Geoapify's GeoJSON unchanged
     JS clears old markers, draws new markers + result list
```
(raw/ude4001cm/01-tw-1/index.html.md)

### index.html (front end)
- **Libraries:** Leaflet 1.9.4 (map library, CSS + JS from unpkg) with **OpenStreetMap tiles** (`https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png`, maxZoom 19, attribution "© OpenStreetMap contributors").
- **CSS:** a card-style layout; `.controls` is a 3-column CSS grid that becomes 1 column under 700 px width (responsive design via `@media`).
- **State variables:** `map`, `markers` (array of place markers), `selectedLocation` (lat/lon), `selectedMarker`.
- **`searchPlaces()`** (async):
  1. Reads and trims both inputs; if either is empty shows "Please enter both organization type and location." and stops (input validation).
  2. Status "Finding location..."; POSTs JSON `{address}` to `geocode.php`.
  3. If the response is not OK or has `error`, throws an Error ("Location could not be found." by default).
  4. Saves the coordinates, moves the map (zoom 14) and marker.
  5. Status "Searching nearby places..."; POSTs `{query, lat, lon, radius: 5000}` to `search.php` (radius 5000 m = 5 km).
  6. Removes old markers, clears the list. If `data.features` is empty: "No matching places were found."
  7. For each feature: reads `properties` (name, lat, lon, distance, address_line2/formatted), adds a marker with a popup, builds a `div.place` with "index. name", address and `(distance/1000).toFixed(2) km away`, and an `onclick` that zooms to the place.
  8. Any error is caught: logged to the console and shown as "Error: <message>".
- **`escapeHtml(value)`:** replaces `& < > " '` with HTML entities before inserting API text into the page. Comment: "Prevent HTML injection when displaying API data." This is a **security** measure against cross-site scripting (XSS).

(raw/ude4001cm/01-tw-1/index.html.md)

### geocode.php (address -> coordinates)
1. Sets the response header `Content-Type: application/json; charset=utf-8`.
2. Reads the raw JSON body from `php://input` and decodes it; takes `address` (trimmed, default "").
3. If empty -> HTTP **400** + `{"error": "Address is required."}`.
4. Builds the URL `https://api.geoapify.com/v1/geocode/search?text=<address>&limit=1&apiKey=<key>`, using `rawurlencode` to make values URL-safe.
5. Sends it with cURL (`CURLOPT_RETURNTRANSFER` true, timeout 15 s); records the HTTP code and any cURL error.
6. Error handling:
   - cURL failed -> HTTP **500** + the cURL error.
   - Geoapify returned a non-2xx code -> same code + Geoapify's `message` or "Geoapify geocoding error.".
   - No `features` -> HTTP **404** + "Location was not found.".
7. Success: returns only `{lat, lon, formatted}` from the first feature's `properties`.

(raw/ude4001cm/01-tw-1/geocode.php.md)

### search.php (coordinates + category -> nearby places)
1. JSON header; reads `query` (string), `lat`, `lon` (floats, default 0), `radius` (float, default 5000).
2. Empty query -> HTTP **400** + "Organization type is required.".
3. **Clamps** the radius between 100 m and 50,000 m (comment: "Limit radius to 50 km").
4. Builds `https://api.geoapify.com/v2/places` with:
   - `categories=<query>`: the user's text is used directly as the Geoapify **category**;
   - `filter=circle:<lon>,<lat>,<radius>`: only places inside that circle (note the order is **lon, lat**);
   - `limit=20`;
   - `bias=proximity:<lon>,<lat>`: rank nearer places first;
   - `apiKey=<key>`.
5. cURL with a 20 s timeout; same 500 / non-2xx error handling ("Geoapify Places API error.").
6. Success: echoes Geoapify's whole JSON response back to JavaScript unchanged.

(raw/ude4001cm/01-tw-1/search.php.md)

## Software-design lessons visible in the code
- **Separation of concerns:** UI in HTML/JS, API calls in PHP, data from external services.
- **Validation at boundaries:** both the JS and the PHP check for empty input.
- **Meaningful HTTP status codes:** 400 bad request, 404 not found, 500 server error, or the upstream code.
- **Defensive defaults:** `?? ""`, `?? 0`, `|| "Unnamed place"`, `|| "Address unavailable"`.
- **Security:** API key kept server-side; HTML escaping of API data.

(raw/ude4001cm/01-tw-1/index.html.md; raw/ude4001cm/01-tw-1/search.php.md; raw/ude4001cm/01-tw-1/geocode.php.md)

## Exercises in this week
No written task sheet was posted. The implied activity is to run and understand the three-file demo (it needs a PHP server with cURL and a Geoapify API key). (raw/ude4001cm/01-tw-1/)

## Likely exam/quiz points
- What "out-of-process communication / using existing APIs" means, with this app as an example.
- Geocoding = address -> latitude/longitude; done by `geocode.php`.
- Two-step flow: geocode first, then places search.
- Why PHP sits between the browser and Geoapify (hides the API key; acts as a proxy).
- Geoapify Places parameters: `categories`, `filter=circle:lon,lat,radius`, `limit=20`, `bias=proximity`.
- Radius default 5000 m, clamped to 100–50,000 m.
- Status codes used: 400, 404, 500.
- `escapeHtml` prevents HTML/script injection.
- Leaflet draws the map; OpenStreetMap provides the tiles.
