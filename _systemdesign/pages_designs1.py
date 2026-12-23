"""Worked designs, part 1: MyYoutube, MyUber, MyKafka. kit, figure, E are injected by principles._collect()."""

GROUP = "The My series: worked designs"


# ================================================================ MyYoutube drawings

def d_yt_simple():
    b, a, t = kit.box, kit.arrow, kit.text
    d = b(20, 40, 130, 64, "Creator", ["uploads a file"], "bx")
    d += b(200, 40, 150, 64, "Upload service", ["checks, stores"], "bx")
    d += b(400, 40, 160, 64, "Object storage", ["the video files"], "bxs")
    d += b(200, 160, 150, 64, "Metadata DB", ["title, owner, state"], "bx")
    d += b(620, 40, 130, 64, "CDN", ["near the viewer"], "solid")
    d += b(810, 40, 150, 64, "Viewer", ["presses play"], "bx")
    d += a(152, 72, 198, 72) + a(352, 72, 398, 72) + a(562, 72, 618, 72) + a(752, 72, 808, 72)
    d += a(275, 106, 275, 158)
    d += b(400, 160, 200, 64, "Watch service", ["reads metadata, gives link"], "bx")
    d += a(352, 192, 398, 192) + a(600, 192, 860, 106)
    d += t(500, 262, "the simple version: one big file in, one link out; the sections below show why that is not enough", "sm", "middle")
    return figure(1000, 280, d, "Creator uploads to an upload service, which stores the file in object storage and a record in a metadata database. A watch service gives the viewer a link, and the viewer fetches the video through a CDN.",
                  "The simple version: store the file, store a record, serve through a CDN.")


def d_yt_upload():
    b, a, t = kit.box, kit.arrow, kit.text
    d = t(150, 22, "creator's phone", "tt", "middle") + t(640, 22, "upload service remembers", "tt", "middle")
    for i in range(6):
        kind = "bxs" if i < 3 else "bx"
        d += b(20 + i * 52, 44, 46, 46, str(i + 1), [], kind)
    d += t(150, 118, "pieces 1 to 3 arrived, 4 to 6 not yet", "sm", "middle")
    d += a(330, 67, 450, 67, "send piece")
    d += b(460, 44, 360, 70, "Upload 8f2c: pieces 1, 2, 3 stored", ["next wanted: piece 4"], "solid")
    d += t(140, 175, "the connection drops", "tt", "middle")
    d += b(20, 195, 250, 60, "Phone asks: where was I?", ["gets answer: piece 4"], "bxm")
    d += a(272, 225, 452, 225, "ask the upload id", ly=215)
    d += b(460, 195, 360, 60, "Send pieces 4, 5, 6 only", ["not the whole file again"], "bx")
    d += t(500, 290, "each piece is about 8 MB; the whole upload is resumable at a piece boundary", "sm", "middle")
    return figure(1000, 310, d, "A file split into six pieces. The server has stored pieces one to three. After the connection drops, the phone asks where it was and resumes at piece four.",
                  "Chunked upload: lose a connection, lose at most one piece.")


def d_yt_transcode():
    b, a, t = kit.box, kit.arrow, kit.text
    d = b(10, 120, 120, 64, "Original", ["big file"], "bxs")
    d += b(170, 120, 130, 64, "Split", ["into 10 s parts"], "bx") + a(132, 152, 168, 152)
    ys = (20, 100, 180, 260)
    for i, y in enumerate(ys):
        d += b(350, y, 130, 52, "Worker " + str(i + 1), [], "solid") + a(302, 152, 348, y + 26)
    rend = (("1080p", 20), ("720p", 100), ("480p", 180), ("240p", 260))
    for s, y in rend:
        d += b(560, y, 120, 52, s, [], "bx")
    for y in ys:
        d += a(482, y + 26, 558, y + 26)
    d += b(740, 120, 130, 64, "Stitch", ["and manifest"], "bx")
    for s, y in rend:
        d += a(682, y + 26, 738, 152)
    d += b(900, 120, 90, 64, "Ready", ["publish"], "bxs") + a(872, 152, 898, 152)
    d += t(500, 340, "parts are independent, so more workers means a faster video; the manifest lists every size for the player", "sm", "middle")
    return figure(1000, 360, d, "An original file is split into parts, a pool of workers encodes each part into several resolutions, a stitching step builds a manifest, and the video is marked ready.",
                  "Transcoding: cut the file, encode the pieces in parallel, then list the results in a manifest.")


def d_yt_cost():
    b, t = kit.box, kit.text
    d = t(500, 22, "where the money goes (shape only, not exact)", "tt", "middle")
    rows = (("Egress (bytes to viewers)", 620, "solid", "every view, every day, forever"),
            ("Storage (files kept)", 330, "bxs", "grows every day, never shrinks"),
            ("Transcoding (compute)", 240, "bx", "once per video, bursty"))
    y = 50
    for name, w, kind, note in rows:
        d += b(20, y, w, 56, name, [], kind) + t(30 + w, y + 34, note, "sm", "start")
        y += 80
    d += t(500, 300, "cut egress first (CDN hit rate, right size for the screen), then storage tiers, then encode effort", "sm", "middle")
    return figure(1000, 320, d, "Three bars: egress is the longest, storage is medium, transcoding is the shortest.",
                  "For a video platform, sending bytes costs more than making them.")


def d_yt_views():
    b, a, t = kit.box, kit.arrow, kit.text
    d = b(10, 50, 150, 64, "Players", ["1,200 views a second"], "bx")
    d += b(210, 50, 130, 64, "Log", ["of view events"], "bxs") + a(162, 82, 208, 82)
    d += b(390, 50, 160, 64, "Aggregator", ["adds up per minute"], "solid") + a(342, 82, 388, 82)
    d += b(600, 50, 150, 64, "Counter store", ["one row per video"], "bx") + a(552, 82, 598, 82)
    d += b(800, 50, 180, 64, "Watch page", ["shows a rounded count"], "bx") + a(752, 82, 798, 82)
    d += t(500, 285, "never update one hot row on every view; add up in batches, then write once", "sm", "middle")
    d += b(390, 190, 160, 56, "Dedup and abuse", ["drop bots, repeats"], "bxm") + a(470, 188, 470, 116)
    return figure(1000, 305, d, "View events go into a log, an aggregator adds them up per minute with bot filtering, a counter store holds one row per video, and the watch page shows a rounded count.",
                  "Counting views: log first, add up in batches, write once.")


# ================================================================ MyUber drawings

def d_ub_overview():
    b, a, t = kit.box, kit.arrow, kit.text
    d = b(10, 30, 130, 64, "Driver app", ["sends location"], "bx")
    d += b(190, 30, 150, 64, "Location service", ["fast, in memory"], "solid") + a(142, 62, 188, 62)
    d += b(390, 30, 150, 64, "Geo index", ["who is near where"], "bxs") + a(342, 62, 388, 62)
    d += b(10, 170, 130, 64, "Rider app", ["asks for a ride"], "bx")
    d += b(190, 170, 150, 64, "Trip service", ["state of each trip"], "solid") + a(142, 202, 188, 202)
    d += b(390, 170, 150, 64, "Matching", ["pick a driver"], "bx") + a(342, 202, 388, 202)
    d += a(465, 168, 465, 96)
    d += b(600, 170, 170, 64, "Pricing", ["fare and surge"], "bx") + a(542, 202, 598, 202)
    d += b(190, 300, 150, 64, "Trip database", ["every trip, safe"], "bxs") + a(265, 236, 265, 298)
    d += b(600, 30, 170, 64, "Push channel", ["offers to drivers"], "bxm") + a(542, 190, 598, 90)
    return figure(1000, 385, d, "Driver app sends location to a location service that feeds a geo index. Rider app asks the trip service, which asks matching and pricing, and stores trips in a database.",
                  "Two flows: a constant stream of locations, and a small number of trips.")


def d_ub_grid():
    b, a, t = kit.box, kit.arrow, kit.text
    d = t(230, 22, "the map cut into square cells", "tt", "middle")
    cols, rows, size = 4, 3, 100
    for r in range(rows):
        for c in range(cols):
            kind = "solid" if (r, c) == (1, 1) else ("bxs" if abs(r - 1) <= 1 and abs(c - 1) <= 1 else "bx")
            d += b(30 + c * size, 40 + r * size, size - 6, size - 6, "cell " + chr(65 + r) + str(c + 1), [], kind)
    d += t(230, 360, "rider is in cell B2; look there first, then the 8 cells around it", "sm", "middle")
    d += t(720, 22, "the index holds, per cell", "tt", "middle")
    d += b(520, 50, 400, 60, "Cell B2", ["driver 17, driver 52, driver 90"], "solid")
    d += b(520, 130, 400, 60, "Driver 17", ["last seen 2 seconds ago, free"], "bx")
    d += b(520, 210, 400, 60, "A driver who moves", ["leaves one cell list, joins another"], "bxs")
    d += t(720, 310, "a cell name is just text, such as a geohash,", "sm", "middle")
    d += t(720, 332, "so it can be a key in an ordinary store", "sm", "middle")
    return figure(1000, 385, d, "A map divided into a grid of twelve cells with the rider's cell highlighted and its neighbours shaded. On the right, one cell's entry lists the drivers inside it.",
                  "A grid turns the question who is near me into a small lookup.")


def d_ub_states():
    b, a, t = kit.box, kit.arrow, kit.text
    names = (("Requested", ["rider asks"]), ("Matching", ["offer sent"]), ("Accepted", ["driver heading"]),
             ("Arrived", ["at pickup"]), ("In trip", ["riding"]), ("Completed", ["pay, rate"]))
    for i, (n, s) in enumerate(names):
        kind = "solid" if n == "In trip" else "bx"
        d = d if i else ""
        d += b(10 + i * 165, 60, 140, 64, n, s, kind)
        if i:
            d += a(10 + i * 165 - 22, 92, 10 + i * 165 - 2, 92)
    d += b(60, 190, 200, 56, "Expired", ["nobody took it"], "bxm") + a(240, 126, 170, 188)
    d += b(450, 190, 200, 56, "Cancelled", ["rider or driver"], "bxm") + a(410, 126, 500, 188) + a(575, 126, 560, 188)
    d += t(500, 20, "a trip is in exactly one state; only listed moves are allowed", "sm", "middle")
    d += t(500, 285, "each move is saved before anyone is told, so a crash can resume from the last saved state", "sm", "middle")
    return figure(1000, 305, d, "Six trip states in a row: requested, matching, accepted, arrived, in trip, completed. Side exits lead to cancelled and expired.",
                  "The trip state machine: a short list of states and the moves allowed between them.")


def d_ub_degrade():
    b, a, t = kit.box, kit.arrow, kit.text
    d = t(500, 22, "when things go wrong, give up the nicest feature first", "tt", "middle")
    steps = (("Everything works", "live map, exact ETA, best match", "solid"),
             ("Pricing is slow", "show last known fare, confirm later", "bx"),
             ("Index is stale", "match from older locations, wider radius", "bxs"),
             ("Matching is down", "queue the request, tell the rider", "bxm"))
    for i, (n, s, k) in enumerate(steps):
        y = 44 + i * 78
        d += b(40, y, 260, 60, n, [], k) + t(330, y + 36, s, "tx", "start")
    d += t(500, 372, "never lose a trip that has already started: that part is protected first", "sm", "middle")
    return figure(1000, 392, d, "A ladder of four levels from everything working to matching being down, each with a simpler behaviour to fall back to.",
                  "Graceful degradation: a ladder of fallbacks, ordered by what matters least.")


# ================================================================ MyKafka drawings

def d_kf_log():
    b, a, t = kit.box, kit.arrow, kit.text
    d = t(500, 22, "one partition: a file you only add to the end of", "tt", "middle")
    for i in range(6):
        kind = "bx" if i < 5 else "bxm"
        label = str(i) if i < 5 else "next"
        d += b(30 + i * 100, 50, 92, 60, "offset", [label], kind)
    d += b(80, 170, 150, 56, "Reader A", ["is at offset 2"], "bx") + a(155, 168, 270, 112)
    d += b(300, 170, 150, 56, "Reader B", ["is at offset 4"], "bx") + a(375, 168, 470, 112)
    d += b(520, 170, 150, 56, "Producer", ["adds at the end"], "solid") + a(595, 168, 590, 112)
    d += t(500, 270, "records are never changed or moved; a reader only remembers a number", "sm", "middle")
    return figure(1000, 290, d, "A row of numbered records, offsets zero to five, with the next slot empty. A producer adds at the end; two readers sit at different offsets.",
                  "The log: append at the end, read from any offset.")


def d_kf_partitions():
    b, a, t = kit.box, kit.arrow, kit.text
    d = b(10, 120, 150, 64, "Producer", ["key = rider 7"], "bx")
    d += b(230, 120, 150, 64, "Hash the key", ["pick a partition"], "solid") + a(162, 152, 228, 152)
    for i in range(3):
        y = 30 + i * 100
        d += b(470, y, 330, 56, "Partition " + str(i), ["order is kept inside this one"], "bxs" if i == 1 else "bx")
        d += a(382, 152, 468, y + 28)
    d += t(500, 345, "same key always lands in the same partition, so one rider's events stay in order", "sm", "middle")
    d += t(500, 367, "across partitions there is no order, and that is the price of going wide", "sm", "middle")
    return figure(1000, 385, d, "A producer hashes a key to choose one of three partitions. Each partition keeps its own order.",
                  "Partitions: order within one, speed across many.")


def d_kf_groups():
    b, a, t = kit.box, kit.arrow, kit.text
    d = t(250, 22, "group 'billing' (3 readers)", "tt", "middle") + t(760, 22, "group 'search' (1 reader)", "tt", "middle")
    for i in range(3):
        y = 44 + i * 70
        d += b(10, y, 130, 52, "Partition " + str(i), [], "bxs")
        d += b(300, y, 140, 52, "Reader " + str(i + 1), [], "bx") + a(142, y + 26, 298, y + 26)
    d += b(600, 44, 130, 52, "Partition 0", [], "bxs") + b(600, 114, 130, 52, "Partition 1", [], "bxs") + b(600, 184, 130, 52, "Partition 2", [], "bxs")
    d += b(830, 114, 150, 52, "Reader 1", [], "bx")
    for y in (44, 114, 184):
        d += a(732, y + 26, 828, 140)
    d += t(500, 285, "inside a group each partition has one reader; different groups each get every record", "sm", "middle")
    d += t(500, 307, "a fourth reader in the billing group would sit idle: partitions are the limit", "sm", "middle")
    return figure(1000, 325, d, "Two consumer groups reading the same three partitions. In the first group each reader owns one partition; in the second a single reader reads all three.",
                  "Consumer groups: share the work inside a group, repeat the data across groups.")


def d_kf_replica():
    b, a, t = kit.box, kit.arrow, kit.text
    d = b(10, 100, 130, 64, "Producer", ["writes"], "bx")
    d += b(220, 60, 200, 64, "Broker 1: leader", ["partition 0"], "solid") + a(142, 120, 218, 100)
    d += b(220, 160, 200, 64, "Broker 2: follower", ["copy of 0"], "bx") + a(320, 126, 320, 158)
    d += b(480, 160, 200, 64, "Broker 3: follower", ["copy of 0"], "bx") + a(422, 100, 540, 158)
    d += b(740, 60, 240, 64, "Controller", ["watches, picks new leader"], "bxs")
    d += b(740, 160, 240, 64, "If broker 1 dies", ["a caught-up follower leads"], "bxm") + a(860, 126, 860, 158)
    d += t(500, 270, "a write counts as safe once the in-sync followers have it; only a caught-up follower may lead", "sm", "middle")
    return figure(1000, 290, d, "A leader broker for a partition with two follower copies. A controller watches and picks a caught-up follower as the new leader if the leader dies.",
                  "Replication: one leader takes writes, followers copy, a caught-up follower takes over.")


def d_kf_delivery():
    b, a, t = kit.box, kit.arrow, kit.text
    d = t(250, 22, "commit after work: at least once", "tt", "middle") + t(750, 22, "commit before work: at most once", "tt", "middle")
    d += b(20, 44, 130, 52, "Read 41", [], "bx") + b(180, 44, 130, 52, "Do the work", [], "bx") + b(340, 44, 130, 52, "Save offset", [], "bx")
    d += a(152, 70, 178, 70) + a(312, 70, 338, 70)
    d += t(250, 130, "crash between work and save", "sm", "middle")
    d += t(250, 152, "restart reads 41 again: a repeat", "sm", "middle")
    d += b(520, 44, 130, 52, "Read 41", [], "bx") + b(680, 44, 130, 52, "Save offset", [], "bx") + b(840, 44, 130, 52, "Do the work", [], "bx")
    d += a(652, 70, 678, 70) + a(812, 70, 838, 70)
    d += t(750, 130, "crash between save and work", "sm", "middle")
    d += t(750, 152, "restart goes on to 42: a loss", "sm", "middle")
    d += b(200, 190, 600, 64, "Exactly once = at least once + a safe repeat", ["make the work idempotent, or write result and offset together"], "solid")
    return figure(1000, 280, d, "Two orderings of reading, working and saving the offset. Saving after work can repeat a record after a crash; saving before work can lose one. Exactly once needs a safe repeat.",
                  "Delivery guarantees come from the order of work and saving the offset.")


# ================================================================ pages

MYYOUTUBE = dict(
    slug="myyoutube",
    title="MyYoutube: a video platform",
    summary="Upload big files, turn them into many sizes, and send them to millions of viewers, where the bill is mostly about bytes.",
    group=GROUP, order=10,
    blocks=[
        ("p", "A video platform looks like a simple idea: people upload videos and other people watch them. The hard part is size. A single video is a large file, millions of people ask for it at once, and every byte stored or sent costs money. This page designs a small version end to end and puts the cost in the middle of the design, because on a platform like this the cost shapes almost every choice."),
        ("h", "Requirements and out of scope"),
        ("l", [
            "A creator uploads a video file, which can be large and can take minutes on a slow connection.",
            "The platform turns it into several sizes so it plays on a phone on a poor network and on a large screen.",
            "Viewers press play and the video starts in about two seconds, then does not stall.",
            "Each video shows a title, an owner and a view count.",
            "Out of scope: live streaming, comments, ads, copyright matching. Recommendations get one paragraph near the end.",
        ]),
        ("h", "The estimate, with the assumptions shown"),
        ("p", "These are assumptions, not facts. Change a number and the design questions change with it, which is the point of writing them down. See the estimation page for the method."),
        ("t", ["Item", "Assumption or working", "Result (about)"], [
            ("Uploads", "500,000 videos a day, 5 minutes each, original about 100 MB", "50 TB of originals a day, about 4.6 Gbps arriving"),
            ("Renditions", "five sizes, 240p to 1080p, about 70 MB in total for a 5-minute video", "about 35 TB a day of encoded sizes"),
            ("Storage growth", "originals plus encoded sizes, about 170 MB per video", "about 85 TB a day, about 30 PB a year"),
            ("Views", "100 million a day, each watching about 3 minutes at about 1.5 Mbps, so about 34 MB", "about 3.4 PB a day sent out"),
            ("Egress rate", "3.4 PB over 86,400 seconds", "about 40 GB a second on average, so about 315 Gbps, peak two to three times that"),
            ("View events", "100 million a day over 86,400 seconds", "about 1,200 a second, peak about 3,500"),
            ("Transcoding", "five sizes, each about half real time on one core, so about 12 core-minutes per video", "about 4,500 cores busy all day"),
        ]),
        ("p", "Two things stand out. Sending bytes out each day (about 3.4 PB) is far larger than what is added to storage each day (about 85 TB). And storage never goes down, so it only gets bigger. Both facts drive the cost section."),
        ("h", "The API"),
        ("l", [
            "Start an upload: a request that returns an upload id and the piece size.",
            "Send a piece: the upload id, the piece number and the bytes. Safe to repeat.",
            "Ask for upload status: returns which pieces are stored.",
            "Finish the upload: the server checks every piece is present and starts processing.",
            "Get a video: returns title, owner, state, view count and the address of the manifest, a small file listing every available size.",
        ]),
        ("h", "The data"),
        ("t", ["Store", "Holds", "Why this kind"], [
            ("Object storage", "originals, encoded parts, manifests, thumbnails", "huge files, cheap per byte, no editing in place; see the key-value store page for the idea of looking things up by key"),
            ("Metadata database", "video id, owner, title, state, sizes available", "small rows, looked up by id, needs a replica for reads"),
            ("Counter store", "one row per video with its count", "very many small updates, so batched"),
            ("Queue", "work to do: transcode this video", "keeps uploads fast and lets workers fall behind safely; see the queues page"),
        ]),
        ("h", "The simple version"),
        ("f", d_yt_simple),
        ("p", "The simplest design stores the uploaded file as it is and serves it. That works for ten videos. It breaks in three ways. A single failed connection loses the whole upload. A video made for a large screen stalls on a weak phone. And every viewer pulls bytes from one place, far away. The next four sections fix these one at a time."),
        ("h", "Hard part 1: chunked, resumable upload"),
        ("f", d_yt_upload),
        ("p", "A chunk is one piece of the file, here about 8 MB. The phone sends pieces one by one, each with the upload id and a piece number. The server writes each piece to object storage and remembers which ones it has. If the connection drops, the phone asks which piece is next and carries on from there. Sending the same piece twice is harmless because it overwrites the same slot, which makes retries safe. Pieces can also go in parallel on a fast connection."),
        ("h", "Hard part 2: the transcoding pipeline"),
        ("f", d_yt_transcode),
        ("p", "Transcoding means re-encoding a video into other sizes and bitrates. When the upload finishes, a message goes onto a queue. A coordinator splits the video into parts of about ten seconds. Each part is encoded into every size by a pool of workers, so a long video finishes quickly because many workers share it. A final step writes the manifest and marks the video ready. The player reads the manifest and switches sizes by itself as the network changes, which is called adaptive bitrate streaming."),
        ("p", "Workers can crash, so each part is a separate job that can be retried alone. Because the same part encoded twice gives the same result, retrying is safe. The video stays in a state called processing until every part is done, and is never shown as ready before then."),
        ("h", "Hard part 3: serving through a CDN"),
        ("p", "A CDN, a content delivery network, is a set of servers close to viewers that keep copies of popular files. The first viewer in a region causes a fetch from object storage. The next thousand are served from the nearby copy. This cuts delay for the viewer and, more importantly, cuts the bytes that leave your own storage. See the caching page: a CDN is a cache with a long reach. The share of requests it answers from its copies is called the hit rate, and it is the most important number on the platform."),
        ("h", "Hard part 4: view counts at scale"),
        ("f", d_yt_views),
        ("p", "About 1,200 views a second sounds small, but they are not spread evenly. One famous video can receive thousands of views a second, and updating a single database row that often makes the row a bottleneck. So each view is first written to a log. An aggregator adds up the log per video per minute, drops obvious bots and repeats, and writes one update per video per minute. The page shows a rounded number that can lag by a minute or two. People accept this, because a view count does not need to be exact the moment it changes."),
        ("h", "Recommendations, in one paragraph"),
        ("p", "Recommendations decide what to show next. A simple first version uses what other people watched after this video, plus what this viewer watched before, and ranks a few hundred candidates with a small model. It runs offline most of the time and writes its answers to a store, so that opening a page only reads a precomputed list. It is a separate system from playback, so if it fails the page simply shows popular videos instead."),
        ("h", "Cost: the star of this design"),
        ("f", d_yt_cost),
        ("p", "There are three costs, and they behave differently. Storage is paid every month for as long as a file exists, and the stock only grows. Transcoding is paid once per video, as bursts of compute. Egress, the bytes sent to viewers, is paid again for every view. At the numbers above, egress is the largest bill and storage is the one that quietly keeps growing."),
        ("t", ["Cost", "What drives it", "What to try first"], [
            ("Egress", "views times bytes per view, minus what the CDN answers from its copies", "raise the CDN hit rate; offer sizes that match the screen; do not default to the highest size on a phone"),
            ("Storage", "originals plus every size, kept forever", "move videos nobody watches to a cheaper, slower storage tier; delete sizes that are never requested; decide how long originals are kept"),
            ("Transcoding", "videos uploaded times sizes times encoding effort", "encode a few sizes at once and the rest only if the video gets views; spend more effort on popular videos only"),
        ]),
        ("p", "The key fact is the long tail. Most videos are watched a few times and then almost never. A small number get nearly all the views. So spend effort in proportion to popularity. Encode cheaply and quickly at first. If a video becomes popular, re-encode it with a slower, better setting that makes the files smaller, which reduces egress on every future view. Slower encoding costs more compute, so it only pays back for videos with many views. This is a trade-off, and the numbers decide it."),
        ("h", "Failure and what breaks first"),
        ("l", [
            "Upload failure: harmless, the client resumes. Pieces for abandoned uploads are cleaned up after a day or two, otherwise storage fills with junk.",
            "A transcoding worker dies: the part is retried by another worker. If the queue grows, new videos wait longer to become ready. Show the creator a processing state, not an error.",
            "The queue backs up after a surge of uploads: add workers, or encode only the smaller sizes first so the video can play sooner.",
            "A CDN region fails: requests go to another region, slower but working. Origin storage must be able to handle the extra load for a while, so it is sized for a bad day.",
            "The metadata database slows: reads go to replicas and the watch page caches the video record for a short time.",
            "What breaks first is usually the bill, not the servers. A viral video with a low hit rate can multiply egress in a day, so set budget alerts on egress.",
        ]),
        ("h", "Trade-offs"),
        ("t", ["Choice", "One side", "Other side"], [
            ("Number of sizes", "more sizes mean smoother playback on every network", "more sizes mean more storage and more encoding"),
            ("Keep the original", "lets you re-encode later with better settings", "costs storage forever"),
            ("Encode everything now", "every video plays well at once", "pays for videos nobody will watch"),
            ("Exact view count", "looks precise", "makes one row a hot spot; batched counts are almost as good"),
            ("Better video format", "smaller files, lower egress", "slower encoding and some devices cannot play it"),
        ]),
        ("h", "Check yourself"),
        ("l", [
            "Why is egress, not storage, the largest cost here, and what would change that?",
            "A creator's upload fails at 90 percent. What does the client do, and what does the server need to have remembered?",
            "A video that nobody watched for a year suddenly goes viral. Which parts of the design absorb it, and which part does not?",
            "Why is it safe to run the same transcoding job twice?",
        ]),
    ],
)


MYUBER = dict(
    slug="myuber",
    title="MyUber: a ride-hailing platform",
    summary="Match a rider with a nearby driver in seconds, track a trip through its states, and keep working when parts fail.",
    group=GROUP, order=20,
    blocks=[
        ("p", "A ride-hailing platform connects people who need a ride with drivers who are nearby. Two things make it interesting. First, the data that matters most, where every driver is right now, changes all the time and goes stale in seconds. Second, a trip is a real event in the world, so the system must never lose it or do it twice. This page designs a small version end to end."),
        ("h", "Requirements and out of scope"),
        ("l", [
            "Drivers who are online report their location every few seconds.",
            "A rider asks for a ride from a pickup point and sees a price before confirming.",
            "The system finds a nearby free driver and offers them the trip. The driver can accept or ignore it.",
            "Both sides see the other moving on a map during pickup and during the trip.",
            "A trip ends with a fare and a record. Out of scope: payment processing details, driver onboarding, ratings, shared rides.",
        ]),
        ("h", "The estimate, with the assumptions shown"),
        ("t", ["Item", "Assumption or working", "Result (about)"], [
            ("Drivers online at peak", "1 million worldwide", "1 million location senders"),
            ("Location updates", "one every 4 seconds from each driver", "about 250,000 updates a second"),
            ("Update size", "driver id, latitude, longitude, time, about 100 bytes", "about 25 MB a second, small"),
            ("Trips", "20 million a day, over 86,400 seconds", "about 230 a second average, peak a few times that"),
            ("Ride requests", "peak about 1,000 a second", "each one searches nearby drivers"),
            ("Locations kept", "only the latest per driver, 1 million times 100 bytes", "about 100 MB in memory"),
        ]),
        ("p", "The surprise is that locations are by far the busiest stream, yet the amount to remember is tiny, because only the latest position per driver matters. Trips are far fewer but each one is valuable and must be stored safely. So the design treats the two flows very differently: fast and forgetful for locations, careful and permanent for trips."),
        ("h", "The API"),
        ("l", [
            "Driver: send location (driver id, position, time). Go online or offline. Accept or decline an offer.",
            "Rider: ask for a quote (pickup, destination) and get a price. Confirm the ride and get a trip id. Cancel.",
            "Both: get trip status and the other side's position.",
            "Confirm uses a request id supplied by the app, so a double tap cannot create two trips. See the api-and-services page on idempotency.",
        ]),
        ("h", "The data"),
        ("t", ["Store", "Holds", "Why this kind"], [
            ("Geo index, in memory", "latest position of each driver, grouped by map cell", "changes 250,000 times a second and old values are useless, so memory, not disk"),
            ("Trip database", "every trip, its state, price, times", "must never be lost, so replicated and written to disk; see the replication and sharding page"),
            ("Event log", "history of locations and state changes", "for replays, audits and later analysis, written asynchronously"),
        ]),
        ("h", "The simple version"),
        ("f", d_ub_overview),
        ("p", "Drivers send locations to a location service that keeps the latest per driver in a geo index. A rider's request goes to a trip service. It asks matching for a driver, asks pricing for a fare, and stores the trip. A push channel tells drivers about offers. Every box except the trip database can be rebuilt from fresh data within seconds, which makes recovery easy."),
        ("h", "Hard part 1: the geo index"),
        ("f", d_ub_grid),
        ("p", "The question is: which free drivers are within a short distance of this point? Checking all 1 million drivers for every request would be far too slow. The usual fix is to cut the map into cells. A grid of squares works. A geohash is a popular version: it turns a position into a short piece of text where nearby places share the same beginning, so a cell is just a key. Each cell holds a list of the drivers inside it. To find nearby drivers, look in the rider's cell and the cells around it, then sort what you find by true distance."),
        ("p", "Cell size is a trade-off. Large cells mean few lookups but many drivers to sort. Small cells mean few drivers each but many cells to search in a sparse area. A common answer is cells of about a kilometre, and smaller cells in dense cities. A driver who crosses a cell edge leaves one list and joins another. Because the index is in memory and sharded by cell, it can be rebuilt in seconds from the next round of location updates."),
        ("h", "Hard part 2: matching"),
        ("p", "Matching picks a driver. A simple, good first version is: take the nearest few free drivers, offer the trip to the best one for a short time (about 10 seconds), and if they ignore it or decline, offer it to the next. Never offer one driver two trips at once: marking a driver as offered must be a single, atomic step, meaning it either happens completely or not at all, so two requests cannot both claim the same driver. Better versions look at estimated pickup time by road rather than straight-line distance, and assign several riders and drivers together so that the whole area does better, not just one rider."),
        ("h", "Hard part 3: the trip state machine"),
        ("f", d_ub_states),
        ("p", "A state machine is a list of the states something can be in and the moves allowed between them. A trip is requested, then matching, then accepted by a driver, then the driver arrives, then the trip is in progress, then completed. It can also be cancelled or expire. Only listed moves are allowed. So a trip cannot go from completed back to matching. Each move is written to the trip database before anyone is told. If a server crashes, another one reads the saved state and carries on. Moves are guarded by the current state: accept only works if the state is matching, which also stops the same accept arriving twice."),
        ("h", "Surge pricing, in plain words"),
        ("p", "When many more people want rides than there are drivers in an area, riders wait a long time. Surge pricing raises the fare in that area. The higher price does two things: some riders decide to wait or walk, and drivers are drawn into the area. The system counts requests and free drivers per cell over the last few minutes, and turns the ratio into a multiplier. It smooths the number so prices do not jump from one block to the next, and it shows the price before the rider confirms so nobody is surprised. Pricing should be a separate service with its own cap, so a bug there cannot charge a rider an absurd amount."),
        ("h", "When a driver or rider drops"),
        ("l", [
            "A driver loses signal mid-trip: the trip continues. The app keeps recording positions and uploads them when the signal returns. The fare uses the route, not live updates.",
            "A driver goes quiet before accepting: the offer times out and moves to the next driver. The driver is marked offline if no location arrives for about 30 seconds.",
            "A driver cancels after accepting: the trip goes back to matching with a priority bump, and the rider is told.",
            "A rider goes offline: the trip continues, notifications wait in a queue and arrive later.",
            "The rider's app crashes after confirming: reopening the app asks the trip service for the active trip, so the app never needs to remember it.",
        ]),
        ("h", "Failure, graceful degradation and what breaks first"),
        ("f", d_ub_degrade),
        ("p", "Graceful degradation means that when a part fails, the product gets simpler instead of stopping. The rule is to protect trips already in progress first, because there is a real person in a real car. New requests can be slower or queued. The nicest features, such as exact arrival times and a smooth moving car on the map, go first. The geo index is the part most likely to be stressed. Its failures are mild, because stale positions only make matching a little worse, and it recovers from new updates. The trip database failing is the serious case, so it is replicated, and trips write to a primary with a copy kept ready to take over. See the reliability page."),
        ("h", "Trade-offs"),
        ("t", ["Choice", "One side", "Other side"], [
            ("Location update rate", "more often means a smoother map and better matches", "more traffic, battery and cost; every 4 seconds is a compromise"),
            ("Cell size", "small cells give accurate search", "more cells to search where drivers are few"),
            ("Offer to one driver or many", "one at a time is fair and simple", "many at once is faster but wastes drivers' time"),
            ("Memory or disk for locations", "memory is fast and cheap enough for the latest value", "memory is lost on crash, so history goes to a log"),
            ("Nearest driver or best overall match", "nearest is simple", "best overall uses more compute and is harder to explain"),
        ]),
        ("h", "Check yourself"),
        ("l", [
            "Why is it fine to lose location updates but not trips?",
            "How does the design stop two riders from getting the same driver at the same moment?",
            "A driver sits exactly on the edge between two cells. How does a search still find them?",
            "What does a rider see if the pricing service is down?",
        ]),
    ],
)


MYKAFKA = dict(
    slug="mykafka",
    title="MyKafka: a distributed log",
    summary="A log you only add to, split into partitions and copied for safety, that many readers can follow at their own pace.",
    group=GROUP, order=30,
    blocks=[
        ("p", "A distributed log is a place where programs write events and other programs read them later, in order, as many times as they like. It is the backbone behind many systems: orders flowing to billing, clicks flowing to analytics, changes flowing from a database to a search index. The queues page covered the general idea of passing work between programs. This page builds the harder version: a log that is fast, stores data for days, and survives machines dying."),
        ("h", "Requirements and out of scope"),
        ("l", [
            "Producers append records (small messages, a key and a value) to a named topic. A topic is one stream of related records, such as all order events.",
            "Many independent consumers read the same records, each at its own pace, and can read again from an earlier point.",
            "Records are kept for a set time, for example seven days, whether or not they have been read.",
            "Throughput of hundreds of thousands of records a second, and no loss when one machine fails.",
            "Out of scope: complex routing, per-message priorities, delayed delivery, and a full stream-processing engine.",
        ]),
        ("h", "The estimate, with the assumptions shown"),
        ("t", ["Item", "Assumption or working", "Result (about)"], [
            ("Write rate", "500,000 records a second, 1 KB each", "about 500 MB a second in"),
            ("Retention", "7 days, which is 604,800 seconds", "about 300 TB of data before copies"),
            ("Copies", "3 copies of everything", "about 900 TB on disk"),
            ("Readers", "each record read by about 3 different consumer groups", "about 1.5 GB a second out"),
            ("Machines", "each machine holds about 30 TB and handles about 100 MB a second of writes", "about 30 machines for storage, about 5 for writes; storage decides"),
        ]),
        ("p", "Storage, not speed, decides the size of the cluster here. That is typical for a log that keeps data for days. Cutting retention from seven days to one cuts the cluster to about a seventh."),
        ("h", "The API"),
        ("l", [
            "Produce: send records to a topic, optionally with a key. The reply says which partition and which offset each record got, once it is safe.",
            "Fetch: ask for records from a given offset in a given partition, up to a size limit.",
            "Commit offset: a consumer group saves how far it has read in each partition.",
            "Join group: a consumer says which group it belongs to and which topic it wants; the group is told which partitions are its own.",
        ]),
        ("h", "The data: an append-only log"),
        ("f", d_kf_log),
        ("p", "Append-only means records are only ever added at the end, never changed or removed from the middle. Each record gets an offset, which is just its position number in the log: 0, 1, 2 and so on. A reader remembers one number, the offset it has read up to. Because records never move, many readers can read the same log without disturbing each other, and a reader that fell behind can catch up, or go back and replay."),
        ("h", "Why it is fast"),
        ("p", "Disks, including modern ones, are much faster at reading and writing in one long straight run than at jumping around. A log write is always at the end of a file, so it is sequential. Reads usually continue from where the last read stopped, so they are sequential too. The operating system also keeps recently used file data in memory, called the page cache, so a reader that is close to the end of the log is often served from memory without touching the disk. Records are sent in batches and can be sent from the file to the network without being copied through the program. None of this needs a clever data structure. The speed comes from choosing an access pattern that disks are good at."),
        ("h", "Hard part 1: partitions and ordering"),
        ("f", d_kf_partitions),
        ("p", "One log on one machine has a limit. A topic is therefore cut into partitions, each its own log, spread over many machines. A producer picks a partition by hashing the key, so records with the same key always go to the same partition. That is why all events about one order stay in order. See the consistent hashing page for a related way of spreading keys."),
        ("p", "The guarantee is narrow and important: order is kept only within a partition. Two records in different partitions may be read in either order. If you need global order, you must use one partition and accept that it limits throughput to one machine. Most designs pick a key so that the things that must stay in order, for example one customer, share a partition. This is the central trade-off of a log: more partitions mean more speed and less ordering."),
        ("h", "Hard part 2: consumer groups"),
        ("f", d_kf_groups),
        ("p", "A consumer group is a set of programs that share the work of reading a topic. Each partition is given to exactly one reader in the group at a time. Three partitions and three readers means one each. If a reader dies, its partitions are handed to the others, which is called a rebalance. A second group, say one that feeds search, reads the same records independently and keeps its own offsets. So the log supports both sharing work and broadcasting. One consequence: a group can use at most as many readers as there are partitions, so choosing the number of partitions early matters."),
        ("h", "Hard part 3: replication and leader election"),
        ("f", d_kf_replica),
        ("p", "Each partition is copied to several machines, here three. One copy is the leader. All writes and reads for that partition go to the leader, and the other copies, the followers, keep copying from it. Followers that are keeping up are called in sync. When a write is sent, the leader replies that it is safe only after the in-sync followers have it, so losing one machine loses nothing that was confirmed. See the replication and sharding page for the general idea."),
        ("p", "Leader election means choosing a new leader when the old one dies. A small controller notices the missing machine and picks a new leader from the in-sync followers. It must pick an in-sync follower, because a lagging one is missing records and would silently lose them. If no in-sync copy is left, you must choose between waiting (the partition is unavailable) and picking a lagging copy (some confirmed records are lost). That is the consistency versus availability choice described on the consistency and CAP page, and it should be a setting you choose on purpose. The controller itself needs a reliable place to keep its decisions, which is the same problem the key-value store page solves with agreement among several machines."),
        ("h", "At-least-once versus exactly-once"),
        ("f", d_kf_delivery),
        ("p", "Delivery semantics describe what happens when something crashes. At-most-once means a record is never repeated but can be lost: save the offset first, then work. At-least-once means a record is never lost but can be repeated: do the work first, then save the offset. A crash between the two steps shows the difference. At-least-once is the usual default because losing data is worse than repeating it."),
        ("p", "Exactly-once, in practice, is at-least-once plus a safe repeat. Either make the work idempotent, meaning doing it twice has the same effect as once (for example, store the record id and skip one you have seen), or write the result and the new offset together as one atomic step. Producers can also repeat a send after a timeout, so the log can give each producer an id and a sequence number and drop duplicates on its side. Exactly-once is real, but only inside a boundary where these tricks are applied. Anything outside the boundary, such as sending an email, still needs its own protection against repeats."),
        ("h", "Retention"),
        ("p", "A log is not a queue where a record disappears once read. Records stay until they are old enough or the log is large enough, and then whole old segments of the file are deleted at once, which is cheap. A second mode, compaction, keeps only the latest record for each key and is useful for a log that holds the current value of each thing. Longer retention lets a new consumer replay history and lets a buggy consumer be fixed and rerun, but costs disk. See the estimate: retention is the biggest lever on cluster size."),
        ("h", "Failure and what breaks first"),
        ("l", [
            "A follower dies: the leader drops it from the in-sync set and continues. When it returns it catches up and rejoins.",
            "The leader dies: the controller elects a follower. Producers and consumers retry against the new leader. Expect a pause of a few seconds.",
            "A consumer dies: its partitions move to the rest of the group, which resumes from the last saved offset. Records after that offset are read again, so the work must tolerate repeats.",
            "A consumer is slow: it falls behind, called lag. Nothing is lost while the data is still retained. Watch lag, and add readers up to the number of partitions.",
            "A disk fills: the machine stops accepting writes. This is usually what breaks first, so alert on free space well before it is full.",
            "One key is very busy: one partition carries more load than the others, called a hot partition. Choose keys that spread evenly.",
        ]),
        ("h", "Trade-offs"),
        ("t", ["Choice", "One side", "Other side"], [
            ("Number of partitions", "more partitions mean more parallel readers and writers", "more files, slower leader election, weaker ordering"),
            ("Wait for all copies", "safest, nothing confirmed is lost", "slower writes, and stalls if a copy is slow"),
            ("Wait for the leader only", "fast", "a leader crash can lose recent records"),
            ("Retention length", "long gives replay and recovery", "costs disk"),
            ("At-least-once or exactly-once", "at-least-once is simple", "exactly-once needs safe repeats and care"),
        ]),
        ("h", "Check yourself"),
        ("l", [
            "Two events about the same customer arrive in different partitions. What can go wrong, and how do you prevent it?",
            "A consumer processes a record, then crashes before saving its offset. What happens on restart, and how do you make that safe?",
            "You have 6 partitions and add a 7th reader to a group. What does the 7th reader do?",
            "Why must a new leader come from the in-sync followers?",
        ]),
    ],
)

PAGES = [MYYOUTUBE, MYUBER, MYKAFKA]
