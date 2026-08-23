// Leaflet Route Map Engine
function initItineraryMap(mapElementId, centerLat, centerLng, markersData) {
  const mapEl = document.getElementById(mapElementId);
  if (!mapEl || typeof L === 'undefined') return;

  const map = L.map(mapElementId).setView([centerLat, centerLng], 12);

  // CartoDB Voyager luxury light tiles
  L.tileLayer('https://{s}.basemaps.cartocdn.com/rastertiles/voyager/{z}/{x}/{y}{r}.png', {
    attribution: '&copy; <a href="https://carto.com/">CARTO</a>, &copy; <a href="https://openstreetmap.org">OpenStreetMap</a>',
    maxZoom: 19
  }).addTo(map);

  const markerGroup = L.featureGroup();
  const latLngs = [];

  if (markersData && markersData.length > 0) {
    markersData.forEach((m, idx) => {
      if (m.lat && m.lng) {
        latLngs.push([m.lat, m.lng]);
        
        // Custom Numbered Pin Icon
        const iconHtml = `
          <div style="background: #0284c7; color: white; width: 28px; height: 28px; border-radius: 50%; display: flex; align-items: center; justify-content: center; font-weight: bold; font-size: 12px; border: 2px solid white; box-shadow: 0 3px 8px rgba(0,0,0,0.3);">
            ${idx + 1}
          </div>
        `;
        const customIcon = L.divIcon({
          html: iconHtml,
          className: 'custom-leaflet-marker',
          iconSize: [28, 28],
          iconAnchor: [14, 14]
        });

        const marker = L.marker([m.lat, m.lng], { icon: customIcon }).addTo(map);
        
        const popupContent = `
          <div style="font-family: inherit; font-size: 13px; max-width: 200px;">
            <b style="color: #0f172a; font-size: 14px;">${m.name}</b>
            <p style="color: #64748b; margin: 4px 0 0 0;">${m.category || 'Attraction'}</p>
            ${m.time ? `<p style="color: #0284c7; font-weight: bold; margin: 4px 0 0 0;">🕒 ${m.time}</p>` : ''}
          </div>
        `;
        marker.bindPopup(popupContent);
        markerGroup.addLayer(marker);
      }
    });

    // Draw route connecting polyline
    if (latLngs.length > 1) {
      L.polyline(latLngs, {
        color: '#f59e0b',
        weight: 3.5,
        opacity: 0.85,
        dashArray: '6, 8',
        lineCap: 'round'
      }).addTo(map);
    }

    if (markerGroup.getLayers().length > 0) {
      map.fitBounds(markerGroup.getBounds().pad(0.15));
    }
  }
}
