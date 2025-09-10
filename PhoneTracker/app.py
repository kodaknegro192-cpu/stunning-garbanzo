<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <title>IP Tracker Server-Based</title>
    <link rel="stylesheet" href="https://unpkg.com/leaflet@1.9.4/dist/leaflet.css"/>
    <style>
        #map { height: 600px; width: 80%; margin: 20px auto; border: 2px solid #333; }
        h1 { text-align: center; }
    </style>
</head>
<body>

<h1>Geolocație utilizatori - Server-Based</h1>
<div id="map"></div>

<script src="https://unpkg.com/leaflet@1.9.4/dist/leaflet.js"></script>
<script>
    var map = L.map('map').setView([0, 0], 2);
    L.tileLayer('https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png', { maxZoom: 19 }).addTo(map);

    function addMarker(lat, lon, city, country, time) {
        L.marker([lat, lon]).addTo(map)
         .bindPopup(`<b>${time}</b><br>${city}, ${country}`)
         .openPopup();
    }

    // Obține locația curentă
    fetch('/get_location')
        .then(res => res.json())
        .then(data => {
            if(!data.error){
                map.setView([data.lat, data.lon], 5);
                addMarker(data.lat, data.lon, data.city, data.country, data.time);
            }
        });

    // Încarcă istoric
    fetch('/history')
        .then(res => res.json())
        .then(history => {
            history.forEach(item => {
                addMarker(item.lat, item.lon, item.city, item.country, item.time);
            });
        });
</script>

</body>
</html>
