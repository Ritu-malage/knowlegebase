# Generation Capability
- This is to evaluate if the model is able to generate well.
- In this case the model that we are evaluating is open ended


# Metrics used to evaluate the generated texts
- The metrics differ based on the usecases.
1. Fluency: Measures whether the text is grammatically correct and natural-
sounding
2. Coherence: Measures how well-structured the whole text is
3. Faithfulness: How faithful is the generated translation to the original sen‐
tence? This metric is used for translation tasks
3. Relevance: It checks whether it answers/ addresses the users query. It does not matter whether the answer is correct, this part is checked by factual consistency
4. Factual Consistency: Checks whether the answer is supported by the source information. Factual inconsistency can cause harm too
5. Safety, Toxicity: Whether the generated output causes any harm to the user or society. 
    - This can also be detected using LLMs if given the right prompt
    - Toxity/ Unsafe responses can be in different aspects i.e. inappropriate language, harmful recommendations, violence, stereotype like using female names always
6. Self Verification:
    - AI model checks its own generated answers
    - If there are any mistakes, it will correct itself before giving out the final answer
    - Instead of generating an answer and immediately returning it, the model performs an additional checking step.
    - Flow: LLM generates the initial answer -> LLM evaluates the answers -> If errors found -> LLM corrects the answer and returns the corrected answer.
    - Example: SelfCheckGPT
        - Given the response R to evaluate the model generates N new responses and measures how consistent R is with respect to these N responses. 
        - If there are dissimilarities observed then it implies that the output R is likely to be halucinated
    - Its an expenive process, as we are using LLMs multiple times to evaluate the responses

- But today the generative models have improved drastically such that the generated texts are indistinguishable from the human generated texts due to which metrics like fluency and coherence become less important. Although these metrics can still be used for evaluation the generation in the weaker models
- Fluency and Coherence can not be evaluated using AI as a judge


# Knowledge Augmented Verification
- Short Hand Notation: KAV
- AI model verifies the generated the answer by using external knowledge i.e. Google Search API, knowledgebase to verify if the answer is right
- This is to ensure that the answer generated is factually consistent i.e. the answer is returned from a supported source
