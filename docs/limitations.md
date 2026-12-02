# System Limitations — KrishiAI (Review-2 Milestone)

## Technical Scope Boundaries
1. **Decision Support Nature**: KrishiAI provides computer vision classification and agronomic risk estimation for decision support. It is not a legal or certified replacement for licensed agricultural extension officers or agronomists.
2. **Hardware Exclusions**: In accordance with specification rules, physical hardware (drones, IoT sensors, GPS microcontrollers, agricultural machinery) is excluded from this software-only project.
3. **Dataset Coverage**: The Review-2 milestone focuses on 8 core crop disease and health categories (Tomato, Potato, Corn). Additional crop taxonomies are reserved for the final project milestone.
4. **Local CPU Environment**: The model executes inference on CPU (`torch.device('cpu')`). GPU acceleration can be enabled automatically when CUDA hardware is available.
