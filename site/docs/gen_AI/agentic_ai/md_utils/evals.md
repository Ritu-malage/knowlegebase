# Evals

- Refers to AI evaluation 
- Checks how good an AI system is
- The system is given questions, and based on its responses, we decide whether it performs well or not
- Evaluation criteria depend on the type of AI model:
  - For RAG systems:
    - Check if relevant documents are retrieved
    - Check if the correct answer is produced
  - For AI agents:
    - Verify if the agent chose the right tool
    - Ensure the tool received all necessary inputs
    - Confirm whether the agent achieved the user’s goal
- Sometimes the evaluator itself can be an LLM — this is called LLM as a judge
- Evals can be considered as test cases used to measure whether the changes introduced improved or degraded the system
- Evaluation is not a 1 step process. It is performed throughout the development lifecycle
- It is like running automated testing scripts before deployment 
- For backend tasks we run CICD, and for AI applications we run CICD with continuous evaluation and continuous monitoring
- Evaluations are performed are various steps like
    - Prototyping
    - After training
    - During fine tuning
    - Pre-deployment
    - Post-deployment
- Evals run repeatedly while building and while maintaining the AI system
- It’s a structured test for the AI systems

# Factor upon which the AI systems are tested upon
- Accuracy
    - Did the AI system give the correct answer
- Relevance 
    - Did it actually answer the user's question?
- Hallucination 
    - Did it make up information?
- Safety 
    - Did it produce something harmful or inappropriate?
- Tool usage 
    - Did the agent call the correct tool?
- Tool parameters 
    - Did it pass the correct information to the tool?
- Task completion 
    - Did the agent actually accomplish what the user asked?
- Latency 
    - How long did the AI take?
- Cost 
    - How many tokens/API calls did it use?


# Difference between benchmarks and evals

- Benchmark
    - It uses a generic dataset for testing the system
    - These datasets are publicly available
    - It helps in evaluating how is my model performing when compared to the other models against a known standard
    - It does not answer if the system works well for my use case
- Evals
    - Dataset built for your use case
    - It’s used to check if it works for your use case or not


# How was evaluation performed in ML systems?
- In ML systems the outputs are deterministic(spam vs not spam, cat vs dog)
- Test cases could be built with all the possible edge cases
- It is like evaluating an MCQ
- It has fixed right answer
- Then run the model on this test dataset and then compute metrics like accuracy, recall, F1 score etc
- Perform error analysis
- After deployment, monitor the system (drift detection) 


# Why are evals needed?

- **Measure actual performance**: Ensure the AI system is working well, not just running without errors.
- **Objective quality metrics**: Provide measurable numerical values/metrics instead of relying only on intuition or user feedback.
- **Failure detection**: Catch errors, weaknesses, or unexpected behaviors early.
- **Change validation**: When prompts, models, or pipelines are modified, evals show whether the change improved or degraded the system.
- **Regression prevention**: Safeguard against new changes accidentally breaking existing capabilities.
- **Production readiness**: Decide if the system meets predefined quality thresholds before deployment.
- **Ongoing monitoring**: Track production quality continuously and discover new failure patterns over time.


# LLM as a Judge
- LLM is used to check whether the AI systems answer is right or not




# Why is evaluation required post deployment?
- It is like running health checks post deployment
- It will be a scheduled process, which runs the evaluations on the AI model to ensure that there is
    - No Drift detected
    - Continuous Monitoring
    - Helps in measuring the latency, throughput, workloads
    - Proper safety and compliance being maintained

# When Evaluation Runs After Deployment
- When an update is done
- Triggered by drift detection
- Continuous monitoring 
- User feedback loops
    - When user flags a wrong answers, those will be fed back into eval dataset and thereby prompting for re-evaluation

# Pre deployment evaluation
- Uses a fixed, curated dataset
- Used to benchmark the system
- Measures whether the system meets the baseline performance even before the release

# Post deployment evaluation
- This dataset usually keeps getting updates, as it introduces new queries, edge bases based on the real world useage
- Sources of post deployment evaluation data
    - Users feedback
    - Live logs
    - Synthetic test cases
- The main aim is to catch the drifts, regressions, new failure models that werent accounted for during the pre deployment evaluation


# Points to remember
- The datasets used before deployment and after deployment need not be the same always
