# Week 1 Findings: Global Life Expectancy Analysis

Below are the key insights derived from the SQL analysis of the WHO Life Expectancy dataset (2000–2015). These findings focus not just on the raw numbers, but on what they mean for global public health.

### 1. The Wealth-Health Paradox
**Finding:** Countries with the highest alcohol consumption (typically wealthy, developed nations) actually exhibit the highest life expectancies, rather than lower ones.
**Interpretation:** This is a classic example of confounding variables. It does not mean alcohol extends life; rather, wealthier nations have the superior healthcare infrastructure, nutrition, and resources required to offset lifestyle risks, masking the negative impacts of alcohol.

### 2. The Education-Longevity Link
**Finding:** There is a clear positive correlation between a country's average years of schooling and its average life expectancy.
**Interpretation:** Higher education levels often correlate with higher income and better health literacy. Educated populations are more likely to understand health risks, seek preventative care, and afford better nutrition, all of which directly contribute to longer lifespans.

### 3. The Developed vs. Developing Divide
**Finding:** The average life expectancy in "Developed" nations is significantly higher than in "Developing" nations (roughly 79 years versus 67 years). 
**Interpretation:** This stark gap highlights the massive global inequality in healthcare access and living standards. A country's economic classification remains a primary predictor of how long its citizens will live.

### 4. The Impact of Immunization
**Finding:** Countries with low immunization coverage (e.g., Polio coverage below 50%) consistently fall into the lowest tiers for global life expectancy.
**Interpretation:** This demonstrates the critical importance of public health infrastructure. Preventable diseases continue to be a major driver of mortality in regions where vaccination programs are underfunded or inaccessible.

### 5. The Danger of Missing Data
**Finding:** An initial query for the "Bottom 10 countries by life expectancy" returned countries like Monaco and San Marino, which actually have very high life expectancies.
**Interpretation:** This occurred because those small nations had missing (NULL) data in the dataset. It highlights a crucial data analytics lesson: failing to clean and filter missing values can completely distort the narrative and lead to false conclusions.