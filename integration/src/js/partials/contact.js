// Contact section

import L from './leaflet_grayscale';
import { GestureHandling } from 'leaflet-gesture-handling';

const axios = require('axios');
L.Map.addInitHook('addHandler', 'gestureHandling', GestureHandling);


document.addEventListener('DOMContentLoaded', function() {
    // --- Contact form ---
    var contactForm = document.querySelector('#contact-form');
    if (contactForm) {
        document.querySelectorAll('#contact-form input').forEach(input => {
            ['click', 'keypress', 'change'].forEach(evt => {
                input.addEventListener(evt, function() {
                    if (!contactInitTime) contactInitTime = new Date();
                });
            });
        });

        // HP
        setTimeout(function() {
            document.querySelector('#terms').setAttribute('aria-required', 'false');
            document.querySelector('#terms-label').setAttribute('aria-required', 'false');
        }, 5000);

        var contactFormButton = document.querySelector('#contact-form .send-button');
        var contactInitTime = null;

        contactForm.addEventListener('submit', function (event) {
            event.preventDefault();

            const formAxios = axios.create();
            formAxios.interceptors.request.use(config => {
                contactFormButton.setAttribute('disabled', 'disabled');
                contactFormButton.setAttribute('aria-disabled', true);
                return config;
            });

            var body = new FormData(contactForm);
            body.append('time', new Date() - contactInitTime);

            function updateValidationMessages(data, request) {
                ['name', 'email', 'phone', 'message'].forEach(id => {
                    var input = contactForm.querySelector('#' + id);
                    var errorSpan = input.nextElementSibling;
                    if (data && id in data) {
                        input.setAttribute('aria-invalid', true);
                        input.classList.add('error');
                        errorSpan.innerHTML = request.response.data[id][0];
                    } else {
                        input.setAttribute('aria-invalid', false);
                        input.classList.remove('error');
                        errorSpan.innerHTML = '';
                    }
                });
            }

            formAxios.post(contactForm.getAttribute('action'), body)
                .then(function (request) {
                    updateValidationMessages(null, request);
                    contactFormButton.innerHTML = contactFormButton.dataset.submitMessageSent;
                })
                .catch(function (request) {
                    if(request.response.data) {
                        updateValidationMessages(request.response.data, request);
                        contactFormButton.innerHTML = contactFormButton.dataset.submitMessageFormError;
                        contactFormButton.removeAttribute('disabled');
                        contactFormButton.setAttribute('aria-disabled', false);
                    } else {
                        contactFormButton.innerHTML = contactFormButton.dataset.submitMessageError;
                    }
                });
        });
    }


    // -- Contact section map
    var officesCoords = [];

    var contactMap = L.map('contact-map', {
        gestureHandling: true,
        zoom: 14
    });

    L.tileLayer.grayscale('https://a.tile.openstreetmap.fr/hot/{z}/{x}/{y}.png', {
        maxZoom: 19,
        attribution: '© OpenStreetMap'
    }).addTo(contactMap);

    // Marker
    var icon = L.icon({
        iconUrl: '/static/images/map-pin.svg',

        iconSize:     [40, 50],
        iconAnchor:   [20, 50],
        popupAnchor:  [0, -50]
    });

    var markers = [
        {
            address: gettext('1100, boul. Guillaume-Couture, office 200') + '<br>' + gettext('Lévis QC G6W 0R8'),
            coords: [46.73239366822634, -71.26754080256761],
            link: 'https://www.google.com/maps/place/Gaucher+Ross+Avocats/@46.7322981,-71.2675408,17z/data=!3m2!4b1!5s0x4cb893d642187c77:0xcd5996da689fe030!4m6!3m5!1s0x4cb89673eda9326f:0x1d3ff53c52dae215!8m2!3d46.7322981!4d-71.2675408!16s%2Fg%2F11b6ds8m17?entry=ttu&g_ep=EgoyMDI1MDcyNy4wIKXMDSoASAFQAw%3D%3D'
        },
        {
            address: gettext('9855, rue Colbert') + '<br>' + gettext('Montréal QC H1J 1Z9'),
            coords: [45.612513, -73.577838],
            link: 'https://www.google.ca/maps/place/9855+Rue+Colbert,+Montr%C3%A9al,+QC+H1J+1Z9'
        }
    ];

    markers.forEach(function (obj) {
        var coords = obj.coords;
        var link = obj.link;
        var marker = L.marker(coords, {icon: icon}).addTo(contactMap);
        var address = obj.address;

        officesCoords.push(coords);
        marker.bindPopup(`
            <div class="map-popup">
                <h4>${gettext('Our office location')}</h4>
                <a href="${link}" target="_blank">
                    ${address}
                </a>
            </div>
        `);
    });

    var bounds = new L.LatLngBounds(officesCoords);
    contactMap.fitBounds(bounds);
});
