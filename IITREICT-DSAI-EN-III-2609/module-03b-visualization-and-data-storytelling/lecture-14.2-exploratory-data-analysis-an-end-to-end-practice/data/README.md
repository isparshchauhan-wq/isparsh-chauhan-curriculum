# Palmer Penguins data for this lesson

`penguins_source.csv` is the unmodified 344-record `penguins.csv` from the [Palmer Penguins repository](https://github.com/allisonhorst/palmerpenguins/blob/main/inst/extdata/penguins.csv), released under CC0. Cite: Horst, A. M., Hill, A. P., & Gorman, K. B. (2020), *palmerpenguins: Palmer Archipelago (Antarctica) penguin data*, https://doi.org/10.5281/zenodo.3960218.

`penguins_120.csv` contains the first 40 rows in source order for each species, selected with pandas `source.groupby("species", sort=False, group_keys=False).head(40)`. The original order is retained. No random seed is needed. This purposive subset is not population-representative, and the equal counts were set by selection. No measurements or missing values were invented or modified.

For the shared mass and flipper comparison, the lecture excludes rows missing species, body mass, or flipper length. Of 120 rows, one Adelie record is excluded; 119 remain (39 Adelie, 40 Chinstrap, 40 Gentoo). Five retained records have missing sex, an unused field. The source is preserved unchanged. CSV serialization may change textual representations, but not values.

From the lesson directory, use the prepared Python environment to run `python data/generate_assets.py` and `python data/verify_blocks.py`. The lesson blocks execute cumulatively and save charts to `images/`.
