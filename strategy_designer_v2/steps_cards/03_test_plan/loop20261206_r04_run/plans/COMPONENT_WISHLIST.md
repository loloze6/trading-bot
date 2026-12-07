# Component wish list

One block per idea that needs components the catalogue does not have.

## 107-02_climax-volume-quick-normalisation_1d
- Component: ClimaxNormalisationSpeedGraded: for the climax bar j chosen as in `ClimaxVolumeFadeComponent` (volume, low and close columns; volume[j] at least 2x its prior 20-bar mean; closes since j at or above low[j]), the minus slope of ln(volume[k] / mean of the 20 volumes before k) from j to the first bar k where that ratio is at or below 1, and 0 before volume has returned; continuous in the volumes and larger the faster volume falls back to its average | measures: comparison
