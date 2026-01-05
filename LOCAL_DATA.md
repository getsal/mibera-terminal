# Local Data Assets (Not in Git)

This project references local data assets stored outside the repository:

## `/Users/suzuki/Dev/mibera-dl`

Contains downloaded Mibera NFT images and trait data:

- **Final NFT Images**: 9,989 images (11 NFTs were burned, so 10,000 - 11 = 9,989)
- **Burned NFT Images**: 11 images (still exist locally)
- **Trait Part Images**: Individual trait layers from Mibera Vending Machine
- **Reveal Stage Images**: Historical images from 8-stage reveal process

### Why Not in Git?

- Large binary files (images) are not suitable for Git
- Total size likely exceeds practical repository limits
- Images are publicly available via IPFS (can be re-downloaded)
- Local copy serves as offline reference and analysis convenience

### Accessing Images in Scripts

Scripts in this project may reference `mibera-dl/` for local image analysis. If you clone this repository:

1. **Option A**: Download images yourself to `../mibera-dl/` (sibling directory)
2. **Option B**: Modify scripts to fetch from IPFS directly
3. **Option C**: Use database metadata only (images not required for trait analysis)

### IPFS References

Final NFT images are available at:
- IPFS CID: `bafybeib3qubk5sxdskvzfiamq4dbmqchooqvhpjox7tx3bgfqvg7aalmdm`
- Gateway URL: `https://ipfs.io/ipfs/{CID}/{tokenId}`

Trait part images can be extracted from:
- Mibera Vending Machine (Honeyroad site)
- Contract metadata references
