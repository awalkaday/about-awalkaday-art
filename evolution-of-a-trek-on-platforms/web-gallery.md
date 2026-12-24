---
title: "Web Gallery"
description: Since May 2021
---

<figure class="embed-media"><img decoding="async" data-token="179" data-arweave="https://ysqlt77jtllpkzuoskytbkqovjouubb34uuqmi6igo7wwzrx3toa.arweave.net/xKC5_-ma1vVmjpKxMKoOql1KBDvlKQYjyDO_a2Y33Nw" src="/assets/photos/web/t0179-awalkaday-42-2022.jpg" srcset="/assets/photos/web/t0179-awalkaday-42-2022.jpg 800w, /assets/photos/t0179-awalkaday-42-2022.jpg 1600w" sizes="(min-width: 760px) 720px, 100vw" alt="A row of white terraced houses, seen straight from the front. Garages, steps and front doors repeat from left to right." loading="lazy"><figcaption>awalkaday 42-2022</figcaption></figure>

Once the art project was resumed in the [spring of 2021](https://github.com/awalkaday/about-awalkaday-art/commit/32eced8e914f46d9364a5d5fb6ec11c5bd7be7a4), a limited number of the salvaged photos began to be steadily uploaded to a purpose-built web gallery, [`awalkaday.art`](https://awalkaday.art/), which ultimately hosts a catalogue of 263 photographs from the collection in a custom-designed, interactive and responsive gallery.

<div class="embed-link">
  <a href="https://awalkaday.art" rel="noopener" target="_blank">Make a short trip to the online gallery and encounter in a random order the photos</a>
</div>

<figure class="embed-media"><img decoding="async" loading="lazy" src="/assets/mono/web-gallery.png" alt="Screenshot of the web gallery: awalkaday.art" width="563"><figcaption>A screenshot of the custom-built web gallery</figcaption></figure>

The web gallery prioritizes a smooth and random order of display for each visit, allowing for ease of navigation and discovery of photographs by surprising visitors with fresh perspectives at every load. The gallery's code enforcing mathematical randomness in JavaScript dates from [February 2023](https://github.com/awalkaday/awalkaday-art/commits/master/assets/js/main.js).

<div class="embed-link">
  <a href="https://github.com/awalkaday/awalkaday-art/commit/3043b3f1e58f05bfdefd7bdf9afcf9fddcf9ea96" rel="noopener" target="_blank">Git Commit: Randomize the display order of artworks</a></div>

```
awalkaday-art/tree/master/assets/js/main.js  
// after Multiverse by AJ (@ajlkn), HTML5 UP (CC BY 3.0), by way of Ram Patra’s photography (GPL-3.0)

// Main.
	var $main = $('#main');

// Thumbs.
$main.children('.thumb').each(function() {
var $this = $(this),
	$image = $this.find('.image'),
	$image_img = $image.children('img'),
	randomPos;

// Set random background position.
randomPos = Math.floor(Math.random() * 100);
$image.css('background-position', `${randomPos}%`);

// Shuffle the elements.
$main.children('.thumb').sort(function() {
return Math.random() - 0.5;
}).appendTo($main);

```

A 3D exhibition hall, built from the springtime of 2023 onwards, welcomes all digital visitors at [oncyber.io/awalkaday.art](https://oncyber.io/awalkaday.art). The virtual exhibition, which caught the attention of silicon-based reality promoters at launch in February 2024, remains open to this day.

<div class="embed-link">
  <a href="https://oncyber.io/awalkaday.art" rel="noopener" target="_blank">Enter the virtual exhibition space inside an environment that simulates a lifelike display of 24 photographs</a>
</div>

<div class="embed-link">
  <a href="https://www.instagram.com/walk.day/reel/C4lci5_r0a8/" rel="noopener" target="_blank">A web browser-based tour of the virtual exhibition hall dedicated to <code>awalkaday.art</code></a>
</div>

<figure class="embed-media archive"><img src="/assets/mono/instagram-C4lci5_r0a8.jpg" alt="Screenshot of an Instagram video by walk.day: a frame of a virtual exhibition hall with framed black-and-white photographs on white walls under a skylit roof, beside the caption “Let me take you on a tour inside the digital exhibition hall dedicated to awalkaday.art.”"><figcaption>Instagram, 16 March 2024</figcaption></figure>

<p align="center"></p>
