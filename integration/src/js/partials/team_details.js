// Team details section

import Splide from '@splidejs/splide';

import { allowSidewaysScroll } from '../utils';


document.addEventListener('DOMContentLoaded', function() {
    // -- Team details carousel
    var teamDetailsCarouselEl = document.querySelectorAll('.team-details-carousel')[0];
    var teamDetailsCarousel = new Splide(teamDetailsCarouselEl, {
        perMove: 1,
        perPage: 1,
        pagination: false,
        arrows: true,
        drag: true,
        autoHeight: true,
        breakpoints: {
            959: {
                pagination: true
            }
        }
    }).mount();
    allowSidewaysScroll(teamDetailsCarouselEl, teamDetailsCarousel);

    // Change uri when changing slide
    var langSelectForms = document.querySelectorAll('.language-selection-form input[name="next"]');
    teamDetailsCarousel.on('active', function (e) {
        var url = window.location.href.split('/');
        var split_path = url.slice(3);
        var currentSlug;
        var slug = e.slide.dataset.slug;

        // If there is a slug
        if (split_path.length == 3) {
            currentSlug = url.pop();
        }
        if (currentSlug != slug) {
            url.push(e.slide.dataset.slug);
            window.history.pushState({}, '', url.join('/'));
            langSelectForms.forEach(function (e) {
                e.value = url.join('/');
            });
        }
    });

    // Back
    window.addEventListener('popstate', function (e) {
        var url = e.target.window.location.href.split('/');
        var split_path = url.slice(3);

        // Find slide with corresponding slug
        if (split_path.length == 3) {
            var slides = document.querySelectorAll('.splide__slide.member');
            var index = 0;
            for (const e of slides) {
                if (e.dataset.slug == split_path.at(-1)) {
                    teamDetailsCarousel.go(index);
                    break;
                }
                index++;
            }
        }
        if (index >= slides.length) {
            teamDetailsCarousel.go(0);
        }
    });
});
