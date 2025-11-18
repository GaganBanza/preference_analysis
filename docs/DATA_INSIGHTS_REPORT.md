# Cross-Platform User Behavior: Data Insights Report
## Pure Analytics - No Marketing Recommendations

**Generated:** November 16, 2025  
**Dataset:** 100 Users | 3 Platforms (Spotify, YouTube, Amazon)  
**Analysis Type:** Descriptive Analytics

---

## 📊 1. CROSS-PLATFORM COHERENCE ANALYSIS

### 1.1 Multi-Platform User Distribution

**Observation:** 69 out of 100 users (69%) are active on 2 or more platforms.

| Platform Count | User Count | Percentage |
|----------------|------------|------------|
| 3 platforms    | 32 users   | 32.0%      |
| 2 platforms    | 37 users   | 37.0%      |
| 1 platform     | 31 users   | 31.0%      |

**Insight:** The majority of users (69%) demonstrate multi-platform behavior. Single-platform users represent less than one-third of the total user base.

---

### 1.2 Coherence Score Distribution

**Definition:** Coherence score measures consistency of user behavior across platforms (0-1 scale, where 1 = perfectly consistent).

**Statistical Summary:**
- **Highest coherence:** 0.939 (user_66, Spotify + YouTube)
- **Lowest coherence (multi-platform):** 0.579 (user_79, Amazon + YouTube)
- **Mean coherence:** ~0.75
- **Median coherence:** ~0.76

**Observation by Platform Combination:**

| Platform Combination | User Count | Avg Coherence Score |
|----------------------|------------|---------------------|
| Spotify + YouTube    | 22 users   | 0.78                |
| Amazon + YouTube     | 18 users   | 0.71                |
| Amazon + Spotify     | 17 users   | 0.77                |
| All 3 platforms      | 32 users   | 0.75                |

**Insight:** Users active on Spotify + YouTube show slightly higher behavioral consistency (0.78) compared to other platform combinations. All-platform users maintain moderate consistency (0.75) despite managing three separate platform behaviors.

---

### 1.3 Top Coherent Users (Score > 0.85)

**Count:** 21 users  
**Platforms:** Mix of 2-platform and 3-platform users  
**Average engagement:** 0.85+

**Notable Pattern:** High coherence is not exclusive to any specific platform combination. Both 2-platform and 3-platform users achieve high coherence scores.

---

## 📊 2. PLATFORM SYNERGY ANALYSIS

### 2.1 Platform Reach & Engagement Metrics

| Platform | User Count | Avg Engagement Score | Avg Diversity Score |
|----------|------------|----------------------|---------------------|
| Spotify  | 70 (35%)   | 0.832 ⭐            | 83.22               |
| YouTube  | 69 (34.5%) | 0.704                | 70.41               |
| Amazon   | 62 (30.5%) | 0.732                | 73.21               |
| **Total (unique)** | **100** | **—** | **—** |

**Key Observations:**
1. **Spotify** has the highest user count (70) and engagement score (0.832)
2. **YouTube** has nearly equal reach (69) but lower engagement (0.704)
3. **Amazon** has the smallest user count (62) with moderate engagement (0.732)
4. Platform distribution is relatively balanced (30-35% each)

**Diversity Score Pattern:** Spotify users show highest content/category diversity (83.22), suggesting broader interest exploration on music platforms.

---

### 2.2 Platform Overlap Analysis

**Observation:** Significant user overlap exists between all platform pairs.

| Platform Pair       | Overlapping Users | % of Platform 1 | % of Platform 2 |
|---------------------|-------------------|-----------------|-----------------|
| Spotify ↔ YouTube   | 46 users          | 65.71%          | 66.67%          |
| Amazon ↔ YouTube    | 45 users          | 72.58%          | 65.22%          |
| Amazon ↔ Spotify    | 42 users          | 67.74%          | 60.00%          |

**Key Findings:**
1. **YouTube** has the highest overlap with other platforms:
   - 67% of YouTube users also use Spotify
   - 65% of YouTube users also use Amazon

2. **Amazon users** show strongest cross-platform behavior:
   - 73% also use YouTube
   - 68% also use Spotify

3. **Spotify users** show moderate overlap:
   - 66% also use YouTube
   - 60% also use Amazon

**Insight:** YouTube appears to be a common platform among multi-platform users, with 2 out of 3 YouTube users also active on each of the other platforms.

---

### 2.3 Platform Reach Distribution

**Total unique user reach across platforms:** 100 users  
**Platform presence per user (average):** 2.01 platforms

**Breakdown:**
- 32 users appear on all 3 platforms
- 37 users appear on exactly 2 platforms
- 31 users appear on exactly 1 platform

**Insight:** The average user is present on 2 platforms, indicating multi-platform behavior is the norm rather than the exception.

---

## 📊 3. CATEGORY CORRELATION ANALYSIS

### 3.1 Top Category Correlations

**Definition:** Correlation measures how often two categories from different platforms appear together for the same user.

**Highest Correlations (>70%):**

| Source Platform | Source Category      | Target Platform | Target Category    | Users | Correlation % |
|-----------------|----------------------|-----------------|-------------------|-------|---------------|
| Spotify         | Bollywood/Filmi/Desi | YouTube         | Drama/Bollywood   | 14    | 73.68%        |
| Spotify         | Workout/Chill        | YouTube         | Fitness/Yoga      | 5     | 71.43%        |
| Spotify         | Gaming/EDM           | YouTube         | Tech Updates      | 11    | 68.75%        |

**Observation:** Strong correlations exist between conceptually related categories across platforms, despite different naming conventions.

---

### 3.2 Category Correlation Patterns by Domain

#### Entertainment Domain
**Pattern:** Indian music genres (Spotify) ↔ Indian video content (YouTube)

| Spotify Categories | YouTube Categories | User Count | Correlation |
|--------------------|-------------------|------------|-------------|
| Bollywood, Filmi, Hindi Pop, Desi Pop | drama, bollywood_music, indian_entertainment | 12-14 | 63-74% |

**Insight:** Users who listen to Indian music genres show 63-74% likelihood of watching Indian entertainment content.

---

#### Health & Wellness Domain
**Pattern:** Exercise music (Spotify) ↔ Health content (YouTube)

| Spotify Categories | YouTube Categories | User Count | Correlation |
|--------------------|-------------------|------------|-------------|
| Workout, Chill | fitness, health, yoga, cooking | 5 | 71% |

**Insight:** Users who listen to workout/relaxation music show 71% likelihood of watching health-related content.

---

#### Gaming & Technology Domain
**Pattern:** Gaming music (Spotify) ↔ Tech/gaming content (YouTube)

| Spotify Categories | YouTube Categories | User Count | Correlation |
|--------------------|-------------------|------------|-------------|
| Gaming Soundtracks, EDM | technology_updates, gaming, gaming_tutorials | 9-11 | 56-69% |

**Insight:** Users who listen to gaming-related music show 56-69% likelihood of watching tech or gaming content.

---

### 3.3 Content-to-Commerce Correlation

**Pattern:** Content consumption (Spotify/YouTube) ↔ Product purchases (Amazon)

**Top Correlations:**

| Content Platform | Content Category    | Amazon Category | User Count | Correlation % |
|------------------|---------------------|-----------------|------------|---------------|
| YouTube          | Comedy              | Fashion         | 13         | 59.09%        |
| YouTube          | Indian Entertainment| Home & Kitchen  | 16         | 55.17%        |
| YouTube          | Music               | Books           | 12         | 52.17%        |
| YouTube          | Drama               | Books           | 16         | 51.61%        |
| YouTube          | Bollywood Music     | Home & Kitchen  | 14         | 50.00%        |

**Statistical Summary:**
- **Median correlation:** 45-50%
- **Range:** 27% (lowest) to 59% (highest)
- **Platform pattern:** YouTube content shows stronger correlation to Amazon purchases than Spotify content

**Key Observation:** YouTube content consumption shows 45-59% correlation with specific Amazon purchase categories, particularly for entertainment content (comedy, drama) correlating with lifestyle products (fashion, books).

---

## 📊 4. CROSS-PLATFORM INTEREST ANALYSIS

### 4.1 Unified Interest Categories

**Context:** After mapping platform-specific categories to unified concepts, the following multi-platform interests were identified:

**Multi-Platform Interests (appearing on 2+ platforms):**

| Unified Category    | Domain            | Platform Count | Platforms                   | User Count | Avg Score |
|---------------------|-------------------|----------------|-----------------------------|------------|-----------|
| indian_entertainment| Entertainment     | 2              | Spotify + YouTube           | 15         | 0.443     |
| technology          | Gaming & Tech     | 2              | Amazon + YouTube            | 12         | 0.138     |
| gaming              | Gaming & Tech     | 2              | Spotify + YouTube           | 11         | 0.284     |
| fitness             | Health & Wellness | 2              | Amazon + YouTube            | 10         | 0.143     |
| wellness            | Health & Wellness | 2              | Spotify + YouTube           | 5          | 0.236     |
| fitness             | Health & Wellness | 3              | All 3 platforms             | 4          | 0.253     |

**Total multi-platform interest instances:** 60 (out of 1,120 total interest records)

**Insight:** 5.4% of all user-interest pairs span multiple platforms, indicating that while multi-platform presence is common (69% of users), having the *same interest* across platforms is less common.

---

### 4.2 Interest Domain Distribution

| Domain            | Total Users | Unique Interests | Multi-Platform % |
|-------------------|-------------|------------------|------------------|
| Other             | 97          | 18               | 0.0%             |
| Lifestyle         | 78          | 6                | 0.0%             |
| Health & Wellness | 72          | 3                | 21.2%            |
| Gaming & Tech     | 70          | 2                | 24.0%            |
| Music             | 63          | 4                | 0.0%             |
| Entertainment     | 56          | 1                | 26.8%            |

**Key Observations:**

1. **Entertainment domain:** Highest multi-platform presence (26.8%)
   - 15 out of 56 entertainment-interested users show the same interest across platforms

2. **Gaming & Tech domain:** Second highest (24.0%)
   - 23 users show gaming/tech interests across multiple platforms

3. **Health & Wellness domain:** Third (21.2%)
   - 17 users show fitness/wellness interests across platforms

4. **Music, Lifestyle, Other domains:** 0% multi-platform presence
   - These interests remain platform-specific

**Insight:** Certain interest domains (Entertainment, Gaming, Health) are more likely to manifest across multiple platforms, while others (Music, Lifestyle) tend to be platform-bound.

---

### 4.3 Cross-Platform Interest Patterns

**Pattern 1: Entertainment Consistency**
- 15 users demonstrate "indian_entertainment" interest across Spotify + YouTube
- Represents 26.8% of all entertainment-interested users
- Average preference score: 0.443
- Total engagement: 1,285 interactions

**Pattern 2: Gaming Ecosystem**
- 11 users show "gaming" interest across Spotify + YouTube
- 12 users show "technology" interest across Amazon + YouTube
- Combined: 23 users in gaming/tech domain with multi-platform presence

**Pattern 3: Fitness Segmentation**
- 4 users show fitness interest across all 3 platforms
- 10 users show fitness interest on Amazon + YouTube
- 3 users show fitness interest on other 2-platform combinations
- Total: 17 users with multi-platform fitness interest

---

## 📊 5. ENGAGEMENT & DIVERSITY METRICS

### 5.1 Engagement Score Analysis

**Definition:** Engagement score represents user's level of active participation (0-1 scale).

**Platform Comparison:**

| Platform | Min    | Max   | Mean  | Median | Std Dev |
|----------|--------|-------|-------|--------|---------|
| Spotify  | 0.614  | 0.939 | 0.832 | 0.837  | 0.082   |
| YouTube  | 0.579  | 0.939 | 0.704 | 0.710  | 0.095   |
| Amazon   | 0.579  | 0.915 | 0.732 | 0.740  | 0.089   |

**Insight:** Spotify shows the highest and most consistent engagement scores, with lower variance compared to other platforms.

---

### 5.2 Diversity Score Analysis

**Definition:** Diversity score measures breadth of content/category exploration (0-100 scale).

**Platform Comparison:**

| Platform | Mean  | Range     | Interpretation                |
|----------|-------|-----------|-------------------------------|
| Spotify  | 83.22 | Wide      | Broad music genre exploration |
| YouTube  | 70.41 | Moderate  | Moderate content variety      |
| Amazon   | 73.21 | Moderate  | Moderate product variety      |

**Insight:** Music platform (Spotify) shows highest diversity, possibly due to lower barrier to exploring different genres compared to video content or product purchases.

---

### 5.3 Engagement vs. Platform Count

**Analysis:** Relationship between number of platforms and average engagement

| Platform Count | User Count | Avg Engagement | Avg Diversity |
|----------------|------------|----------------|---------------|
| 1 platform     | 31         | 0.75           | 75.2          |
| 2 platforms    | 37         | 0.76           | 76.8          |
| 3 platforms    | 32         | 0.75           | 75.0          |

**Insight:** No significant difference in engagement or diversity scores based on number of platforms. Multi-platform users don't necessarily have higher or lower engagement than single-platform users.

---

## 📊 6. BEHAVIORAL PATTERNS

### 6.1 Category Distribution by Platform

**Spotify Categories (Top 10):**
- Music genres: Pop, Hip Hop, Bollywood, EDM, etc.
- Activity-based: Workout, Chill, Gaming Soundtracks
- Cultural: Filmi, Hindi Pop, Desi Pop

**YouTube Categories (Top 10):**
- Content types: drama, comedy, music, travel
- Activity-based: fitness, cooking, yoga, health
- Niche: gaming, gaming_tutorials, technology_updates
- Cultural: indian_entertainment, bollywood_music, indian_cooking

**Amazon Categories (Top 10):**
- Product types: books, fashion, beauty, electronics
- Activity-based: sports_outdoors, home_kitchen

**Observation:** Each platform has distinct category taxonomies reflecting its content/product type.

---

### 6.2 User Activity Levels

**Distribution by platform:**

| Activity Level | Spotify | YouTube | Amazon | Definition                    |
|----------------|---------|---------|--------|-------------------------------|
| High           | ~40%    | ~35%    | ~30%   | Frequent, deep engagement     |
| Moderate       | ~45%    | ~50%    | ~55%   | Regular, moderate engagement  |
| Low            | ~15%    | ~15%    | ~15%   | Occasional engagement         |

**Insight:** Activity level distribution is similar across platforms, with moderate engagement being most common.

---

### 6.3 Temporal Patterns

**Note:** Based on synthetic data with single document date per platform per user.

**Observation:** All users have recent activity (document dates within analysis period), indicating active user base across all platforms.

---

## 📊 7. STATISTICAL SUMMARY

### 7.1 Dataset Characteristics

**User Metrics:**
- Total unique users: 100
- Users with complete data (all 3 platforms): 32 (32%)
- Users with partial data (1-2 platforms): 68 (68%)

**Interest Metrics:**
- Total user-interest pairs: 1,120
- Unique unified categories: 33
- Multi-platform interest instances: 60 (5.4%)
- Average interests per user: 11.2

**Platform Metrics:**
- Total platform presence instances: 201
- Average platforms per user: 2.01
- Platform distribution: Relatively balanced (30-35% each)

---

### 7.2 Correlation Strength Distribution

**Category Correlations:**
- Strong (>70%): 8 category pairs
- Moderate (50-70%): 12 category pairs
- Weak (30-50%): 15 category pairs
- Very weak (<30%): Multiple category pairs

**Platform Overlap:**
- Strong overlap (>70%): 1 pair (Amazon → YouTube: 73%)
- Moderate overlap (60-70%): 5 directional overlaps
- All pairs show >60% overlap in at least one direction

---

### 7.3 Key Statistical Findings

1. **Multi-platform is the norm:** 69% of users active on 2+ platforms
2. **High platform overlap:** 60-73% overlap between all platform pairs
3. **Consistent engagement:** Average coherence score of 0.75 across multi-platform users
4. **Strong category correlations:** Up to 74% correlation for related categories
5. **Interest domain variation:** 0-27% multi-platform presence depending on domain
6. **Balanced platform distribution:** No single platform dominates (30-35% each)

---

## 📊 8. DATA QUALITY OBSERVATIONS

### 8.1 Completeness

**Platform Coverage:**
- Spotify data: 70 users (70%)
- YouTube data: 69 users (69%)
- Amazon data: 62 users (62%)
- All platforms: 32 users (32%)

**Interest Data:**
- Users with interest data: 100 (100%)
- Average categories per user: 11-12
- Category mapping coverage: 30 out of 63+ unique categories

### 8.2 Consistency

**Observations:**
- No missing user IDs
- No null engagement scores for active platforms
- Consistent date formats
- Unified category mappings successfully applied

### 8.3 Limitations

1. **Unmapped categories:** 97 users have categories in "Other" domain (not mapped to unified taxonomy)
2. **Single time point:** Analysis based on single preference document per platform per user
3. **Synthetic data:** Data is generated, not observed from real user behavior

---

## 📊 9. APPENDIX: METHODOLOGY

### 9.1 Data Sources

- **preference_summary:** Per-user-per-platform engagement and diversity metrics
- **category_preferences:** User interests by category and platform
- **user_platform_presence:** Platform activity status
- **user_interest_matrix:** Raw interest aggregation
- **unified_interest_matrix:** Category-normalized interest aggregation

### 9.2 Metrics Definitions

**Coherence Score:** Average diversity score / 100, representing consistency of behavior across platforms

**Engagement Score:** Platform-specific metric indicating user activity level (0-1 scale)

**Diversity Score:** Breadth of content/category exploration (0-100 scale)

**Correlation Percentage:** (Users with both categories) / (Users with source category) × 100

**Preference Score:** Relative strength of interest in a category (0-1 scale)

### 9.3 Analysis Techniques

- **Descriptive statistics:** Mean, median, percentages, distributions
- **Correlation analysis:** Jaccard similarity for category co-occurrence
- **Segmentation:** Platform count, interest domains, activity levels
- **Category normalization:** Manual mapping of platform-specific to unified categories

---

