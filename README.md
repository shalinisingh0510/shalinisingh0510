[![Shalini Kumari · Backend engineer building APIs for AI applications. Currently building Sakhi AI.](assets/dusk.svg)](https://shalinikumari.in)

<p align="center">
  <a href="https://shalinikumari.in"><b>Portfolio</b></a>　 · 　<a href="https://www.linkedin.com/in/shalini-kumari-61190830a/"><b>LinkedIn</b></a>　 · 　<a href="https://leetcode.com/shalu_codeThrust/"><b>LeetCode</b></a>　 · 　<a href="mailto:shalinishareyasingh@gmail.com"><b>Email</b></a>
</p>

[![Sakhi AI · Multilingual health education for girls and women. Retrieval with embeddings, streaming with FastAPI and SSE, storage and caching with PostgreSQL and Redis.](assets/sakhi.svg)](https://github.com/shalinisingh0510/Sakhi-AI-BACKEND-)

### Inside Sakhi AI

I’m building a multilingual chat and learning app for girls and women. One question I work on is **how to tell whether the AI found the right source before it wrote an answer**.

- **Retrieval** · I use embeddings to find relevant passages and evaluate the results against a set of sample questions. [Retrieval code](https://github.com/shalinisingh0510/Sakhi-AI-BACKEND-/blob/main/app/services/rag/retrieval.py) · [Evaluation script](https://github.com/shalinisingh0510/Sakhi-AI-BACKEND-/blob/main/scripts/evals/run_retrieval_eval.py)
- **Streaming** · A Python API sends the answer in chunks over server-sent events so the Next.js client can display it as it arrives. [API](https://github.com/shalinisingh0510/Sakhi-AI-BACKEND-) · [TypeScript frontend](https://github.com/shalinisingh0510/Sakhi-AI-frontend)
- **Data and testing** · I use SQLAlchemy and Alembic to manage learning data in PostgreSQL, Redis for caching, and pytest to check the retrieval pipeline. [Pipeline tests](https://github.com/shalinisingh0510/Sakhi-AI-BACKEND-/blob/main/tests/test_rag_pipeline.py)

[![Coding Profile Tracker · Seven platforms, parallel API requests, fault isolation and progressive loading.](assets/tracker.svg)](https://coding-profile-tracker-frontend.vercel.app/)

**[Open CodeProfile ↗](https://coding-profile-tracker-frontend.vercel.app/)**　 · 　[Frontend](https://github.com/shalinisingh0510/codingProfileTracker-frontend)　 · 　[Backend](https://github.com/shalinisingh0510/codingProfileTracker-Backend)

I built CodeProfile to compare my practice across LeetCode, GeeksforGeeks, Codeforces, CodeChef, HackerRank, HackerEarth and GitHub.

The [dashboard API](https://github.com/shalinisingh0510/codingProfileTracker-Backend/blob/main/codeprofile-aggregator/backend/controllers/dashboardController.js) fetches connected profiles in parallel. If one platform fails, the others still return results. The [dashboard](https://github.com/shalinisingh0510/codingProfileTracker-frontend/blob/main/src/pages/Dashboard.jsx) draws each chart as its data arrives.

[![Your Adviser · Personalized eight-week learning plans with aptitude scoring, structured AI output and saved roadmap history.](assets/adviser.svg)](https://your-adviser-ow9p.vercel.app/)

**[Open Your Adviser ↗](https://your-adviser-ow9p.vercel.app/)**　 · 　[Frontend](https://github.com/shalinisingh0510/YOUR-ADVISER/tree/main/frontend)　 · 　[Backend](https://github.com/shalinisingh0510/YOUR-ADVISER/tree/main/backend)

I built Your Adviser to turn a career goal into a weekly study plan that fits the learner’s available time.

- **Personalization** · The [roadmap controller](https://github.com/shalinisingh0510/YOUR-ADVISER/blob/main/backend/src/modules/roadmap/roadmap.controller.js) scores an aptitude check and combines the result with the learner’s interests, study schedule and learning style.
- **AI integration** · The [generation service](https://github.com/shalinisingh0510/YOUR-ADVISER/blob/main/backend/src/modules/roadmap/roadmap.service.js) requests structured JSON from Groq so the interface can display weekly tasks, time estimates and learning resources.
- **Progress tracking** · [Authenticated endpoints](https://github.com/shalinisingh0510/YOUR-ADVISER/blob/main/backend/src/modules/roadmap/roadmap.routes.js) save progress and notes in PostgreSQL and retrieve each learner’s roadmap history.

### My coding activity

**[Algorithms and data structures ↗](https://github.com/shalinisingh0510/DSA_Learning_And_Practice)**　 `C++` `Java`  
I practice problem solving on [LeetCode](https://leetcode.com/shalu_codeThrust/) and [GeeksforGeeks](https://www.geeksforgeeks.org/profile/shalucodethrust). I’m also learning system design and cloud deployment with Docker and AWS.

[![LeetCode problems solved by difficulty, current and best submission streaks, and contest rating](assets/leetcode.svg)](https://leetcode.com/u/shalu_codeThrust/)

[![GeeksforGeeks problems solved by difficulty, coding score, Problem of the Day streak and institute rank](assets/gfg.svg)](https://www.geeksforgeeks.org/profile/shalucodethrust)

[![Monthly GitHub contributions and active days over the latest 12 calendar months](assets/year.svg)](https://github.com/shalinisingh0510?tab=overview)

[![Primary languages across public, non-fork repositories](assets/languages.svg)](https://github.com/shalinisingh0510?tab=repositories)

[![GitHub Profile Trophy ranks, stars and reviews](assets/trophies.svg)](https://github.com/shalinisingh0510?tab=achievements)

[![Sakhi AI backend stars](https://img.shields.io/github/stars/shalinisingh0510/Sakhi-AI-BACKEND-?style=flat-square&label=Sakhi%20AI%20API&labelColor=101827&color=ffab91)](https://github.com/shalinisingh0510/Sakhi-AI-BACKEND-/stargazers)
[![Sakhi AI frontend stars](https://img.shields.io/github/stars/shalinisingh0510/Sakhi-AI-frontend?style=flat-square&label=Sakhi%20AI%20Web&labelColor=101827&color=8da9e0)](https://github.com/shalinisingh0510/Sakhi-AI-frontend/stargazers)
[![Your Adviser stars](https://img.shields.io/github/stars/shalinisingh0510/YOUR-ADVISER?style=flat-square&label=Your%20Adviser&labelColor=101827&color=f4e9dc)](https://github.com/shalinisingh0510/YOUR-ADVISER/stargazers)

[Saved stars](https://github.com/shalinisingh0510?tab=stars) · [GitHub achievements](https://github.com/shalinisingh0510?tab=achievements)

[![Recent GitHub contributions, shown as an area chart](https://github-readme-activity-graph.vercel.app/graph?username=shalinisingh0510&bg_color=18142f&color=fff1e1&line=c6baff&point=ffab91&area=true&area_color=614466&hide_border=true&hide_title=true&radius=16)](https://github.com/shalinisingh0510?tab=overview)

![Animated contribution calendar](https://raw.githubusercontent.com/shalinisingh0510/shalinisingh0510/output/github-contribution-grid-snake-dark.svg)
