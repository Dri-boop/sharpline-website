# Service pages (SEO session). Built by tools/build_areas.py.
# SERVICES lists every service page: /<slug>/. KITCHENS[None] is the main page (/kitchens/). A suburb key builds /areas/<slug>/kitchens/.
# Only add a suburb when Search Console shows real "kitchen ... <suburb>" searches, and give it its own
# text, photos and questions: near-identical service + suburb pages can hurt the whole site.
# Photos are captioned from the home page, so a suburb is shown only where the job's location is confirmed.

KITCHENS = {
  None: dict(
    title="Kitchen Renovations & Custom Kitchens Cape Town | Sharpline",
    description="Custom kitchens in Cape Town, designed around your space and built in our Maitland workshop. "
                "Free site visit, scale drawing and a written fixed-price quote.",
    lede="New kitchens and refits, drawn to scale, built in our Maitland workshop and fitted by the same team.",
    photos=["kitchen-01", "kitchen-36", "kitchen-04", "kitchen-15", "kitchen-29", "kitchen-03",
            "kitchen-11", "kitchen-14", "kitchen-25"],
    heading="What we can build",
    points=[
      ("Cabinets", "Base units, wall units and tall pantries, made to your measurements so there are no odd gaps."),
      ("Islands & counters", "Islands and breakfast counters with storage, seating or space for a hob."),
      ("Sculleries & laundry", "A separate place for the sink, washing machine and extra storage."),
      ("Kitchenettes", "Small kitchens for flats, studios and backyard units, with tall units to save floor space."),
      ("Tops", "Laminate or timber tops. Stone and quartz are quoted separately, so you can compare."),
      ("Refits", "New doors, tops or extra units when the layout you have still works."),
    ],
    faqs=[
      ("How much does a new kitchen cost?",
       "It depends on the size, the tops and the finishes. We measure your kitchen and give you a written, itemised quote. Once you accept it, the price is fixed."),
      ("Do you design the kitchen too?",
       "Yes. We talk through how you use the room, measure it, and draw the layout to scale before anything is cut."),
      ("Do you handle plumbing and electrical work?",
       "Yes, through trusted partners. It is listed separately on your quote."),
      ("Will you remove the old kitchen?",
       "Yes, if you need it. Removal of old units is quoted separately."),
      ("How long does a kitchen take?",
       "It depends on the size and the materials. Your written quote includes the timeline."),
    ]),

  "durbanville": dict(
    title="Kitchen Renovations in Durbanville | Sharpline",
    description="Kitchen renovations in Durbanville: islands, sculleries and family kitchens designed and built to fit. "
                "Free site visit, scale drawing, written fixed-price quote.",
    lede="Family kitchens with islands, sculleries and proper pantry space, designed with you and built to fit your home.",
    photos=["kitchen-01", "kitchen-03", "kitchen-30", "kitchen-25", "kitchen-12", "kitchen-07"],
    heading="Planning a kitchen in Durbanville",
    points=[
      ("Open-plan living", "In an open-plan home the kitchen is always on show. We line up the island, tall units and finishes with the living area, and leave enough room to walk around when people are over."),
      ("A scullery that works", "If you have a scullery, the sink, dishwasher and everyday mess can go there. If you don't, part of a garage wall or passage can sometimes become one. We check this at the site visit."),
      ("Working in an estate", "Tell us your estate's rules on contractors, deliveries and working hours before we start, and we plan the installation around them."),
    ],
    faqs=[
      ("Can you add an island to my Durbanville kitchen?",
       "Often, yes. We measure first to make sure doors and drawers can open and people can pass comfortably. If the space is too tight, a breakfast counter may work better."),
      ("Can I see the design before you build it?",
       "Yes. You get a layout drawing, and nothing is cut until you are happy with it."),
      ("Can you match the kitchen to our built-in cupboards?",
       "Yes. We can use the same colour, handles and door style, so the rooms look like they belong together."),
    ]),

  "bellville": dict(
    title="Kitchen Renovations in Bellville | Sharpline",
    description="Kitchen renovations in Bellville for homes, flats and rentals. Hard-wearing cabinets made to size, "
                "free site visit and a written, itemised, fixed-price quote.",
    lede="Hard-wearing kitchens for family homes, flats and rental properties, made to size in our workshop.",
    photos=["kitchen-14", "kitchen-23", "kitchen-16", "kitchen-05", "kitchen-27", "kitchen-18"],
    heading="Which kitchen suits your place?",
    points=[
      ("Family homes", "Older kitchens often have closed-off corners and too little counter. An L or U shape with tall units on one side usually gives you both storage and space to work."),
      ("Flats", "Units up to the ceiling, a tall pantry and one clean run of counter make a narrow kitchen feel bigger. We check lift and stair access before we build, so everything fits through."),
      ("Rentals", "We keep it simple: durable boards, solid hinges and plain fronts that are easy to clean and easy to replace later if one gets damaged."),
    ],
    faqs=[
      ("Can you replace only the doors and tops?",
       "Yes, if the cabinets are still solid and dry. We check them at the site visit and tell you honestly if a refit is worth it."),
      ("Can you fit a kitchen between tenants?",
       "Yes. The units are built in the workshop first, which keeps the time on site short. Tell us your dates and we plan around them."),
      ("Is there a guarantee on the kitchen?",
       "Yes. Our workmanship has a 12-month guarantee."),
    ]),
}

# One entry per service. "own" = photo categories that make a suburb show up under "Where we've done this".
# "pages" holds the main page under None; only kitchens also have suburb pages.
SERVICES = {
  "kitchens": dict(label="Kitchens", h1="Kitchen renovations in", kind="Kitchen renovation", cta="Get a kitchen quote",
    gallery="Kitchens we've built", questions="Kitchen questions", photo_cta="Send a photo of your kitchen",
    own=("kitchen-",), pages=KITCHENS),

  "built-in-cupboards": dict(label="Built-in cupboards", h1="Built-in cupboards in", kind="Built-in cupboards and wardrobes",
    cta="Get a cupboard quote", gallery="Cupboards we've built", questions="Cupboard questions",
    photo_cta="Send a photo of the wall", own=("wardrobe-",), pages={None: dict(
    title="Built-in Cupboards & Wardrobes Cape Town | Sharpline",
    description="Built-in cupboards and wardrobes in Cape Town, made to fit your wall from floor to ceiling. Sliding or hinged "
                "doors. Free site visit, written fixed-price quote.",
    lede="Wardrobes and cupboards made for your wall, not for a showroom. Sliding or hinged doors, with the inside planned around what you own.",
    photos=["wardrobe-13", "wardrobe-02", "wardrobe-04", "wardrobe-01", "wardrobe-09", "wardrobe-03",
            "wardrobe-14", "wardrobe-05", "wardrobe-12"],
    heading="Choosing your cupboards",
    points=[
      ("Sliding doors", "Best when the bed is close to the cupboard. The doors need no space to swing open."),
      ("Hinged doors", "You see everything at once, and you can hang mirrors or hooks inside the doors."),
      ("The inside", "Tell us how many shoes, dresses, shirts and suitcases you have. We set the rails, shelves and drawers to match."),
      ("Up to the ceiling", "The top section holds what you use once or twice a year, and there is no gap to collect dust."),
      ("Uneven walls", "Old walls and floors are rarely straight. We measure at several points and close the gaps with fitted panels."),
      ("Finishes", "White, wood-look or gloss boards. We bring samples to the site visit."),
    ],
    faqs=[
      ("Sliding or hinged doors: which is better?",
       "If you have less than about a metre in front of the cupboard, sliding is usually easier to live with. With more space, hinged doors give you better access."),
      ("Can you change only the inside of my cupboard?",
       "Yes. If the frame is still solid, we can add shelves, drawers and rails, or fit new doors."),
      ("Can you build around a sloped ceiling or a beam?",
       "Yes. This is where made-to-fit cupboards help most. We cut the panels to follow the shape."),
      ("Do I need to empty the room first?",
       "Clear the wall and a working area in front of it. We clean up when the job is done."),
    ])}),

  "doors": dict(label="Doors & garage doors", h1="Garage doors & front doors in", kind="Garage door and door installation",
    cta="Get a door quote", gallery="Doors and gates we've fitted", questions="Door questions",
    photo_cta="Send a photo of your door", own=("doors-",), pages={None: dict(
    title="Garage Doors & Front Doors Cape Town | Sharpline",
    description="Garage doors, front doors, stable doors and gates in Cape Town, made to size and fitted by our team. "
                "Aluminium, glass or timber. Written fixed-price quote.",
    lede="Garage doors, front doors, stable doors and gates, made to the size of your opening and fitted by our team.",
    photos=["doors-19", "doors-23", "doors-10", "doors-21", "doors-05", "doors-12",
            "doors-16", "doors-08", "doors-09"],
    heading="Which door do you need?",
    points=[
      ("Garage doors", "Aluminium and glass for light and a modern look, or solid panels for privacy."),
      ("Front doors", "Plain, geometric or with glass panels, with a side panel if the opening is wide."),
      ("Stable doors", "Open the top for air and keep the bottom closed for children and pets."),
      ("Matching sets", "A garage door and a side door in the same style, so the front of the house looks planned."),
      ("Gates & enclosures", "Slatted gates, security gates and closed-in patios."),
      ("Refinishing", "A good timber door is worth saving. We sand it and give it a new finish."),
    ],
    faqs=[
      ("Aluminium or timber?",
       "Aluminium needs very little care and handles sea air well. Timber looks warmer but needs a new coat of finish from time to time. We help you choose for your side of the house."),
      ("Can people see through a glass garage door?",
       "Clear glass shows what is inside. Tinted or frosted glass gives more privacy."),
      ("My opening is not a standard size. Is that a problem?",
       "No. We measure the opening and make the door to fit it."),
      ("Can you repair a door that sticks or leaks?",
       "Often, yes. Send a photo of the door and the frame. If the frame is the problem, we will tell you."),
    ])}),

  "decks": dict(label="Decks", h1="Timber decks in", kind="Timber deck building", cta="Get a deck quote",
    gallery="Decks we've built", questions="Deck questions", photo_cta="Send a photo of the space",
    own=("outdoor-",), pages={None: dict(
    title="Timber Decks Cape Town: Pool & Roof Decks | Sharpline",
    description="Hardwood pool decks, roof decks and hot-tub surrounds in Cape Town, built for sun, water and wind. "
                "Free site visit and a written fixed-price quote.",
    lede="Hardwood decks for pools, roof terraces and hot tubs, built to handle Cape Town's sun, wind and salt air.",
    photos=["outdoor-01", "outdoor-06", "outdoor-04", "outdoor-05", "outdoor-03", "outdoor-07"],
    heading="What makes a deck last",
    points=[
      ("The frame", "Most of a deck's strength is hidden underneath. The frame has to be level, well supported and able to dry."),
      ("Small gaps", "Boards move as they get wet and dry. Even gaps let water run through and give the wood room to move."),
      ("Fixings", "We use stainless fixings, because ordinary screws rust and stain the wood near water."),
      ("Pool decks", "We plan the edge, the steps and access to the pump and pipes before we lay a board."),
      ("Roof decks", "The waterproofing under the deck must stay whole. We plan the frame around it and keep the drains clear."),
      ("Hot tubs", "A timber surround with steps, and a panel that opens so the tub can be serviced."),
    ],
    faqs=[
      ("How often must a deck be sealed?",
       "It depends on sun and use. When water stops forming drops on the wood, it is time to clean and seal it again."),
      ("Can a deck go over old tiles or concrete?",
       "Often, yes, if the base is solid and drains well. We check the height at your doors so water cannot run inside."),
      ("Will the wood turn grey?",
       "Yes, if it is left without a finish. Some people like it. If you want to keep the warm colour, it needs regular sealing."),
      ("Can you fix my old deck instead of replacing it?",
       "If the frame is sound, we can replace bad boards, then sand and seal the rest. We look underneath first."),
    ])}),

  "wooden-floors": dict(label="Wooden floors", h1="Wooden floors in", kind="Wooden floor installation and repair",
    cta="Get a floor quote", gallery="Floors, before and after", questions="Floor questions",
    photo_cta="Send a photo of your floor", own=("floor-",), pages={None: dict(
    title="Wooden Floors Cape Town: Fitting & Repairs | Sharpline",
    description="Wooden floors in Cape Town: new timber, oak herringbone and laminate, plus sanding, sealing and repair of old "
                "boards. Free site visit, written fixed-price quote.",
    lede="New timber, oak herringbone and laminate floors. We also repair, sand and seal the old floor you already have.",
    photos=["floor-04", "floor-05", "floor-03", "floor-09", "floor-08", "floor-06",
            "floor-07", "floor-10", "floor-01"],
    heading="New floor or old floor?",
    points=[
      ("Sand and seal", "If the boards are solid, sanding takes off the old finish and marks, and a new seal protects the wood."),
      ("Repair first", "Soft or bouncy spots usually mean rotten boards or a problem underneath. We open the floor and fix that before anything new goes down."),
      ("New timber", "New boards and skirting for one room or the whole house."),
      ("Herringbone", "Oak blocks laid in a zigzag. It takes longer to lay, because the first row must be perfectly straight."),
      ("Laminate", "A good choice for bedrooms and rentals: quick to fit and easy to clean."),
      ("Skirting & edges", "We finish the edges, doorways and curves, so the floor looks complete."),
    ],
    faqs=[
      ("Can my old wooden floor be saved?",
       "Often, yes. We check how thick the boards still are and look for rot or damp. Then we tell you if sanding is enough."),
      ("Is sanding dusty?",
       "There is some dust. Move furniture and curtains out first, and we clean up at the end."),
      ("When can I walk on a sealed floor?",
       "It depends on the product. We tell you when you can walk on it and when furniture can go back."),
      ("Can you put a wooden floor over tiles?",
       "Laminate can often go over tiles that are flat and firmly fixed. We check the level and the door heights first."),
    ])}),

  "custom-furniture": dict(label="Custom furniture", h1="Custom furniture in", kind="Custom furniture making",
    cta="Get a furniture quote", gallery="Furniture we've made", questions="Furniture questions",
    photo_cta="Send a photo or a sketch", own=("furniture-",), pages={None: dict(
    title="Custom Furniture Cape Town, Made to Size | Sharpline",
    description="Custom furniture made in our Maitland workshop in Cape Town: beds, tables, drawers, bookcases, bars and "
                "restaurant furniture. Send a photo or sketch for a quote.",
    lede="Beds, tables, drawers, bookcases and bars, made to your size in our Maitland workshop. A photo or a rough sketch is enough to start.",
    note="A few of the pieces we have made.",
    photos=["furniture-01", "furniture-03", "furniture-20", "furniture-10", "furniture-02", "furniture-17",
            "furniture-12", "furniture-14", "furniture-05"],
    heading="Made for homes and businesses",
    points=[
      ("Beds", "Storage beds, bunk beds with stair drawers, and headboards with shelves."),
      ("Drawers & bedside tables", "Made to the height and width you need, in pine, painted or both."),
      ("Tables & stools", "Dining, coffee and bar tables, with stools to match."),
      ("Bookcases", "Open shelves or glass doors, for a home or an office."),
      ("Restaurants & cafés", "Tables, counters and bars, made as a matching set."),
      ("Shop counters", "Straight or curved counters, with storage on the staff side."),
    ],
    faqs=[
      ("Can you copy a piece from a photo?",
       "We can make something in the same style, in the size and wood you want. Send the photo and the measurements."),
      ("Which wood do you use?",
       "Often pine, because it is solid and takes paint and stain well. We can quote other timber and boards too."),
      ("Will a big piece fit through my door?",
       "We ask about doors, stairs and lifts first. Large pieces can be made in sections and put together in the room."),
      ("Do you make sets for restaurants?",
       "Yes. Tell us how many people you seat and send a photo or plan of the space."),
    ])}),

  "tv-units": dict(label="TV units", h1="TV units & wall panels in", kind="TV unit and wall panel installation",
    cta="Get a TV unit quote", gallery="TV units and feature walls", questions="TV unit questions",
    photo_cta="Send a photo of your wall", own=("tv-",), pages={None: dict(
    title="TV Units & Wall Panels Cape Town | Sharpline",
    description="Custom TV units and wall panels in Cape Town: floating units, slatted feature walls and fluted fronts, made to "
                "fit your wall. Written fixed-price quote.",
    lede="Floating units, slatted walls and fluted fronts, made to fit your wall and hide the cables.",
    photos=["tv-02", "tv-07", "tv-05", "tv-01", "tv-04", "reno-03"],
    heading="Plan your TV wall",
    points=[
      ("Get the height right", "The middle of the screen should be close to eye level when you sit. We mark it on the wall with you before we build."),
      ("Hide the cables", "Tell us what you plug in: decoder, router, console, soundbar. We leave space, air and a cable route for each one."),
      ("Choose a style", "Floating to keep the floor clear, slatted panels for warmth, a fluted front for softer lines, or classic wall mouldings."),
    ],
    faqs=[
      ("Can a floating unit hold a lot of weight?",
       "It depends on the wall. Brick is strong. For a drywall we look for the frame inside or add support."),
      ("Can you add LED lighting?",
       "Yes. We plan a place for the strip and the power supply. New electrical points are done by an electrician and quoted separately."),
      ("I want a bigger TV later. What should I do now?",
       "Tell us the largest size you may buy. We make the panel and the unit wide enough for it."),
    ])}),

  "attic-conversions": dict(label="Attic conversions", h1="Attic conversions in", kind="Attic conversion",
    cta="Ask about your attic", gallery="One attic, start to finish", questions="Attic questions",
    photo_cta="Send photos of your attic", own=("reno-0",), pages={None: dict(
    title="Attic Conversions Cape Town: Office or Room | Sharpline",
    description="Attic conversions in Cape Town: new joists, a solid floor, panelled walls and a finished room. See one of our "
                "attic offices from start to finish.",
    lede="Turn empty roof space into an office or a quiet room. The photos below show one attic in Rondebosch, from bare roof to finished office.",
    note="An attic office in Rondebosch.",
    photos=["reno-05", "reno-06", "reno-07", "reno-08", "reno-02", "reno-01"],
    heading="What we check first",
    points=[
      ("Head height", "Measure from the ceiling joists up to the highest beam and send us the number. It is the quickest way to know if a room is possible."),
      ("The floor", "Ceiling joists are often made to hold a ceiling, not people. In Rondebosch we added new joists before we laid the floor."),
      ("The roof timber", "Some roofs are full of crossing beams that hold up the tiles. They cannot simply be cut, so the room is planned around them."),
      ("Heat", "A roof gets very hot in summer. Insulation and fresh air belong in the plan from the start."),
      ("Getting up there", "A proper staircase needs space on the floor below. Charles draws it to scale, so you can see what it takes."),
      ("Low sides", "The low edges are good for cupboards and panelled walls, so no space is lost."),
    ],
    faqs=[
      ("Do I need approved plans for an attic room?",
       "Usually, yes, if people will use it as a room. Check with the City or an architect before work starts. An engineer may also need to look at the structure."),
      ("Can I use my attic only for storage?",
       "Yes. A solid floor, a light and a good ladder are a simpler job than a full room."),
      ("Can we live at home during the work?",
       "Most of the work happens above the ceiling, so usually yes. Expect noise, and some dust when the opening is made."),
    ])}),
}
