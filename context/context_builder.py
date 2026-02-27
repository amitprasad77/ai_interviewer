def build_context(resume_json, jd_json):

    context = {
        "candidate_profile": resume_json,
        "job_role": jd_json
    }

    return context