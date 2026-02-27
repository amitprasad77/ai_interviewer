from resume.pdf_reader import read_pdf
from resume.parser import parse_resume
from jd.parser import parse_jd
from context.context_builder import build_context
from interview.interviewer import intro_message, ask_next_question
from memory.summary_engine import update_summary_and_evaluate
from voice.tts import speak
from voice.stt import listen
def load_resume(name):
    return parse_resume(read_pdf(f"data/{name}.pdf"))


def load_jd(name):
    return parse_jd(read_pdf(f"data/{name}.pdf"))

def get_difficulty(turn, evaluation):
    if not evaluation or turn < 3:
        return "easy"

    avg_score = (
        evaluation.get("communication", 5) +
        evaluation.get("domain_knowledge", 5) +
        evaluation.get("clarity", 5) +
        evaluation.get("confidence", 5)
    ) / 4

    if avg_score >= 8.5:
        return "hard"
    elif avg_score >= 6.5:
        return "medium"
    else:
        return "easy"
def aggregate_evaluations(all_evaluations):

    n = len(all_evaluations)

    final = {
        "communication": round(sum(e.get("communication", 5) for e in all_evaluations) / n, 2),
        "domain_knowledge": round(sum(e.get("domain_knowledge", 5) for e in all_evaluations) / n, 2),
        "clarity": round(sum(e.get("clarity", 5) for e in all_evaluations) / n, 2),
        "confidence": round(sum(e.get("confidence", 5) for e in all_evaluations) / n, 2),
        "strengths": list(set(s for e in all_evaluations for s in e.get("strengths", []))),
        "weaknesses": list(set(w for e in all_evaluations for w in e.get("weaknesses", [])))
    }

    overall = (
        final["communication"] +
        final["domain_knowledge"] +
        final["clarity"] +
        final["confidence"]
    ) / 4

    if overall >= 7.5:
        verdict = "✅ Strong Hire"
    elif overall >= 5.5:
        verdict = "🟡 Maybe — needs further review"
    else:
        verdict = "❌ No Hire"

    final["overall_score"] = round(overall, 2)
    final["verdict"] = verdict

    return final

def print_evaluation(final_eval):
    print("\n" + "="*40)
    print("        📊 INTERVIEW EVALUATION")
    print("="*40)
    print(f"  Communication   : {final_eval['communication']}/10")
    print(f"  Domain Knowledge: {final_eval['domain_knowledge']}/10")
    print(f"  Clarity         : {final_eval['clarity']}/10")
    print(f"  Confidence      : {final_eval['confidence']}/10")
    print(f"  Overall Score   : {final_eval['overall_score']}/10")
    print(f"\n  Verdict: {final_eval['verdict']}")
    print("\n  ✅ Strengths:")
    for s in final_eval["strengths"]:
        print(f"    - {s}")
    print("\n  ⚠️  Weaknesses:")
    for w in final_eval["weaknesses"]:
        print(f"    - {w}")
    print("="*40)


# def interview_loop(context):
#     summary = ""
#     evaluation = {}
#     all_evaluations = []
#     asked_questions = []

#     try:
#         print("\n-----------------------------------")
#         print("AI:", intro_message(context))
#         print("-----------------------------------")

#         intro_answer = input("\nYou: ")

#         role = context["job_role"]["domain"]

#         turn_result = update_summary_and_evaluate(
#             previous_summary=summary,
#             question="Introduce yourself",
#             answer=intro_answer,
#             role=role
#         )
#         evaluation = turn_result
#         all_evaluations.append(turn_result)
#         summary = turn_result["summary"]

#         for turn in range(6):
#             print(f"\n[Question {turn + 1} of 6]")

#             difficulty = get_difficulty(turn, evaluation)

#             question = ask_next_question(
#     context=context,
#     summary=summary,
#     evaluation=evaluation,
#     difficulty=difficulty,
#     asked_questions=asked_questions + evaluation.get("topics_covered", []),
#     turn=turn
# )

#             asked_questions.append(question)

#             print("\n-----------------------------------")
#             print("AI:", question)
#             print("-----------------------------------")

#             answer = input("\nYou: ")

#             turn_result = update_summary_and_evaluate(
#                 previous_summary=summary,
#                 question=question,
#                 answer=answer,
#                 role=role
#             )
#             evaluation = turn_result
#             all_evaluations.append(turn_result)
#             summary = turn_result["summary"]

#         print("\n-----------------------------------")
#         print("AI: Thank you for your time today. That concludes the interview.")
#         print("-----------------------------------")

#         final_eval = aggregate_evaluations(all_evaluations)
#         print_evaluation(final_eval)

#     except KeyboardInterrupt:
#         print("\n\nInterview interrupted by user.")
#     except Exception as e:
#         print(f"\n❌ Something went wrong: {e}")
#         if all_evaluations:
#             print("Generating partial evaluation based on completed turns...")
#             final_eval = aggregate_evaluations(all_evaluations)
#             print_evaluation(final_eval)

#for voice use this function 



def interview_loop(context):
    summary = ""
    evaluation = {}
    all_evaluations = []
    asked_questions = []
    role = context["job_role"]["domain"]

    try:
        intro = intro_message(context)
        print("\n-----------------------------------")
        print("AI:", intro)
        print("-----------------------------------")
        speak(intro)

        intro_answer = listen()
        print("\nYou:", intro_answer)

        turn_result = update_summary_and_evaluate(
            previous_summary=summary,
            question="Introduce yourself",
            answer=intro_answer,
            role=role
        )
        evaluation = turn_result
        all_evaluations.append(turn_result)
        summary = turn_result["summary"]

        turn = 0
        max_turns = 10
        min_turns = 6

        while turn < max_turns:

            difficulty = get_difficulty(turn, evaluation)

            if turn >= min_turns:
                stage = "closing"
            elif turn < 2:
                stage = "warm_up"
            else:
                stage = "core"

            question = ask_next_question(
                context=context,
                summary=summary,
                evaluation=evaluation,
                difficulty=difficulty,
                asked_questions=asked_questions + evaluation.get("topics_covered", []),
                turn=turn,
                stage=stage
            )

            asked_questions.append(question)

            print(f"\n[Question {turn + 1}]")
            print("\n-----------------------------------")
            print("AI:", question)
            print("-----------------------------------")
            speak(question)

            answer = listen()
            print("\nYou:", answer)

            closing_signals = ["no questions", "that's all", "nothing else", "no, thank you", "nope", "i'm good"]
            if stage == "closing" and any(signal in answer.lower() for signal in closing_signals):
                break

            turn_result = update_summary_and_evaluate(
                previous_summary=summary,
                question=question,
                answer=answer,
                role=role
            )
            evaluation = turn_result
            all_evaluations.append(turn_result)
            summary = turn_result["summary"]

            turn += 1

        closing = "Thank you for your time today. That concludes our interview. We'll be in touch soon!"
        print("\n-----------------------------------")
        print("AI:", closing)
        print("-----------------------------------")
        speak(closing)

        final_eval = aggregate_evaluations(all_evaluations)
        print_evaluation(final_eval)

    except KeyboardInterrupt:
        print("\n\nInterview interrupted by user.")
    except Exception as e:
        print(f"\n❌ Something went wrong: {e}")
        if all_evaluations:
            print("Generating partial evaluation based on completed turns...")
            final_eval = aggregate_evaluations(all_evaluations)
            print_evaluation(final_eval)





def main():
    resume = input("Resume name:\n").strip()
    jd = input("JD name:\n").strip()

    resume_json = load_resume(resume)
    jd_json = load_jd(jd)

    context = build_context(resume_json, jd_json)

    interview_loop(context)


if __name__ == "__main__":
    main()


    