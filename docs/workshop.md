## Metal threads for printed parts

Fit a heat-set insert after printing, or hide a hex nut inside the part as it prints. Both commands leave editable cuts in your SolidCraft timeline.

## Insert Seats

Select one or more circular rims on the side where the inserts will go. Choose a CNC Kitchen Standard, Short Version or VORON insert and preview the cuts. Automatic sizing matches the nominal thread diameter. For a 3.2 mm clearance hole, select M3 manually.

![An M3 Standard seat before and after heat setting](../assets/workshop/seats.png)

## New in 1.4.0: drill and seat together

Click a flat face in **Hole locations** to place a new hole and its seat. You can mix existing rims and new locations in one operation. Select one new center per face.

For a new M3 Standard location, the default is a 3.4 mm screw hole, 8.7 mm deep, with a 4 mm seat, 6.7 mm deep. Change **Screw hole depth** to suit your part. Keep it deeper than the seat and check the wall thickness before printing.

![Section showing the seat depth and total hole depth](../assets/workshop/new-hole.png)

## Captive Nut Pockets

Cut internal pockets for DIN 934 hex nuts that you drop in during a print pause. Select the hole rims and the flat face that will sit on the print bed. Choose the nut size or let the plugin match it to each hole. When you apply the pockets, SolidCraft saves the selected face for **Send to Slicer**.

For fixed layers, the plugin estimates where to pause using your layer heights. For adaptive layers, it reports the heights at which the pockets close. Check the layer preview in your slicer and add each pause before the first layer that covers the pocket.

![M3 nut enclosed in a 5.90 mm pocket with the pause marked](../assets/workshop/nut-pocket.png)

Illustrations are schematic. Print a test piece to check the fit with your hardware.

## Install

In SolidCraft Desktop 0.53.0 or later, open **File → Plugins…** and select `solidinserts-1.4.0.zip`. Find **Insert Seats** and **Captive Nut Pockets** under **Model → Plugins**.

SolidInserts is an independent MIT-licensed plugin. [Source and instructions](https://github.com/NoOneExceptEnderk/SolidInserts) · [Report an issue](https://github.com/NoOneExceptEnderk/SolidInserts/issues)
