#!/usr/bin/env python3
"""test_contacts.py -- whose name an email greets, as a regression table.

    python tools/test_contacts.py

Every case is a real row from the live pool (2026-09-17). They fail in two
directions and both matter: a label or a street read as a person ("Hi
Photography,", "Hi Terminal,"), and a real person missed ("Hi team at Taste In
Motion, Inc." while the lead lists Becky Donahue). Exit code 1 on any failure.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import contacts as ct

# (scraped name, email, company, expected clean name)
CLEAN = [
    ("Becky Donahue Executive", "becky@tasteinmotion-com.example", "Taste In Motion, Inc.", "Becky Donahue"),
    ("Producer Katherine Lim", "katherine@nativecontent-com.example", "Native Content", "Katherine Lim"),
    ("Contact Jeffrey Levine", "jlevine@bronsoncanyonpictures-com.example", "Bronson Canyon Pictures", "Jeffrey Levine"),
    ("Cameron Escalante Cameron", "cameron@golden-la.example", "Golden Productions, Inc.", "Cameron Escalante"),
    ("Photography Jana Marx", "jana.marx@stinkfilms-com.example", "Stink Films USA", "Jana Marx"),
    ("Human Resources Amanda", "amanda@example-studio.com", "Example Studio", "Amanda"),
    ("Of Development Anne", "anne@example-studio.com", "Example Studio", "Anne"),
    ("Josephine Douet Controller", "jdouet@example.com", "Example", "Josephine Douet"),
    ("Dmytro Zvarykin E-mail", "dz@example.com", "Example", "Dmytro Zvarykin"),
    ("Film Julie Weitzell", "jweitzell@zoicstudios-com.example", "Zoic Studios", "Julie Weitzell"),
    ("Corwin Carrol New", "corwin@itsgoodtimes-com.example", "Good Times Production and Technology", "Corwin Carrol"),
    ("Office Manager Lasse", "lasse.holzmann@stinkfilms-com.example", "Stink Films USA", "Lasse"),
    ("United States Geno", "info@example.com", "Example", None),
    ("Terminal Ave Vancouver", "info@example.com", "Example", None),
    ("Map Public Relations", "pr@example.com", "Example", None),
    ("Distribution For", "distribution@dharma-production-com.example", "Dharma Productions", None),
    ("Contact For Licensing", "licensing@krattbrothers-com.example", "Kratt Brothers", None),
    ("New Business", "newbusiness@passerine-us.example", "Passerine", None),
    ("Soft White Underbelly", "info@softwhiteunderbelly-org.example", "Soft White Underbelly", None),
    ("Rahul Jain", "rahul@example.com", "Rahul Jain - Business coaching India", "Rahul Jain"),
    ("Tom Segura", "tom@example.com", "Tom Segura", "Tom Segura"),
    ("Sam Kelly Jr", "sam@invisiblecollective-co.example", "Invisible Collective", "Sam Kelly Jr"),
]

# (name, email, company, source, expected greeting)
GREET = [
    ("Becky Donahue", "becky@tasteinmotion-com.example", "Taste In Motion, Inc.", "site_scrape", "Becky"),
    ("Mike Parker", "info@lowbrowstudios-com.example", "Lowbrow Studios", "aicp_directory", "Mike"),
    ("Bryan Buckley", "reception@hungryman-com.example", "Hungry Man, Inc.", "aicp_directory", "Bryan"),
    ("Timothy Ward", "tim@bottlerocket360-com.example", "Bottle Rocket 360, LLC", "aicp_directory", "Tim"),
    ("Matthew N. Wilkinson", "matt@2mpros-com.example", "2M Productions", "aicp_directory", "Matt"),
    ("Qadree Holmes", "q.holmes@quriosityproductions-com.example", "Quriosity Productions LLC", "aicp_directory", "Qadree"),
    ("JJ Adler", "jj@ruckusfilms-com.example", "Ruckus Films", "aicp_directory", "JJ"),
    ("J.P. McMahon", "jp@example.com", "Example Films", "aicp_directory", "J.P."),
    ("Disco Meisch", "disco@hello-liebling-com.example", "Liebling", "site_scrape", "Disco"),
    ("London Faye Butler", "faye@1stavemachine-com.example", "1stAveMachine", "site_scrape", "Faye"),
    ("Matt Van Buren", "vanburensmail@yahoo-com.example", "Spare Parts", "aicp_directory", "Matt"),
    ("Jay Arthur Sterrenberg", "meerkats@meerkatmedia-org.example", "Meerkat Media", "aicp_directory", "Jay"),
    ("Sally Antonacchio", "nyc@theartistscompany-com.example", "The Artists Company", "aicp_directory", "Sally"),
    ("Corwin Carroll", "hello@itsgoodtimes-com.example", "Good Times Production and Technology", "aicp_directory", "Corwin"),
    ("Lasse", "lasse.holzmann@stinkfilms-com.example", "Stink Films USA", "site_scrape", "Lasse"),
    # a name paired with somebody else's mailbox: the mailbox's own first name, or nobody
    ("Cameron Escalante", "kevin@golden-la.example", "Golden Productions, Inc.", "pool:aicp_directory", "Kevin"),
    ("Carrie Callaway", "amy@therepublic-co.example", "The Republic", "pool:site_scrape", "Amy"),
    ("Andre Muir", "andrew@smugglersite-com.example", "SMUGGLER", "aicp_directory", "Andrew"),
    ("Tor Fitzwilliams", "hackett@anonymouscontent-com.example", "Anonymous Content", "site_scrape", None),
    # nobody named: a first-name mailbox is still a person, a surname or a place is not
    (None, "nina@tasteinmotion-com.example", "Taste In Motion, Inc.", "site_scrape", "Nina"),
    (None, "kramer@ironboundfilms-com.example", "Ironbound Films", "site_scrape", None),
    (None, "berlin@radicalmedia-com.example", "Radicalmedia", "site_scrape", None),
    (None, "info@myriadpictures-com.example", "Myriad Pictures", "site_scrape", None),
    (None, "accounting@kfilms-us.example", "K Films, Inc.", "site_scrape", None),
    # a show's name is never a person, even beside the host's own mailbox
    ("Tech Talk With Sanjeev", "techtalk@gmail-com.example", "Tech Talk With Sanjeev", "podcast_rss", None),
    ("Photography Jana Marx", "jana.marx@stinkfilms-com.example", "Stink Films USA", "site_scrape", "Jana"),
]

JUNK = [
    ("%20mail@insigniafilms-com.example", "a URL fragment, not an address"),
    ("firstname@supplyanddemand-tv.example", "a placeholder from the website's template"),
    ("hello@neonzoo-co.example", None),
    ("nmail@insigniafilms-com.example", "a line break read as part of the address"),
    ("ninfo@blackbearpictures-com.example", "a line break read as part of the address"),
    ("nina@tasteinmotion-com.example", None),
    ("not-an-address", "not a well-formed address"),
]


def main():
    bad = 0
    print("-- names read off pages")
    for raw, email, company, want in CLEAN:
        got = ct.clean_name(raw, email, company)
        ok = got == want
        bad += not ok
        print("%s  %-30s -> %r%s" % ("ok  " if ok else "FAIL", raw, got, "" if ok else "  (want %r)" % want))
    print("\n-- who the greeting names")
    for name, email, company, source, want in GREET:
        got = ct.first_name_for(name, email, company, source)
        ok = got == want
        bad += not ok
        print("%s  %-24s %-36s -> %r%s" % ("ok  " if ok else "FAIL", name or "(no name)", email, got,
                                           "" if ok else "  (want %r)" % want))
    print("\n-- addresses that must never be written to")
    for email, want in JUNK:
        got = ct.junk_reason(email)
        ok = got == want
        bad += not ok
        print("%s  %-30s -> %r" % ("ok  " if ok else "FAIL", email, got))
    print("\n%d failure(s)" % bad)
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
