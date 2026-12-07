# Final Project Dress-Up Game

## Demo 
Demo Video: https://youtu.be/swS801NrOnM

## GitHub Repository: 
GitHub Repo: https://github.com/D1NGYD0GG0/final-project-dress-up-game-D1NGYD0GG0

## Description
You can style a paper-doll character by mixing hairstyles, hats, tops, bottoms and shoes, then recoloring each piece from a palette. There's a randomize button to select random clothes / colors. All of the artwork is drawn in code with basic shapes, so the project runs without any image files.

The most deliberate design decision was to draw every part of the character in code using basic shapes instead of loading image files. This keeps the project to a single script with no assets to download or manage, and it makes the game easy to extend. Each clothing style is a small drawing function, and the character is built in layers from back to front: hair, body, head, bottoms, shoes, tops and hats. Because the styles and palettes live in one file, adding a new hairstyle or garment takes only a few lines. The game state is also kept separate from the drawing code, so the interface and the artwork can change independently.

There are several directions for future development. The most obvious upgrade is replacing the shape-based drawings with sprite artwork, which would make the characters far more expressive while keeping the same layering approach. Other possible improvements include drag-and-drop clothing, an option to save a finished outfit as an image, and a larger wardrobe with more categories such as accessories and backgrounds. Longer term, the game could add goals or themed challenges, such as dressing for a particular occasion, or unlock new items as the player progresses.
