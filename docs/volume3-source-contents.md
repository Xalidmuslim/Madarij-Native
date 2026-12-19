# Volume 3: contents based on the book

Source: *Madārij al-sālikīn*, volume 3, 1441/2019, ed. Muḥammad ʿUzayr Shams. Facsimile hosted by the International Islamic Fiqh Academy ([volume 3](https://iifa-aifi.org/wp-content/uploads/2025/11/31.%D9%85%D8%AF%D8%A7%D8%B1%D8%AC-%D8%A7%D9%84%D8%B3%D8%A7%D9%84%D9%83%D9%8A%D9%86-%D9%81%D9%8A-%D9%85%D9%86%D8%A7%D8%B2%D9%84-%D8%A7%D9%84%D8%B3%D8%A7%D8%A6%D8%B1%D9%8A%D9%86-%D8%A7%D9%84%D8%AC%D8%B2%D8%A1-%D8%A7%D9%84%D8%AB%D8%A7%D9%84%D8%AB.pdf)).
For that file the PDF page is the printed page plus two. The title source is the chapter's introductory prose, not the publisher's expanded index. For example, the introduction to humility begins on printed p.65; p.64 is the close of the preceding discussion.

- 32 main headings; 154 subordinate links.
- Printed pp.108 and 330: restored the complete opening subjects to the visible labels.
- Printed p.36: the specifically named “Чрезвычайно полезный раздел” is marked as a source heading. Plain *faṣl* markers remain “Подраздел” inside the parent section; these are not presented as named topics.
- The separate `contentsItems` projection supplies the display titles; original `items`, paragraph and chapter IDs, prose, notes, and editorial status are preserved. Printed pages are shown by the app from the target paragraph, not appended to the topic title.

## Topic labels based on the text

The display adds 94 named links to existing anchors. The title on printed p.396
is a standalone printed heading and marked as such. The other 93 are editorial
navigation descriptions derived from the exact nearby Arabic cues listed in
`tools/volume3_navigation_labels.py`, not attributed to Ibn al-Qayyim as
titles. The project keeps the earlier heading on p.36 and hides the 59
unlabelled links. The [edition's online index](https://ibnalqayim.net/book/madarij-al-salikin)
was used as a cross-reference. The text, chapter boundaries, reader IDs and
bookmarks are unaffected. Distinct subdivisions can share a page (e.g. p.16);
the app links to the exact paragraph, not merely to the page number.
