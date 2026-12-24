"""One line drawing per stage (local image generator). python3 art.py [name ...] regenerates the named ones."""
import os, subprocess, sys
D = os.path.dirname(os.path.abspath(__file__))
STYLE = ", black and white line drawing, IELTS textbook diagram illustration, clean thin outlines, light grey shading, single centred subject, plain white background, no text, no letters, no frame"
# diagram -> [(file, label, scene)]
DIAGRAMS = {
 "oj": ("How orange juice is produced", [
  ("oj1", "Oranges picked", "an orange tree with a ladder and a basket full of picked oranges"),
  ("oj2", "Transported to factory", "a truck loaded with oranges driving towards a factory building"),
  ("oj3", "Washed", "oranges on a conveyor belt under water spray nozzles"),
  ("oj4", "Squeezed (peel used for animal feed)", "an industrial juice squeezing machine with oranges going in, juice pouring into a tank and peels falling into a bin"),
  ("oj5", "Juice pasteurised", "a stainless steel pasteurising tank with pipes and a thermometer"),
  ("oj6", "Poured into cartons", "a filling machine pouring juice into a row of blank cartons on a conveyor belt"),
  ("oj7", "Delivered to shops", "a delivery truck parked in front of a small shop with boxes of cartons")]),
 "paper": ("How paper is recycled", [
  ("pa1", "Used paper collected", "a recycling bin full of old newspapers and cardboard"),
  ("pa2", "Sorted", "gloved hands sorting waste paper on a conveyor belt into two piles"),
  ("pa3", "Soaked in water", "a large open tank of water with sheets of paper floating in it"),
  ("pa4", "Beaten into pulp", "an industrial vat with rotating blades mashing wet paper into pulp"),
  ("pa5", "Poured into trays", "a bucket pouring thick wet pulp into a flat shallow tray"),
  ("pa6", "Pressed", "two large heavy rollers pressing a wet sheet of paper"),
  ("pa7", "Dried", "sheets of paper hanging on a line to dry under the sun")]),
 "water": ("The water cycle", [
  ("wa1", "Sun heats the sea", "a bright sun shining on sea waves"),
  ("wa2", "Water evaporates", "sea waves with wavy vapour arrows rising upwards from the surface"),
  ("wa3", "Vapour cools: clouds form", "large fluffy clouds forming in the sky above small mountains"),
  ("wa4", "Rain falls", "a dark cloud with heavy rain falling on hills"),
  ("wa5", "Rivers flow to the sea", "a river winding from mountains down to the sea, seen from above at an angle")]),
 "fly": ("The life cycle of a butterfly", [
  ("bf1", "Egg", "a single leaf with a cluster of small round butterfly eggs, close up"),
  ("bf2", "Caterpillar", "a caterpillar eating a leaf, close up"),
  ("bf3", "Chrysalis", "a butterfly chrysalis hanging from a twig, close up"),
  ("bf4", "Adult butterfly", "an adult butterfly with open wings")]),
 "choc": ("How chocolate is made", [
  ("ch1", "Cocoa pods harvested", "cocoa pods growing on the trunk of a cacao tree, one being cut with a knife"),
  ("ch2", "Beans removed", "a cocoa pod cut open in half showing the cocoa beans inside"),
  ("ch3", "Fermented", "a large wooden box of cocoa beans covered with banana leaves"),
  ("ch4", "Dried in the sun", "cocoa beans spread on a flat tray on the ground under a shining sun"),
  ("ch5", "Transported to factory", "a truck loaded with sacks driving towards a factory building"),
  ("ch6", "Roasted", "an industrial rotating drum roaster with flames underneath and beans inside"),
  ("ch7", "Shells removed", "a winnowing machine separating cocoa beans from broken shells"),
  ("ch8", "Ground into paste", "a stone grinding machine turning beans into thick paste"),
  ("ch9", "Mixed with sugar and milk", "a mixing vat with a paddle, a sack of sugar and a jug of milk beside it"),
  ("ch10", "Poured into moulds", "liquid chocolate pouring from a nozzle into a chocolate bar mould"),
  ("ch11", "Cooled and wrapped", "wrapped blank chocolate bars on a conveyor belt")]),
 "brick": ("How bricks are made", [
  ("br1", "Clay dug", "a mechanical digger digging clay from the ground"),
  ("br2", "Passed through metal grid", "lumps of clay falling through a metal grid sieve"),
  ("br3", "Mixed with sand and water", "a mixer with a pile of sand and a water pipe pouring into it"),
  ("br4", "Shaped in moulds", "rectangular wooden brick moulds filled with wet clay"),
  ("br5", "Dried", "rows of raw bricks on shelves inside a drying oven"),
  ("br6", "Fired in a kiln", "a brick kiln with fire burning inside and bricks stacked in it"),
  ("br7", "Cooled", "a stack of bricks in a cooling chamber with cool air arrows"),
  ("br8", "Packaged", "a pallet of bricks wrapped with straps"),
  ("br9", "Delivered", "a flatbed truck carrying pallets of bricks")]),
 "honey": ("How honey is produced", [
  ("ho1", "Bees collect nectar", "a honey bee collecting nectar from a flower, close up"),
  ("ho2", "Nectar carried to the hive", "bees flying towards a wooden beehive"),
  ("ho3", "Stored in honeycomb", "bees on a honeycomb with hexagonal cells, close up"),
  ("ho4", "Water evaporates", "a honeycomb with open cells and wavy vapour lines rising from it"),
  ("ho5", "Cells sealed with wax", "a honeycomb with its cells covered by smooth wax caps, close up"),
  ("ho6", "Beekeeper removes frames", "a beekeeper in a protective suit lifting a wooden frame out of a beehive"),
  ("ho7", "Honey extracted", "a metal drum honey extractor with a handle and a frame inside"),
  ("ho8", "Filtered", "honey pouring through a sieve into a bucket"),
  ("ho9", "Poured into jars", "honey pouring from a tap into a row of blank glass jars")]),
 "tea": ("How black tea is produced", [
  ("te1", "Leaves picked", "a hand picking tea leaves from a tea bush, with a basket"),
  ("te2", "Withered", "tea leaves spread on long flat racks to wilt"),
  ("te3", "Rolled", "a rolling machine with a round drum crushing and rolling tea leaves"),
  ("te4", "Left to oxidise", "shallow trays of dark tea leaves resting on shelves in a room"),
  ("te5", "Dried with hot air", "a drying machine blowing hot air arrows over tea leaves on a belt"),
  ("te6", "Sorted by size", "stacked sieves of different sizes separating dry tea leaves"),
  ("te7", "Packed", "blank boxes of tea being filled on a packing table")]),
}
if __name__ == "__main__":
    for _, stages in DIAGRAMS.values():
        for n, label, scene in stages:
            out = os.path.join(D, n + ".png")
            if (n not in sys.argv[1:]) if sys.argv[1:] else os.path.exists(out): continue
            r = subprocess.run([os.path.expanduser("~/bin/ImageGen/imagegen"), scene + STYLE, out, "512", "512", os.environ.get("SEED", "5")],
                               env=dict(os.environ, HF_HUB_OFFLINE="1"), capture_output=True, text=True)
            print(n, "ok" if os.path.exists(out) else r.stderr[-400:], flush=True)
