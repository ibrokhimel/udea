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


$query =
    trim(
        $input["query"] ?? ""
    );


$latitude =
    floatval(
        $input["lat"] ?? 0
    );


$longitude =
    floatval(
        $input["lon"] ?? 0
    );


$radius =
    floatval(
        $input["radius"] ?? 5000
    );


if ($query === "") {

    http_response_code(400);

    echo json_encode([
        "error" =>
            "Organization type is required."
    ]);

    exit;
}


/*
 * Limit radius to 50 km.
 */

$radius =
    min(
        max($radius, 100),
        50000
    );


/*
 * Build Geoapify Places API URL.
 *
 * The user's search term becomes the
 * Geoapify category.
 */

$url =
    "https://api.geoapify.com/v2/places" .

    "?categories=" .
    rawurlencode($query) .

    "&filter=circle:" .
    $longitude .
    "," .
    $latitude .
    "," .
    $radius .

    "&limit=20" .

    "&bias=proximity:" .
    $longitude .
    "," .
    $latitude .

    "&apiKey=" .
    rawurlencode($apiKey);


/*
 * Send request to Geoapify.
 */

$ch =
    curl_init($url);


curl_setopt_array(
    $ch,
    [
        CURLOPT_RETURNTRANSFER => true,
        CURLOPT_TIMEOUT => 20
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
 * Decode JSON.
 */

$data =
    json_decode(
        $response,
        true
    );


/*
 * Handle API errors.
 */

if (
    $httpCode < 200 ||
    $httpCode >= 300
) {

    http_response_code($httpCode);

    echo json_encode([
        "error" =>
            $data["message"] ??
            "Geoapify Places API error."
    ]);

    exit;
}


/*
 * Return Geoapify's JSON response
 * directly to JavaScript.
 */

echo json_encode($data);

?>
