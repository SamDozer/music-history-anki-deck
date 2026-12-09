# Music History: a free, source-cited Anki deck

692 flashcards on the history of music, from sound and notation to Gregorian chant, Baroque and Romantic music,
blues and jazz, rock, metal, soul and funk, hip-hop, Brazilian music, Latin American and Caribbean music, world music (India, Indonesia, China, the Middle East, klezmer), instruments and ensembles, electronic music, music and society, and
the lives and landmark albums of major artists. Nearly half of the cards have a photograph, diagram or audio sample, and every
card names its source.

Built as a self-study guide for a visual and auditory learner. Free to use, share and improve.

## Download

Get the deck from the [latest release](../../releases/latest):

| File | Contents | Size |
|---|---|---|
| `Music-History-full.apkg` | all cards, images and audio samples | 145 MB |
| `Music-History-lite.apkg` | all cards and images, no audio | 24 MB |

In Anki: **File > Import**, choose the `.apkg` file. The cards appear under a deck called `Music History`,
split into sub-decks (see below). Media is included in the package. The `.apkg` files import as new notes;
they do not touch your existing decks.

## What is in it

| Group | Cards | Sub-decks |
|---|---|---|
| African and Diasporic Music | 16 |  |
| Ancient and Medieval Music | 18 |  |
| Baroque | 12 |  |
| Blues and Jazz | 13 |  |
| Brazilian Music | 48 | Choro, Bossa Nova and MPB (15); Northeast and Afro-Brazilian (13); Samba and Carnival (14); Tropicalia (6) |
| Classical Period | 13 |  |
| Comparative Listening | 14 |  |
| Electronic Music | 55 | Dance Music and Ambient (15); Early Instruments and Studios (15); Synthesis and Music Technology (24) |
| Foundations of Music | 21 |  |
| Genres | 3 |  |
| Hip-Hop | 20 | Origins and Techniques (10); Styles and Context (10) |
| Important Albums | 27 |  |
| Important Artists | 71 |  |
| Latin American Music | 63 | Cuba and the Spanish Caribbean (30); Jamaica and the English-speaking Caribbean (22); South America and Nueva Canción (11) |
| Metal | 40 | Extreme Vocals (9); Origins and Sound (13); Subgenres (18) |
| Modern Classical Music | 17 |  |
| Music and Society | 42 | Censorship and Politics (13); Performance, Audience and Technology (19); Race, Industry and Gender (10) |
| Music Technology | 1 |  |
| Music Theory | 30 |  |
| Musical Instruments | 24 | Classification and Families (12); Voices and Ensembles (7) |
| Renaissance | 12 |  |
| Rock | 36 | Progressive and Krautrock (13); Punk (7); Rock and Roll to Psychedelia (16) |
| Romantic Period | 12 |  |
| Soul and Funk | 27 | Disco (7); Funk (9); Soul and Motown (11) |
| World Music | 57 | India (16); Indonesia and China (11); Klezmer (7); Middle East (15) |

## Card fields

Each card uses the note type `Music Card`:

- **Front / Back**: one question, one short answer (cards are meant to be atomic).
- **Media**: an image, diagram or audio sample, with its credit line.
- **Context and Interpretation**: what the fact means, where scholars disagree, and what is *interpretation* rather than documented fact.
- **Listening**: a suggested piece to listen to (just a name; find it on your preferred service).
- **Source**: the reference the card was written from, with a link where one exists.

Tags: `status::verified`, `status::partly-verified` and `status::needs-check` say how well a card is backed (see below);
`genre::`, `era::`, `region::`, `artist::`, `concept::` and `difficulty::` (1 easy to 3 hard) help you filter.

## How reliable is it?

Read this before relying on a card.

- The cards were researched and drafted with AI assistance (Claude) from the sources named on each card. They were
  not peer reviewed. Expect mistakes; please open an issue when you find one.
- `status::verified`: the cited page or paper was read directly and the card follows it. This applies mostly to cards
  based on Douglas Cohen's open textbook *Music: Its Language, History, and Culture* (CC BY 4.0) and to a few
  open-access papers.
- `status::partly-verified`: the card rests on a secondary source, usually Wikipedia, or only part of the source was read.
  Treat these as a starting point and check the books Wikipedia cites.
- `status::needs-check`: a claim I could not confirm properly. The card says what to check.
- Where sources disagree (for example who first used a term, or a date), the card says so instead of picking a side.
- Some works are cited but were not read (for example Carlos Sandroni's article on the Estácio samba paradigm,
  Lilja's thesis on metal harmony, and the Cambridge Companion to Metal Music beyond its introduction).
  The cards say so.
- Copyright and sampling cards describe court cases for study. They are not legal advice.

## Images and audio

Every image and sound comes from [Wikimedia Commons](https://commons.wikimedia.org) under a free licence:
public domain, CC0, CC BY or CC BY-SA. The credit (file, author, licence) is printed under each item on the card
and listed in [`MEDIA_CREDITS.csv`](MEDIA_CREDITS.csv) with a link to the Commons file page.

- Many audio clips are *demonstrations* (a drum machine pattern, a synth tone) or modern recordings, not the historic
  record being discussed. The caption says which. Real recordings of most 20th-century music are not free to share.
- Album cover art is not included.
- Two files whose licence could not be confirmed (a "Doctor Who theme" audio clip and one photo labelled only "Attribution") were left out of the public deck.

## Licence

- The card text and structure are released under [CC BY-SA 4.0](LICENSE). You may use, adapt and redistribute them,
  including commercially, if you credit this project and share adaptations under the same licence.
- Images and audio keep their own licences, listed in `MEDIA_CREDITS.csv`. If you reuse a file outside this deck, follow its licence.
- Facts come from the cited sources, which are paraphrased, not copied. Cohen's textbook is CC BY 4.0; Wikipedia text is CC BY-SA.

## Build it yourself

`data/cards.json` and `data/cards.tsv` hold every card. To rebuild the packages:

```bash
pip install genanki
python tools/fetch_media.py --out media        # downloads the files from Wikimedia Commons (slow by design)
python tools/build_apkg.py --media media --out dist
```

## Contributing

Corrections, better sources and new cards are welcome: open an issue or a pull request. For a fix, say which card,
what is wrong, and what source you checked. Keep cards atomic (one fact), cite a source, and prefer free ones.

