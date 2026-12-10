<?php

// Paperback (8.5 x 11 in) build for Amazon KDP: the ebook settings with print page size and margins.
// The ibis-build-action builds it with the ebook's chapters and makes the cover from cover.json.
$config = require __DIR__ . '/../en/ibis.php';

return array_merge($config, [
    'document' => [
        'format' => [215.9, 279.4],
        // 0.875 in on both sides, the gutter KDP needs for books of 701 to 828 pages
        'margin_left' => 22.23,
        'margin_right' => 22.23,
        'margin_bottom' => 16,
        'margin_top' => 16,
    ],
    // Commands follow each other instead of each starting a new page, so the book stays under KDP's 828 page limit
    'breakLevel' => 0,
    // No cover page: KDP takes the cover as a separate file
    'cover' => ['image' => 'none.jpg'],
]);
