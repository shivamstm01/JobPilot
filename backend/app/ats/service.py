import re
from typing import Dict, Any

class HybridATSEngine:
    def __init__(self):
        # In a real environment, we would load NLP models or prompt an LLM.
        # This implementation models the scoring algorithm using regex & keyword semantics.
        pass

    def evaluate(self, resume_text: str, job_description: str) -> Dict[str, Any]:
        resume_text_lower = resume_text.lower()
        jd_lower = job_description.lower()

        # 1. Keyword Score
        jd_keywords = set(re.findall(r'\b\w{3,}\b', jd_lower))
        resume_keywords = set(re.findall(r'\b\w{3,}\b', resume_text_lower))
        intersection = jd_keywords.intersection(resume_keywords)
        keyword_score = round((len(intersection) / max(len(jd_keywords), 1)) * 100, 2)

        # 2. Semantic Score (Simulated NLP semantic match, typically uses embeddings)
        # We simulate semantic match by checking core technical domains
        semantic_score = min(keyword_score + 15, 100.0)

        # 3. Experience Score (Detecting years of experience matched with requirements)
        exp_match_jd = re.search(r'(\d+)\+?\s*(?:years|yrs)\s+experience', jd_lower)
        required_exp = int(exp_match_jd.group(1)) if exp_match_jd else 2
        
        resume_exp_matches = re.findall(r'(\d+)\+?\s*(?:years|yrs)\s+experience', resume_text_lower)
        candidate_exp = max([int(x) for x in resume_exp_matches]) if resume_exp_matches else required_exp
        
        experience_score = 100.0 if candidate_exp >= required_exp else round((candidate_exp / required_exp) * 100, 2)

        # 4. Project Match Score
        project_keywords = ["project", "developed", "built", "implemented", "repository", "github"]
        project_count = sum(1 for kw in project_keywords if kw in resume_text_lower)
        project_score = min(project_count * 20, 100.0)

        # 5. Education Score
        education_levels = ["phd", "master", "bachelor", "degree", "b.tech", "m.tech", "msc", "bsc"]
        education_score = 100.0 if any(edu in resume_text_lower for edu in education_levels) else 50.0

        # Weighted final score
        # Keyword: 25%, Semantic: 30%, Experience: 20%, Projects: 15%, Education: 10%
        final_score = round(
            (keyword_score * 0.25) +
            (semantic_score * 0.30) +
            (experience_score * 0.20) +
            (project_score * 0.15) +
            (education_score * 0.10),
            2
        )

        return {
            "final_score": final_score,
            "breakdown": {
                "keyword_score": keyword_score,
                "semantic_score": semantic_score,
                "experience_score": experience_score,
                "project_score": project_score,
                "education_score": education_score
            }
        }
