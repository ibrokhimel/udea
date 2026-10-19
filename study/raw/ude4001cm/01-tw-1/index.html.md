---
source_file: "UDE4001CM Software Design/01 TW 1/index.html"
module: "UDE4001CM Software Design"
week: "01 TW 1"
type: html
info: "text"
sha256: bca82a429219a70a69d5d52acdf1c55fff6b19904d3c5461050c59edacfa492e
---

# index.html

```html
<!DOCTYPE html>

<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Nearby Places Finder</title>

```
<!-- Leaflet map library -->
<link rel="stylesheet"
      href="https://unpkg.com/leaflet@1.9.4/dist/leaflet.css">

<style>
    body {
        font-family: Arial, sans-serif;
        margin: 0;
        background: #f4f6f8;
        color: #202124;
    }

    .container {
        max-width: 1100px;
        margin: 30px auto;
        padding: 0 20px;
    }

    h1 {
        margin-bottom: 5px;
    }

    .subtitle {
        color: #666;
    }

    .controls {
        background: white;
        padding: 20px;
        border-radius: 12px;
        display: grid;
        grid-template-columns: 1fr 1fr auto;
        gap: 15px;
    }

    label {
        display: block;
        font-weight: bold;
        margin-bottom: 6px;
    }

    input, button {
        width: 100%;
        box-sizing: border-box;
        padding: 11px;
        border-radius: 7px;
        font-size: 15px;
    }

    input {
        border: 1px solid #ccc;
    }

    button {
        border: none;
        background: #16803c;
        color: white;
        cursor: pointer;
        font-weight: bold;
    }

    button:hover {
        background: #11642f;
    }

    #map {
        height: 430px;
        margin: 20px 0;
        border-radius: 12px;
    }

    .place {
        background: white;
        padding: 15px;
        margin: 10px 0;
        border-radius: 9px;
        cursor: pointer;
        box-shadow: 0 1px 4px #0001;
    }

    .place:hover {
        box-shadow: 0 3px 9px #0002;
    }

    .place h3 {
        margin: 0 0 6px;
    }

    .address {
        color: #666;
    }

    .distance {
        margin-top: 7px;
        font-weight: bold;
    }

    @media (max-width: 700px) {
        .controls {
            grid-template-columns: 1fr;
        }
    }
</style>
```

</head>

<body>

<div class="container">

```
<h1>Nearby Places Finder</h1>

<p class="subtitle">
    PHP + JavaScript + Geoapify Places API + OpenStreetMap
</p>

<div class="controls">

    <div>
        <label for="query">Organization type</label>

        <input
            id="query"
            value="restaurant"
            placeholder="restaurant, pharmacy, bar..."
        >
    </div>

    <div>
        <label for="location">Location</label>

        <input
            id="location"
            value="Tashkent, Uzbekistan"
            placeholder="city or address"
        >
    </div>

    <div>
        <button onclick="searchPlaces()">
            Find Nearby
        </button>
    </div>

</div>

<div id="map"></div>

<p id="status">
    Enter an organization type and location, then click Find Nearby.
</p>

<div id="results"></div>
```

</div>

<!-- Leaflet JavaScript -->

<script src="https://unpkg.com/leaflet@1.9.4/dist/leaflet.js"></script>

<script>

let map;
let markers = [];

let selectedLocation = {
    lat: 41.3111,
    lon: 69.2797
};

/* Create map */

map = L.map("map").setView(
    [selectedLocation.lat, selectedLocation.lon],
    13
);

/* OpenStreetMap tiles */

L.tileLayer(
    "https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png",
    {
        maxZoom: 19,
        attribution: "&copy; OpenStreetMap contributors"
    }
).addTo(map);

/* Marker showing search location */

let selectedMarker = L.marker([
    selectedLocation.lat,
    selectedLocation.lon
])
.addTo(map)
.bindPopup("Search location");

/* Allow user to select location by clicking map */

map.on("click", function(event) {

    selectedLocation = {
        lat: event.latlng.lat,
        lon: event.latlng.lng
    };

    selectedMarker.setLatLng(event.latlng);

    document.getElementById("status").textContent =
        "Location selected on map. Click Find Nearby.";

});

/* Main search function */

async function searchPlaces() {

    const query =
        document.getElementById("query").value.trim();

    const address =
        document.getElementById("location").value.trim();

    const status =
        document.getElementById("status");

    const results =
        document.getElementById("results");

    if (!query || !address) {

        status.textContent =
            "Please enter both organization type and location.";

        return;
    }

    status.textContent =
        "Finding location...";

    results.innerHTML = "";

    try {

        /*
         * STEP 1
         * Convert address into latitude/longitude.
         */

        const geocodeResponse = await fetch(
            "geocode.php",
            {
                method: "POST",

                headers: {
                    "Content-Type": "application/json"
                },

                body: JSON.stringify({
                    address: address
                })
            }
        );

        const location =
            await geocodeResponse.json();

        if (!geocodeResponse.ok || location.error) {

            throw new Error(
                location.error ||
                "Location could not be found."
            );

        }

        selectedLocation = {
            lat: location.lat,
            lon: location.lon
        };

        map.setView(
            [
                selectedLocation.lat,
                selectedLocation.lon
            ],
            14
        );

        selectedMarker.setLatLng([
            selectedLocation.lat,
            selectedLocation.lon
        ]);

        /*
         * STEP 2
         * Ask our PHP backend for nearby places.
         */

        status.textContent =
            "Searching nearby places...";

        const placesResponse = await fetch(
            "search.php",
            {
                method: "POST",

                headers: {
                    "Content-Type": "application/json"
                },

                body: JSON.stringify({

                    query: query,

                    lat: selectedLocation.lat,

                    lon: selectedLocation.lon,

                    radius: 5000

                })
            }
        );

        const data =
            await placesResponse.json();

        if (!placesResponse.ok || data.error) {

            throw new Error(
                data.error ||
                "Places API request failed."
            );

        }

        /*
         * Remove old markers.
         */

        markers.forEach(function(marker) {
            marker.remove();
        });

        markers = [];

        results.innerHTML = "";

        if (!data.features ||
            data.features.length === 0) {

            status.textContent =
                "No matching places were found.";

            return;
        }

        status.textContent =
            "Found " +
            data.features.length +
            " result(s), ordered by distance.";

        /*
         * Display places.
         */

        data.features.forEach(function(feature, index) {

            const place =
                feature.properties;

            const latitude =
                place.lat;

            const longitude =
                place.lon;

            const distance =
                place.distance || 0;

            /*
             * Add marker.
             */

            const marker =
                L.marker([
                    latitude,
                    longitude
                ])
                .addTo(map);

            marker.bindPopup(
                "<b>" +
                escapeHtml(
                    place.name ||
                    "Unnamed place"
                ) +
                "</b><br>" +
                escapeHtml(
                    place.address_line2 ||
                    place.formatted ||
                    ""
                )
            );

            markers.push(marker);

            /*
             * Create result list item.
             */

            const div =
                document.createElement("div");

            div.className =
                "place";

            div.innerHTML =

                "<h3>" +

                (index + 1) +

                ". " +

                escapeHtml(
                    place.name ||
                    "Unnamed place"
                ) +

                "</h3>" +

                "<div class='address'>" +

                escapeHtml(
                    place.address_line2 ||
                    place.formatted ||
                    "Address unavailable"
                ) +

                "</div>" +

                "<div class='distance'>" +

                (distance / 1000).toFixed(2) +

                " km away" +

                "</div>";

            /*
             * Clicking the list item
             * moves the map to the place.
             */

            div.onclick = function() {

                map.setView(
                    [latitude, longitude],
                    17
                );

                marker.openPopup();

            };

            results.appendChild(div);

        });

    }
    catch (error) {

        console.error(error);

        status.textContent =
            "Error: " +
            error.message;

    }

}

/*
 * Prevent HTML injection when displaying
 * API data.
 */

function escapeHtml(value) {

    return String(value).replace(
        /[&<>"']/g,

        function(character) {

            return {
                "&": "&amp;",
                "<": "&lt;",
                ">": "&gt;",
                '"': "&quot;",
                "'": "&#039;"
            }[character];

        }
    );

}

</script>

</body>
</html>

```