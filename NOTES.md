# Notes

## From the first version to the second

- **The freeze.** The sound code added an undefined delay to the clock and threw an error the first time a past self made a sound. With the sound off that line never ran, so muted tests missed it. Sound calls now check their numbers and an error in them cannot stop the picture.
- **Phones.** A wide screen shows the train in one band. A tall screen cuts it into three strips: engine, platform and dining car; corridor and sleeper; mail van. Crossing between carriages hops to the next strip.
- **What to do.** Help is written on the train itself: HOLD on the door, PUSH on the trunk, LOCKED on the cage. The door opens as soon as somebody stands at the handle. A NEXT YOU button ends a go early.
- **The door.** One thief moving back and forth at the handle could wedge the door alone. Now it takes two.
- **Text.** Every line fits or wraps.
- **The ending.** A win plays back as a film with a close-up for each trick. For that to be true, the moment the door was wedged is stored in the recording.

## From the second version to the third (`index.html`)

People still did not know how to play it. Nothing on the screen said what to do, and the keys were never mentioned.

- A How to play card before the first go, for the device in use, and a question mark that opens it again.
- One yellow arrow and one sentence that say the next thing to do. The game runs the past selves ahead and sees which jobs they already do.
- Held arrow keys walk, and letting go stands still. Before, each press moved the target and the thief kept running.
- A past self keeps what it picked up and delivers what it delivered. Before, a later self could upset an earlier one's errand.
- The key now passes only from a past self to the live one. That is why `plan8.json` no longer wins.

## Still rough

- On a tall screen nothing shows that a strip continues below, apart from the layout.
- In the film, the trunk reads as a dark box.
- The film can be skipped shot by shot. It cannot be paused.
