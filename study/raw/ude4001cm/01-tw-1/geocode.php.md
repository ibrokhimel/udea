---
source_file: "UDE4001CM Software Design/01 TW 1/geocode.php"
module: "UDE4001CM Software Design"
week: "01 TW 1"
type: php
info: "text"
sha256: 294b3df5aacf7815272b647ac4ef64402395ee4eb9635fa81ba0ddcf69dc5305
---

# geocode.php

```php
<?php

header("Content-Type: application/json; charset=utf-8");

/*
 * PUT YOUR GEOAPIFY API KEY HERE
 */

$apiKey = "YOUR_GEOAPIFY_API_KEY";

/*
 * Read JSON sent by JavaScript.
 */

$input =
    json_decode(
        file_get_contents("php://input"),
        true
    );

$address =
    trim(
        $input["address"] ?? ""
    );

if ($address === "") {

    http_response_code(400);

    echo json_encode([
        "error" => "Address is required."
    ]);

    exit;
}

/*
 * Build Geoapify Geocoding URL.
 */

$url =
    "https://api.geoapify.com/v1/geocode/search" .
    "?text=" . rawurlencode($address) .
    "&limit=1" .
    "&apiKey=" . rawurlencode($apiKey);

/*
 * Send HTTP request to Geoapify.
 */

$ch = curl_init($url);

curl_setopt_array(
    $ch,
    [
        CURLOPT_RETURNTRANSFER => true,
        CURLOPT_TIMEOUT => 15
    ]
);

$response =
    curl_exec($ch);

$httpCode =
    curl_getinfo(
        $ch,
        CURLINFO_HTTP_CODE
    );

$curlError =
    curl_error($ch);

curl_close($ch);

/*
 * Handle cURL errors.
 */

if ($response === false) {

    http_response_code(500);

    echo json_encode([
        "error" => $curlError
    ]);

    exit;
}

/*
 * Convert JSON response into PHP array.
 */

$data =
    json_decode(
        $response,
        true
    );

/*
 * Handle Geoapify errors.
 */

if ($httpCode < 200 || $httpCode >= 300) {

    http_response_code($httpCode);

    echo json_encode([
        "error" =>
            $data["message"] ??
            "Geoapify geocoding error."
    ]);

    exit;
}

/*
 * Check whether a location was found.
 */

if (
    empty($data["features"])
) {

    http_response_code(404);

    echo json_encode([
        "error" =>
            "Location was not found."
    ]);

    exit;
}

/*
 * Extract coordinates.
 */

$properties =
    $data["features"][0]["properties"];

echo json_encode([

    "lat" =>
        $properties["lat"],

    "lon" =>
        $properties["lon"],

    "formatted" =>
        $properties["formatted"] ?? ""

]);

?>

```