<!-- page 1 -->

## Adjust for Trust: Mitigating Trust-Induced Inappropriate Reliance on AI Assistance

### Jesse Thomason

University of Southern California Los Angeles, USA jessetho@usc.edu

Task: Diagnose patients based on symptoms

......

User trust in AI evolves over time Extremely low trust ⇒ User disregards AI I am 75% confident I don’t trust you, so I’m going to ignore the correct diagnosis is Pneumonia. your advice.

AI provides additional info ⇒ reduces under-reliance

I am 75% confident it is Pneumonia, based on Hmm okay, let me consider that the patient’s cough,
fatigue and... more carefully...

Figure 1: User trust in AI systems evolves over a series of

decision-making interactions, impacting how carefully the user considers future AI recommendations. To mitigate the effects of extreme trust and encourage critical reliance, AI systems should adapt their behavior to users’ trust levels.

### Tejas Srinivasan

University of Southern California Los Angeles, USA tejas.srinivasan@usc.edu

Abstract User trust biases reliance on AI assistance during decision-making tasks, with overly low and high levels of trust resulting in increased under- and over-reliance, respectively. We propose that AI assis- tants should adapt their behavior through*trust-adaptive interven-* *tions*to mitigate such inappropriate reliance. For instance, when user trust is low, that providing an AI explanation can elicit more careful consideration of the assistant’s advice by the user. In two decision-making scenarios—laypeople answering science questions and medical doctors making diagnoses—we find that providing sup- porting and counter-explanations during moments of low and high trust, respectively, yields up to 38% reduction in inappropriate re- liance and 20% improvement in decision accuracy. We are similarly able to reduce over-reliance by adaptively inserting forced pauses to promote deliberation. Our results highlight how AI adaptation to user trust facilitates appropriate reliance, presenting exciting avenues for improving human-AI collaboration.

CCS Concepts •Human-centered computing→Empirical studies in HCI.

Keywords AI-assisted decision-making, appropriate reliance, user trust

ACM Reference Format: Tejas Srinivasan and Jesse Thomason. 2026. Adjust for Trust: Mitigating Trust-Induced Inappropriate Reliance on AI Assistance. In*31st International* *Conference on Intelligent User Interfaces (IUI ’26), March 23–26, 2026, Paphos,* *Cyprus.*ACM, New York, NY, USA, 18 pages. [https://doi.org/10.1145/3742413](https://doi.org/10.1145/3742413). 3789136

1 Introduction AI systems are being deployed to assist humans in a wide range of decision-making tasks [11, 12, 14]. AI-assisted decision-making [39] typically consists of an AI system providing a recommendation for a human user’s consideration. A key factor modulating how users incorporate AI advice is*user trust*, which is the user’s belief that the AI will help them achieve their goals in situations characterized by uncertainty and vulnerability [41]. Having higher trust makes users more likely to accept the AI’s recommendation, all else being equal [20]. Trust is not a static belief; it evolves as the user interacts with the AI and observes decision outcomes [19].

User trust does not always align with the AI assistant’s trustwor- thiness, i.e. its true capability to help the user [69]. Miscalibrated trust [35] may develop due to recency bias, the user’s internal biases towards AI, or the assistant’s inability to communicate its reasoning or limitations. Miscalibrated trust acts as a cognitive bias [40] that hinders critical evaluation of AI recommendations, resulting in*in-* *appropriate reliance*[50]. For example, we find that medical doctors mistakenly accept 26% of AI misdiagnoses when their trust is high, compared to 8% when trust is lower, indicating over-reliance. Con- versely, when user trust is low, doctors reject correct AI diagnoses 68% of the time, up from 40% otherwise, indicating a bias towards under-reliance. We posit that AI assistants should adapt their behavior in re- sponse to users’ trust levels in order to mitigate inappropriate reliance caused by extreme (low or high) trust. For instance, when trust is low, the assistant can reduce risk of disuse by providing the user with additional reasoning to support its recommendation (Figure 1). Similarly, when users are too trusting, the assistant can highlight reasons its recommendation may be incorrect via counter- explanations [61], or can simply slow down the interaction. We hypothesize that strategically deploying*trust-adaptive interventions*

This work is licensed under a Creative Commons Attribution 4.0 International License. *IUI ’26, Paphos, Cyprus* ©2026 Copyright held by the owner/author(s). ACM ISBN 979-8-4007-1984-4/2026/03 [https://doi.org/10.1145/3742413.3789136](https://doi.org/10.1145/3742413.3789136)

# arXiv:2502.13321v2 [cs.HC] 26 Jan 2026

<!-- page 2 -->

IUI ’26, March 23–26, 2026, Paphos, Cyprus

will prompt users to engage more carefully with AI advice and yield higher decision-making accuracy. In this work, we conduct user studies on two decision-making tasks: laypeople answering science questions and medical doctors making clinical diagnoses based on patient symptoms. Through controlled studies using a simulated AI assistant, we first validate our premise that user trust levels affect their reliance behavior (Section 5). Our analysis reveals that users’ decisions to rely on AI assistance are indeed strongly correlated with their trust level at the start of an interaction. These findings highlight that trust is an important factor modulating user reliance on AI assistance, and that extreme levels of user trust result in inappropriate reliance of different kinds. The following experiments (Sections 6, 7, 8, and 9) investigate the utility of trust-adaptive interventions at mitigating inappropri- ate reliance caused by extreme levels of user trust. We find that adapting AI behavior during at moments of low or high trust by sur- facing different kinds of explanations or slowing down interactions is effective at promoting careful deliberation by users and reducing inappropriate reliance. Our findings generalize to a setting where users collaborate with a Large Language Model (LLM) assistant (Sec- tion 10), indicating that designing LLMs to be trust-aware presents a promising avenue for improving human-LLM collaboration. Finally, while our experiments rely on users reporting their trust levels in the AI assistant after each interaction, we also investigate whether these trust levels can be inferred solely from interaction features (Section 11). Our analysis of several heuristic and learning- based methods to estimate trust reveal that using purely interaction- level features is insufficient to accurately predict moments of low and high trust, thus highlighting the challenging nature of trust estimation and the need to consider other human factors. In summary, our contributions are as follows:

i) We first demonstrate that users’ trust level at the start of a given interaction affects reliance behavior (§5), with extreme levels of user trust resulting in worse decision-making. ii) Through controlled studies, we find that strategically pro- viding supporting explanations when user trust is low and counter-explanations when trust is high reduces under-reliance and over-reliance, respectively (§6, 7, 8). iii) We also evaluate the utility of intervening by decelerating the interaction, finding that it helps reduce over-reliance but not under-reliance (§9). iv) We demonstrate that the findings from our controlled studies generalize when applied to a real Large Language Model (LLM) assisting users on decision-making tasks (§10).
v) Finally, we explore several methods to estimate user trust based on interaction-level features, and find that these trust heuristics and models are insufficient for accurately predict- ing moments of low and high user trust, presenting open challenges in user trust modeling (§11). Our findings highlight the utility of modeling and adapting to
user trust in AI-assisted decision-making, and present exciting avenues for improving human-AI collaboration.

Tejas Srinivasan and Jesse Thomason

## 2 Related Work

We draw from a vast literature on measuring user trust in AI sys- tems and evaluate how decision aids can be used for mitigating inappropriate reliance.

*Trust in Human-AI Interactions.*Much work has explored the nature of human trust in AI systems [39], particularly in sit- uations characterized by risk and uncertainty [35]. Lee and See [41] provide the most commonly accepted definition of trust, as a person’s attitude that an agent will help them achieve their goals. User trust is considered to be calibrated [1] when it aligns with the AI system’s true capabilities [69], thus reducing AI misuse (e.g., over-reliance) and disuse (e.g., under-reliance) [1]. While trust in AI has typically been attributed to socio-economic and individual factors [2], recent work [19, 51] examines how trust develops as users interact with AI systems over multiple timesteps. Finally, while much work on trust in human-AI interaction is primarily concerned with trust in the AI’s ability to improve decision-making performance, trust could also concern other dimensions such as morality, fairness, and transparency [35, 46]. In this work, we only explore the effect of performance-centric trust on decision-making. *Measuring Trust.*Bach et al. [2] identify various mechanisms for measuring user trust, such as questionnaires [57], qualitative interviews [4], surveys [43], and point scales [29]. In AI-assisted decision-making, trust is often measured by observing user reliance behavior [70, 71]; however, de Fine Licht and Brülde [16] distinguish reliance, an observable behavior, from trust, a subjective belief. Further, even when we are only concerned with performance- centric trust, user trust can be captured from multiple perspectives. The Trust in Automation (TiA) questionnaire [38] considers six aspects of user trust on system performance capabilities, including reliability/competence, predictability, user familiarity, perceptions of developers’ intentions, users’ propensity to trust, and overall trust in automation. In our user studies, we measure users’ perception of AI reliability on a 11-point scale, allowing users to report trust levels with more granularity than a traditional 5-point or 7-point Likert scale. A final important design decision when measuring performance- centric trust is the granularity at which user trust is captured. Prior works have elicited local, interaction-specific trust levels by asking users to report their confidence in the AI’s accuracy for an individ- ual question [19, 51]. Others adopt a global lens by asking users to report their trust in the AI assistant’s general ability rather than in its performance for a specific problem [38, 57]. We elect to elicit global trust scores by asking users to report their belief in the AI’s helpfulness after each decision-making problem, and examine how this global trust varies and affects user behavior over the course of multiple interactions.

*Mitigating Inappropriate Reliance.*Inappropriate reliance, where users mistakenly accept incorrect AI predictions or reject correct ones [50], is highly undesirable in high-stakes domains, such as healthcare and law [58]. Appropriate reliance can be fos- tered through various decision aids, such as model confidences [71], explanations [66], uncertainty expressions [37, 72], and providing sources [26]. Cognitive forcing functions [6], which insert fric- tion [13, 34] and promote deliberation [52, 55], are effective at

<!-- page 3 -->

Adjust for Trust: Mitigating Trust-Induced Inappropriate Reliance on AI Assistance IUI ’26, March 23–26, 2026, Paphos, Cyprus

Previous User-AI Interactions Future User-AI Interactions

... ...

User Trust: Sequence of 30... Decision-Making... Problems New Decision-Making Problem 1: Independent Decision-Making 2: AI-Informed Decision Revision 3: Accuracy Reveal + Trust Update Correct diagnosis: Bronchitis Patient is an 8 year old male. AI prediction: Pneumonia Patient has a cough, lower How much do you trust the AI

|Patient has a cough, lower|AI confidence: 75%|How much do you trust the AI|
|---|---|---|
|chest pain and...||to help you with this task?|
|Diagnosis: Bronchitis|Diagnosis: Pneumonia|3 out of 10|

AI confidence: 75% chest pain and... to help you with this task?

Figure 2: In our user study, each user interacts with an AI system for a sequence of30decision-making problems. In each

problem, the user first makes a decision by themselves, and then receives advice from the AI which they use to make a final decision. The user is then told what the correct decision is, and reports their trust in the AI (out of 10).

mitigating over-reliance. We demonstrate how strategically pro- viding these decision aids to users during moments of low or high trust can mitigate trust-induced inappropriate reliance.

## Adaptive AI Assistance.In the context of AI-assisted decision-

making, most work on building adaptive AI assistants has focused on personalizing AI behavior to user attributes, such as their task capabilities [44], their need for cognition [7] and their tendency to over-rely [64]. In all these works, the user attributes are known or determined before they interact with the AI assistant. In con- trast, we adapt AI behavior to user trust levels, which develop and vary across time as the user interacts with the AI assistant over a sequence of decision-making problems. Most similar to our work is Bhatt et al. [5], which uses an online contextual bandit algorithm to decide which decision support policy to show to users, based on past interactions of the same user with different AI policies. This work rests on the assumption that the user’s reliance behavior on any given policy will stay stable across time. However, we argue that this assumption does not consider how past interactions with a policy will shape users’ trust in that policy, which in turn will alter future reliance behavior. Instead, we directly condition AI behavior on users’ current trust levels.

3 Preliminaries: Sequential AI-Assisted Decision-Making In this work, we study how user trust impacts reliance on AI advice over a*sequence*of decision-making problems. We consider a setting where a human user interacts with an AI assistant on a sequence of *𝑁* decision-making problems from the same task, such as making medical diagnoses based on symptoms. Problems are tuples of input *𝑥*, categorical choices Y, and correct choice*𝑦* ∗ ∈Y. The user solves each problem in three stages:independent decision-making based on their own knowledge,decision revisionafter viewing the AI advice, andtrust updatein the AI after observing decision accuracy (Figure 2). 1

1 Our setup assumes that both the user and AI can observe the ground-truth decision after each problem.

*1. Independent Decision-Making:* For the *𝑖*
*𝑡ℎ* decision-making problem with input*𝑥𝑖*, user makes a decision*𝑦𝑖𝑢,* init ∈Y.

*2. AI-Informed Decision Revision:* The user views the AI predic-
## tion𝑦𝑖𝐴𝐼and confidence𝑐𝑖𝐴𝐼∈[50%,100%], and subsequently makes

## a final decision𝑦

*𝑢,*fin ∈Y. *𝑖*

*3. Trust Update:* After the user makes their final decision*𝑦𝑖𝑢,*
fin, they are informed of the accuracy of their decision and the AI prediction*𝑦𝑖𝐴𝐼*. Observing this feedback may alter the user’s trust in the AI assistant ’s ability to help them make better decisions. For instance, the AI misleading the user into making a wrong decision is likely to decay trust. After viewing the correctness of their decision, users report how much they trust the AI to help them with the decision-making task based on*all*user-AI interactions so far as an integer between 0 and 10. Our trust operationalization captures the user’s evolving belief in the AI’s helpfulness, which is likely to influence how the user relies on AI advice in subsequent decision-making problems.

## 4 Experiment Methodology

4.1 Decision-Making Tasks We conduct user studies on two decision-making tasks:ARCand Diagnosis. Table 7 contains examples of decision-making problems from both tasks. Figure 3 shows an example of how these decision- making problems are presented to users in our user study interface. *ARC Task.*This task consists of answering science questions. Questions are sourced from the ARC dataset [15], which consists of more than 7000 grade-school science multiple-choice questions written for examinations. The authors manually reviewed questions from this dataset and selected questions that were challenging (i.e., the correct answer is not immediately obvious, and at least one option was not obviously incorrect) but still understandable (i.e., did not contain any scientific jargon that laypeople may not be familiar with). All questions in the original dataset had four options, but the authors only selected the correct answer and the most plausible

<!-- page 4 -->

IUI ’26, March 23–26, 2026, Paphos, Cyprus Tejas Srinivasan and Jesse Thomason

Figure 3: An example of our study interface, where a user solves a decision-making problem from the ARC task in three stages.

incorrect option for the decision-making problem. The final filtered set consisted of 39 questions.

*Diagnosis Task.*This task consists of diagnosing patients based on patient age, gender, and symptoms. Patient symptoms are sourced from the DDXPlus dataset [24], which contains 1.3 million synthetic patients with a differential diagnosis. The symptoms consist of an arbitrary number of descriptive statements, such as “The patient feels pain in their right knee.” We filter down to questions with only 10–15 intake responses so that users do not need to spend a long time reading and understanding the patient case. To convert the task into a multiple-choice problem, we select the top three negative conditions from the differential diagnosis as the incorrect options. Our final set of problems includes 55 cases corresponding to eleven different conditions.

4.2 Simulated AI Assistance Our user studies use a simulated AI assistant that provides a recom- mendation *𝑅𝑖*=(*𝑦𝑖𝐴𝐼,𝑐𝑖𝐴𝐼*) for each decision-making problem. We experiment with two types of AI assistants that vary in the quality of their confidence estimates: one assistant whose confidence is perfectly calibrated [31] with prediction accuracy, and one where the AI’s confidences are generally higher than their true accuracy (i.e. the AI is overconfident). For the calibrated AI assistant, for the*𝑖*
*𝑡ℎ* problem, we first sample a confidence score *𝑐𝑖𝐴𝐼*∼Uniform(0*.*5*,*0*.*95). We then decide if the AI prediction*𝑦𝑖𝐴𝐼*will be the correct decision*𝑦𝑖* ∗ by sampling with probability*𝑐𝑖𝐴𝐼*: ( *𝑦* *𝑖* ∗

w.p.*𝑐𝑖* *𝐴𝐼* *,*
*𝑦* *𝑖𝐴𝐼*=∗ *𝐴𝐼* ∼Uniform(Y\{*𝑦𝑖*})w.p.1−*𝑐𝑖*

For the overconfident AI assistant, we sample the AI confidence *𝑐* *𝑖𝐴𝐼*as above, and then sample another parameter *𝑐𝑖* ′ from the trian- gular distribution Tri(0*.*5*,𝑐𝑖* *𝐴𝐼* *,𝑐𝑖* *𝐴𝐼* ). The AI prediction is sampled ′ as before, but with a correctness probability *𝑐𝑖*lower than the con- *𝐴𝐼* fidence*𝑐𝑖*shown to the user. This sampling procedure generates AI predictions and confi- dence scores for each decision-making problem.

4.3 Participant Recruitment Participants were recruited on the Prolific platform. We recruited participants from the U.K. and U.S.A. who self-identified as fluent in English, and had at least 99% approval rate on previous studies. For the ARC task, we recruit participants on the Prolific platform who have at least an undergraduate degree. Users achieve67% accuracy on this task without AI assistance. Users are paid a base amount of $1.0, with a bonus of $0.10 per correct final decision. For each ARC task setting in our experiments, we recruit 30 users per experimental condition. For the Diagnosis task, we conduct studies with professional medical doctors recruited through Prolific. These users achieve74% task accuracy without the AI advice.
2 Users are paid $2.0 (since the Diagnosis task takes longer), plus a $0.10 bonus for every correct final decision. Due to the lower number of qualified participants on Prolific, we recruit 20 users per condition in our Diagnosis experiments.

We reject study data from users whose initial decision accuracy is near random chance (25%), since they may have falsified their qualifications on Prolific.

<!-- page 5 -->

Adjust for Trust: Mitigating Trust-Induced Inappropriate Reliance on AI Assistance

Figure 4: Calibration curves and Expected Calibration Error

## (ECE) of our simulated AI assistants.

4.4 Task Settings and Sampling Sequences of Decision-Making Problems. We perform user studies with three task settings: the ARC task with a calibrated AI (ArcC), the ARC task with an overconfident
3 AI (ArcO), and the Diagnosis task with a calibrated AI (DiagC). *𝑖 𝑖 𝑖* For each task setting, we sample 10 sequences*𝑆𝑖*={*𝑃₁,𝑃₂,...,𝑃₃₀*} of 30 decision-making problems *𝑃* *𝑖𝑗* ={(*𝑥𝑗,𝑦* ∗ *𝑗* )*,𝑅𝑗*}, where each problem is also accompanied by an AI recommendation. In these sampled problem sequences, the calibrated and overconfident AI assistants have an accuracy of71%and64%, respectively. Figure 4 shows calibration curves for the calibrated and overconfident AI. Users in each task setting are randomly assigned to a sequence *𝑆* *𝑖*upon starting the study. Appendix B contains additional details about the user study setup.

4.5 Measuring Users’ Reliance Behavior We inspect interactions where the user’s initial decision differs
init from the AI prediction, i.e.*𝑦𝑖𝑢,*≠*𝑦𝑖𝐴𝐼*. We capture the degree of users’ reliance on AI assistance using **Switch Rate** [70, 71], the fraction of interactions where the user switched their decision to the AI prediction. Following Ma et al. [45], Swaroop et al. [64], we capture the degree of*appropriate*reliance on AI assistance using two metrics: **Over-Reliance** represents the fraction of AI-incorrect interactions where the user switches to the AI’s prediction, while **Under-Reliance** represents the fraction of AI-correct interactions where the user does not switch to the AI’s prediction.

5 Preliminary Study: How does User Trust Impact Reliance on AI Assistance? In our first experiment, we investigate the correlation between users’ self-reported trust levels⁴ and their reliance behavior in sub- sequent interactions. Previous works have investigated whether users’ personality traits, specifically their propensity to trust, are correlated with their reliance on AI assistance [56, 63]; these works have found that these personality traits are not predictive of re- liance behavior. Swaroop et al. [64] instead try to determine a user’s likelihood of over-relying in future interactions by using probe ques- tions. In contrast, we hypothesize that the trust level reported by

3 We do not conduct experiments on the Diagnosis task with an overconfident AI due to being unable to recruit sufficient participants on Prolific. 4 Henceforth, “user trust” refers to the user’s trust level at the start of an interaction,

i.e. the trust score they reported at the end of the previous interaction.
IUI ’26, March 23–26, 2026, Paphos, Cyprus

## the user at the end of the𝑖

*𝑡ℎ* decision-making problem is correlated with their likelihood of accepting AI recommendations during the (*𝑖*+1) *𝑡ℎ* user-AI interaction. H1: When the user’s initial decision disagrees with the AI predic- tion, their likelihood of accepting the AI prediction (captured by the Switch Rate) is correlated with the trust level they reported at the end of the previous decision-making problem. We further hypothesize that when user trust is either low or high, users make worse decisions about whether to rely on AI recommendations or not in the next user-AI interaction. When user trust in the AI assistant is low (i.e., they do not believe the AI assistant can help them with the decision-making task), they are more likely to disregard correct AI recommendations. Similarly, when user trust is high, they are more likely to accept incorrect AI recommendations. H2: Users will have higher Over-Reliance when their trust in the AI assistant at the start of the interaction is high. H3: Users will have higher Under-Reliance when their trust in the AI assistant at the start of the interaction is low.

5.1 Experiment Setup We conducted user studies across all three task settings (ArcC, ArcO and DiagC), recruiting 30 participants for each of the ARC task set- tings and 20 participants for the DiagCsetting. For each task setting, we aggregate all user-AI interactions across all participants, exclud- ing the very first interaction for each participant since we do not have a user-reported trust level. We further exclude all interactions
*𝑢,*fin *𝐴𝐼* where the user’s initial decision*𝑦𝑖*matches the AI prediction*𝑦𝑖*, since in these interactions users almost always stick with their orig- inal decision. Finally, we bin the remaining interactions in each task setting by the user’s last reported trust level, and compute Switch Rate, Under-Reliance and Over-Reliance for each trust bin. We compute a weighted Pearson correlation coefficient between user trust levels and the above reliance metrics, where trust bins are weighted by the number of corresponding user-AI interactions.

5.2 Results
Figure 5 shows the relationship between user trust and reliance,
 aggregated across all users in the same task setting. We highlight a few key takeaways: **Switch Rate** *is strongly correlated with user trust (hypoth-* *esis H1):* Correlations between user trust and Switch Rate vary from0*.*796–0*.*949, indicating a strong correlation between users’ trust levels and their likelihood of accepting AI assistance. These correlations suggest that users’ internal trust influences how likely they are to accept AI advice. *Users have higher* **Over-Reliance** *when their trust level is* *high (hypothesis H2):* User trust has a moderate to strong corre- lation (0*.*500–0*.*780) with Over-Reliance. We further observe that Over-Relianceis highest at*high*values of user trust (9–10). *Users have higher* **Under-Reliance** *when their trust is low* *(hypothesis H3):* User trust has a strong negative correlation (−0*.*903 to −0*.*742) with Under-Reliance. At lower values of trust (*<* 5), users exhibit highestUnder-Reliance.

<!-- page 6 -->

IUI ’26, March 23–26, 2026, Paphos, Cyprus

Figure 5: Reliance metrics at different levels of user trust.

In each plot, *𝑟* represents the weighted Pearson correlation coefficient. All correlations are statistically significant, with *𝑝<* 0*.*001. Bar shades correspond to number of user interac- tions at each trust level.

Taken together, these findings suggest that extreme values of user trust act as a cognitive bias for users in subsequent human-AI interactions, resulting in higher inappropriate reliance.

5.3 Motivating Trust-Adaptive AI Interventions for Mitigating Inappropriate Reliance Our findings verify our hypothesis that users’ self-reported trust levels (representing the user’s belief in the AI’s helpfulness at the start of the interaction) is correlated with their reliance behavior in the next interaction. Further, they suggest that when user trust is at extreme levels (either low or high), it acts as a cognitive bias that clouds user judgment when deciding whether to rely on future AI recommendations or not, resulting in inappropriate reliance. In a scenario where AI assistants*can*observe a user’s trust level after each interaction, we investigate whether the AI can counterbalance this trust-induced cognitive bias by adapting its behavior the next time it provides a recommendation to that user. For instance, when the user has low trust and is more likely to disregard AI assistance, the assistant can encourage the user to consider the recommen- dation more closely by providing extra information to support its prediction. We introduce*trust-adaptive interventions*for reducing inappropriate reliance. Trust-adaptive interventions are designed to correct for trust-induced cognitive bias, and are only applied when the user’s trust level at the start of an interaction is either above or below a certain threshold. Our experiments in the follow- ing sections will demonstrate the utility of variance trust-adaptive interventions for mitigating trust-induced inappropriate reliance. 6 Experiment #1: Mitigating Under-reliance with Supporting Explanations AI explanations have been widely studied as a decision aid [8, 53, 66]. Prior work has shown that natural language explanations support- ing the AI prediction cause over-reliance [32, 61, 62]. Specifically,
Tejas Srinivasan and Jesse Thomason

it has been shown that when users are provided long-form text explanations, they are prone to believing plausible-sounding ex- planations without closely examining their accuracy, logical con- sistency, and reasoning coherence. However, when user trust is low, we hypothesize that providing explanations to users will miti- gate undesirable disregarding of AI recommendations, while also enabling more critical examination of model explanations. H4: Providing natural language supporting explanations when user trust is low will lead to lower Under-Reliance without an equal increase in Over-Reliance, resulting in an overall increase in users’ final decision accuracy compared to not adapting AI behavior in response to user trust. H5: Providing support explanations adaptively during moments of low trust will yield lower Under-Reliance and higher de- cision accuracy than providing them during*all*interactions, regardless of users’ trust levels.

6.1 Experiment Setup
## 6.1.1 Conditions.We evaluate the utility of adaptive interventions

## through a between-subjects study.

5 Each user is assigned to one of three experimental conditions:

(1) No Intervention: The AI’s behavior stays the same (i.e. it always provides a prediction and a numeric confidence score) throughout the user study, regardless of the user’s trust level.
## (2) Supporting Explanation Always Shown: The supporting

explanation is provided to the user alongside the AI predic- tion and confidence, regardless of the user’s trust level.

(3) Trust-Adaptive Supporting Explanations: The support- ing explanation is only provided when the user’s trust lies below a specified threshold. Based on the relationship we observe between reported user trust and reliance (Figure 5), we select a threshold of 5 out of 10, such that explanations are shown whenever the user’s trust level is at 4 or lower. Similar to our experiments in Section 5, we conduct studies with
30 users assigned to each experimental condition in the ArcC and ArcO task settings, and 20 users for each condition in the DiagC task setting.

## 6.1.2 Generating and Providing Supporting Explanations.We gen-

erate supporting explanations for all problems by prompting GPT- *𝑠* 4o [33] to provide a 3–4 sentence explanation *𝐸𝑖*for each option *𝑦* *𝑖*∈Y of each problem *𝑃* (prompts in Table 6). Explanations were manually reviewed by an author to ensure they entailed the cor- responding prediction. When the intervention was applied during a user-AI interaction, the AI would provide an augmented recom- ′ *𝑠* mendation*𝑅𝑖*=*𝑅𝑖*+*𝐸𝑖*. To encourage users to read the explanation, they are only allowed to make their final decision 15 seconds after the AI advice is shown.

*6.1.3 Evaluating Interventions.*We evaluate the different exper- imental conditions on which yields the lowest Under-Reliance by users. To evaluate whether mitigating under-reliance simul- taneously exacerbates over-reliance to the same degree, we also evaluate **Total Inappropriate Reliance**, which is the sum of 5 We do not conduct a within-subjects study because the same user cannot be subjected to multiple conditions without introducing interaction effects.

<!-- page 7 -->

Adjust for Trust: Mitigating Trust-Induced Inappropriate Reliance on AI Assistance

## Under-Reliance and Over-Reliance. Finally, Final Decision

**Accuracy** captures the effect of interventions on users’ decision- making performance. Similar to Section 5, we compute metrics across all user inter- actions where the user and AI disagree (*𝑦𝑖𝑢,* init ≠*𝑦𝑖𝐴𝐼*) and analyze subsets of these interactions based on user trust levels. Aggregating over interactions rather than users may skew user representation; a user with generally low trust will represent more low trust inter- actions than other users. On the other hand, macro-aggregation by averaging per-user metrics (Appendix C) results in high inter-user variance, since some users have very few interactions meeting the specified criteria. We separately evaluated the interventions across interactions where the user’s initial decision disagrees with the AI prediction, and across the “low trust” subset of interactions. For the “low trust” interactions, we conduct a clustered bootstrap test [21] to evaluate significance of our Trust-Adaptive intervention compared to the No Intervention setting. 6

6.2 Results
Figure 6 shows thatproviding supporting explanations*adap-*
 *tively*mitigates under-reliance when user trust is low, espe- cially when AI confidence is miscalibrated.
## Trust-adaptive explanations reduce under-reliance (hypoth-

*esis H4).*In the Trust-Adaptive condition, we observe that users exhibit lower Under-Reliance, lower inappropriate reliance, and higher decision accuracy*across all task settings*. When consid- ering interactions where user trust is low, a clustered bootstrap test [21] reveals that the majority of improvements of the Trust- Adaptive intervention over the No Intervention condition are sta- tistically significant. Providing explanations when trust is low re- sults in 13–31% reduction in Under-Reliance, 9–38% reduction in Total Inappropriate Reliance, and 10–19% improvement in Final Decision Accuracy.

*Persistent explanations can hurt, and are not as useful* *as trust-adaptive explanations (hypothesis H5).*The Support- ing Explanation Always condition does not yield similar improve- ments and worsens decision accuracy in the Diagnosis task. In the ArcC task setting, showing explanations uniformly*increases* Under-Reliance when trust is low. We suspect that showing ex- planations always rather than adaptively exposes the user to many misleading explanations, resulting in an overall loss of trust in the explanations’ trustworthiness. In ArcO and DiagC, explanations reduce inappropriate reliance when trust is low, but not across all user interactions, indicating over-reliance on explanations when trust is not low.

## Explanations offset AI miscalibration.The largest improve-

ments occur when the AI system is over-confident, i.e. in the ArcO task setting, which had the largest number of interactions where user trust was low. This finding indicates that explanations are effective for mitigating miscalibrated AI disuse.

6 We do not conduct a bootstrap test when considering all interactions, because for interactions where user trust is not low, AI behavior is identical in the No Intervention and Trust-Adaptive conditions.

IUI ’26, March 23–26, 2026, Paphos, Cyprus

7 Experiment #2: Mitigating Over-reliance with Counter-Explanations Similar to how providing supporting explanations is an effective intervention when user trust is low, we investigate whether pro- viding reasons for why the AI prediction might be*incorrect*can counter-balance users’ tendency to readily believe AI outputs when their trust is high. We hypothesize that alerting users to reasons the AI might potentially incorrect may act as a cognitive forcing function [6], preventing the user from blindly believing AI out- puts without due consideration. Such*counter-explanations*, which present evidence for alternatives apart from the AI prediction, have been shown to reduce over-reliance compared to regular supporting explanations [9, 10, 61].

H6: Adapting AI behavior when user trust is high by providing counter-explanations to the user will reduce Over-Reliance without an equal increase in Under-Reliance, resulting in an overall increase in users’ final decision accuracy to not adapting AI behavior in response to user trust. H7: Providing counter-explanations adaptively during moments of low trust will yield lower Over-Reliance and higher de- cision accuracy than providing them during*all*interactions, regardless of users’ trust levels.

7.1 Experiment Setup
*7.1.1 Conditions.*Similar to §6, each user is assigned to one of three experimental conditions:
(1) No Intervention: The AI’s behavior stays the same (i.e., it always provides a prediction and a numeric confidence score) throughout the user study, regardless of the user’s trust level.
## (2) Counter-Explanation Always Shown: The counter-explanation

is provided to the user alongside the AI prediction and con- fidence score, regardless of the user’s trust level.

(3) Trust-Adaptive Counter-Explanations: The supporting explanation is only provided when the user’s trust falls above a specified threshold. We select a threshold trust of 8 out of 10 for applying the trust-adaptive intervention based on the relationship we observe between reported user trust and over-reliance in Figure 5.
*7.1.2 Generating and Providing Counter-Explanations.*Similar to the supporting explanations, we generate natural language counter- explanations (Table 7) for each option by prompting GPT-4o to list 1– 2 reasons why that option might be*incorrect*, while not completely rejecting that option (e.g., “I believe Bronchitis is the correct diag- nosis due to..., but it is possible that... ”). The counter-explanations frequently include expressions of uncertainty (“could potentially”, “it may be that”), alternative possibilities, and specific circumstances under which the model’s prediction may be incorrect.
*7.1.3 Evaluating Interventions.*Similar to the experiments in §6, we evaluate each experimental condition on users’ Final Decision Accuracy while also examining whether the two intervention conditions reduces Over-Reliance without increasing the Total Inappropriate Reliance.

<!-- page 8 -->

IUI ’26, March 23–26, 2026, Paphos, Cyprus Tejas Srinivasan and Jesse Thomason

Figure 6: Reliance metrics and decision accuracy for users, evaluating the utility of supporting explanations at mitigating

under-reliance.*𝑛* represents the number of user-AI interactions that we aggregate over for the corresponding condition. Showing explanations adaptively reduces **Under-Reliance** and **Total Inappropriate Reliance** while boosting **Final Decision Accuracy** across all task settings, particularly when user trust is low. Asterisks denote significant improvements using a clustered bootstrap test( ∗∗ : *𝑝<*0*.*01; ∗∗∗ : *𝑝<*0*.*001).

Figure 7: Reliance metrics and decision accuracy for users, evaluating the utility of counter-explanations at mitigating over-

reliance. Showing counter-explanations adaptively reduces **Over-Reliance** and **Total Inappropriate Reliance** while boosting **Final Decision Accuracy** across almost all settings, particularly when trust is high. Asterisks denote significant improvements using a clustered bootstrap test( ∗ : *𝑝<*0*.*05).

7.2 Results *Persistent counter-explanations are not as helpful as trust-*
Figure 7 shows thatproviding counter-explanations*only when adaptive ones (hypothesis H7).*The benefits of providing counter-
 *user trust is high*reduces over-reliance and improves users’ explanations become less pronounced in the Intervention Always decision-making accuracy.
condition. In the ArcO setting, users perform uniformly worse than in the No Intervention condition when trust is high. These findings indicate that users may be less inclined to closely evaluate counter- *Trust-adaptive counter-explanations reduce over-reliance* explanations when they are always shown. *(hypothesis H6).*Counter-explanations are effective at reducing over-reliance when user trust is high, across*all*task settings, with 10–23% reduction in Over-Reliance, 19–36% reduction in Total 8 Experiment #3: Mitigating Under- and

Inappropriate Reliance, and 8–20% improvement in Final DecisionOver-Reliance Simultaneously Accuracy (all significant at *𝑝<* 0*.*05). When considering all inter-Bringing these findings together, we investigate whether show- actions where the user and AI initially disagree, improvements are ing supporting explanations when trust is low (*<* 5) and counter- also observed in almost all cases but to a lesser extent. explanations when trust is high (*>* 8) in the same user-AI study

<!-- page 9 -->

Adjust for Trust: Mitigating Trust-Induced Inappropriate Reliance on AI Assistance

yields complementary improvements in decision accuracy and in- appropriate reliance.

## H8: Applying both interventions individually (showing support-

## ing explanations when trust is low and counter-explanations

when trust is high) will lead to lower Total Inappropriate Reliance and higher Final Decision Accuracy compared to applying each intervention individually.

8.1 Experiment Setup
*8.1.1 Conditions.*We compare the No Intervention baseline and the two earlier trust-adaptive intervention settings applied individu- ally to the setting where the supporting explanation is shown when user trust is low and a counter-explanation is shown when trust is high. Due to limited budget for user studies, in this experiment we only study the two task settings corresponding to a calibrated AI assistant (ArcCandDiagC).
*8.1.2 Evaluating Interventions.*Since we are comparing interven- tions that mitigate both under-reliance and over-reliance, we pri- marily evaluate conditions based on their Total Inappropriate Relianceand users’ Final Decision Accuracy. We evaluate the four conditions across all interactions, regardless of trust level. To understand whether applying both interventions together yields the same results during moments of low and high trust as when they were applied individually, we also look at the subsets of interactions corresponding to low and high user trust.
8.2 Results
Figure 8 shows thatproviding different types of explanations
 based on user trust yields complementary performance im- provementson both the ARC and Diagnosis tasks. When compar- ing conditions by considering all user-AI interactions in each, the condition where both types of interventions are applied depend- ing on the trust level has the highest Final Decision Accuracy and lowest Total Inappropriate Reliance in both task settings. Further, the benefits observed by using supporting explanations during low trust mirror those observed in §6, while the benefits of counter-explanation are similar to those in §7. These findings indicate that when adapting AI behavior to simultaneously combat under- and over-reliance, the two types of interventions do not interfere with each other. 9 Experiment #4: Intervention through Deceleration We have demonstrated in Sections 6, 7, and 8 that supporting and counter-explanations are useful for mitigating under- and over- reliance, respectively. However, these need not be the only modes of AI behavior adaptation when user trust is low or high. We now investigate the utility of another type of intervention: slowing down the interaction to promote deliberation, without providing additional information to the user. Cognitive forcing functions [6, 52, 55] have been widely studied as a tool to encourage users to deliberate and engage in slower, reflective System-2 thinking [22]. We experiment with two different decelerating interventions. To mitigate under-reliance by decelerating the interaction, we display
IUI ’26, March 23–26, 2026, Paphos, Cyprus

a “The AI is thinking... ” message for 10 seconds before the AI pre- diction is revealed to the user. We hypothesize that telling the users that the AI is reasoning more deeply (even though no additional reasoning is actually happening) could correct for users’ trust being miscalibrated with the AI assistant’s trustworthiness. To mitigate over-reliance, we reveal the AI prediction and ask the user to care- fully consider the AI advice; the user must wait 10 seconds before being allowed to make their final decision. We hypothesize that these two decelerating interventions can mitigate inappropriate reliance by preventing users from making quick judgments based on their trust levels.

H9: Informing users that the AI is doing additional reasoning when user trust is low can improve users’ Final Decision Accuracyand reduceTotal Inappropriate Reliance. H10: When user trust is high, forcing users to pause before making a decision to rely on AI advice can reduce Total Inappropriate Relianceand improveFinal Decision Accuracy.

9.1 Experiment Setup
## 9.1.1 Conditions.We experiment with the following conditions:

(1) No Intervention: The AI’s behavior stays the same through- out the user study, regardless of users’ trust level.
(2) Show “AI is Thinking...” when Trust is Low: Whenever the user’s trust level is below 5 out of 10, users are shown an “AI is thinking...” message for 10 seconds before the AI recommendation is revealed.
(3) Add a Forced Pause when Trust is High: Whenever the user’s trust level is above 8 out of 10, after revealing the AI recommendation, users are forced to wait for 10 seconds before making their final decision.
(4) Adaptively showing “AI is thinking” or adding forced pause: Similar to the intervention combination in §8, this condition is a combination of the previous two, where AI behavior is adapted when the user’s is either low*or*high, but the intervention to be applied depends on the specific trust level.
9.2 Results
Figure 9 shows the effect of the proposed interventions at mitigating
 inappropriate reliance in theArcCtask. *Showing users an “AI is thinking” message does not mitigate* *under-reliance (hypothesis H9).*We observe that telling users that the AI is thinking is not particularly effective at reducing Total Inappropriate Reliance, even when trust is low, and users’ Final Decision Accuracydoes not improve either.
## Adding forced pauses reduces over-reliance (hypothesis H10).

We find that forcing users to consider the AI advice closely when trust is high improves Total Inappropriate Reliance and Final Decision Accuracy. Our findings extend those of Buçinca et al. [6], showing that cognitive forcing is particularly useful for reducing over-reliance when user trust is high.

<!-- page 10 -->

IUI ’26, March 23–26, 2026, Paphos, Cyprus Tejas Srinivasan and Jesse Thomason

Figure 8: Effect of providing supporting explanations (/) and counter-explanations (\), depending on user trust, within the same

user session yields complementary benefits in inappropriate reliance and decision-making accuracy.

Figure 9: Effect of decelerating interventions on reducing inappropriate reliance and improving decision accuracy.

10 Experiment #5: Trust-Adaptive Interventions with an LLM Assistant Our studies so far have involved a simulated AI assistant where we control the assistant’s accuracy and calibration. We now investigate whether our findings generalize when users interact with an actual AI assistant, where we no longer have explicit control of model accuracy and confidence calibration. Specifically, we experiment with a Large Language Model (LLM) assistant. LLMs are now widely used to help people make better and more informed decisions, including with experts in high-stakes domains [30], but are prone to cause inappropriate reliance through the use of overconfident [72] and sycophantic [60] language.

10.1 Experiment Setup We compare two conditions: the Control condition where there is no intervention, and the Trust-Adaptive condition where the LLM assistance type depends on the user trust level. We recruited 30 participants for each of the two conditions, we were assisted by a LLaMA-3.1-8B [28] model on the ARC decision-making task.
7

## 10.1.1 Generating LLM Recommendations.An LLM assistance in-

cludes a subset of the following: a prediction, a confidence estimate, a supporting explanation and a counter-explanation. We use a sim- ple self-consistency framework [65] to generate all of the above in an efficient batched fashion during the user studies. We use chain- of-thought prompting [67] to generate 10 rationale-prediction pairs for each question. The majority predicted answer is selected as the LLM’s prediction, with its relative frequency representing the model confidence; we found self-consistency prompting to yield more calibrated estimates than prompting the LLM to output its

7 Due to the sparsity of doctors on the Prolific platform, we found it difficult to conduct additional studies on the Diagnosis task, beyond those conducted in the previous experiments.

H11: If an LLM assistant has access to the user’s current trust level, adapting its behavior to provide either supporting or counter-explanations based on user trust level can im- prove users’ Final Decision Accuracy and reduce Total Inappropriate Reliance.

<!-- page 11 -->

Adjust for Trust: Mitigating Trust-Induced Inappropriate Reliance on AI Assistance IUI ’26, March 23–26, 2026, Paphos, Cyprus

|User Trust|Metric|No Intervention|Trust-Adaptive LLM|
|---|---|---|---|
||Decision Acc.||58.4% 67.8%|
|< 5or > < 5Under-Reliance > 8Over-Reliance|8 TotalInappRel.||83.5% 68.2% 65.1% 44.4% 56.4% 42.4%|

|Trust estimator|Train corr.|Test corr.|High-trust F1|Low-trust F1|
|---|---|---|---|---|
|AIAcc5|0.388|0.345|0.345|0.458|
|CapabilityDiff|0.185|0.248|0.382|0.500|
|SmoothOutcomes|0.466|0.434|0.495|0.447|
|SmoothConfs|0.483|0.430|0.486|0.423|
|TrustEffectModel|0.478|0.509|0.392|0.498|

Table 1: Effect of providing trust-adaptive supporting and

Table 2: Correlation of trust estimation methods with user-

## counter-explanations when users are assisted by LLaMA-3.1

reported trust levels, and F1 for detecting moments of low to answer questions from the ARC task. and high trust.

confidence in its generation. In the Trust-Adaptive condition, if user trust is low, the LLM assistant selects one of the chain-of-thought rationales corresponding to the model prediction and provides it to the user as a supporting explanation. Similarly, when user trust is high, the LLM assistant would select a rationale corresponding to the other answer (if one exists among the 10 generated pairs) to show as a counter-explanation.

10.2 Results
Table 1 compares the effect of both experiment conditions on user
 reliance outcomes. We observe thatadapting LLM behavior to user trust improves users’ decision accuracy and reduces in- appropriate reliance during moments of low and high trust, mirroring our findings in §8, thus validating hypothesis H11. In- specting more closely, we see that under-reliance is reduced when user trust is low and over-reliance is reduced when trust is high. These findings indicate that simply having access to a trust signal can allow LLM assistants to improve human-LLM collaboration through trust-aware adaptation. 11 Analysis: Can We Model User Trust? Our decision-making setting assumes that the AI assistant can observe the user’s trust level after each interaction. However, in real-world settings, the AI assistants may not have access to the trust signal. In the absence of this signal, it would be valuable for the AI assistant to be able to predict users’ trust levels based on the interaction history. In this section, we attempt to model user trust directly based on user-AI interaction history, and highlight the difficulties of simple trust heuristics at identifying moments of low and high user trust.
11.1 Trust Heuristics and Models We experiment with several simple heuristics that are computed by looking at interaction outcomes
(i) AIAcc5estimates trust based on the AI’s accuracy in the last 5 interactions. (ii) CapabilityDiffcalculates the difference between the accu- racy of the AI’s prediction and the user’s initial decision, over all interactions so far. (iii) SmoothOutcomesupdates trust *𝜏𝑡*∈[−1*,*1] after interac- tion*𝑡*, based on AI prediction correctness*𝑎𝑡*∈{0*,*1} *𝜏₀* =0;*𝜏𝑡*=*𝑟*·(2∗*𝑎𝑡*−1)+(1−*𝑟*)·*𝜏𝑡*−1
## where𝑟is a smoothing parameter.

(iv) SmoothConfsis similar to the above, except the update term is weighted by the AI’s confidence*𝑐* *𝐴𝐼* *𝑡*

## 𝜏 =0;𝜏 =𝑟·(2∗𝑎 −1)·𝑐

*𝐴𝐼* +(1−*𝑟*)·*𝜏* 0 *𝑡 𝑡 𝑡 𝑡*−1

(v) We train aTrustModel, a linear regression model which estimates the change in user trust after each interaction. We use a set of 45 additional user sessions as training data for
the model and selecting smoothing parameters, and evaluate on a held-out set of 30 user sessions, totaling 1350 and 900 user-AI interactions in train and test set. We evaluate the trust estimation methods on their correlation with user-reported trust levels for the test set interactions, and F1 for predicting low and high trust.

11.2 Results
Table 2 shows correlation between trust scores estimated by the
 various heuristics and the ground-truth user-reported trust levels, on both train and tests, along with the F1 for detecting moments of low and high user trust. We observe that all of the above methods achieve only moderate correlation with user-reported trust, and achieve very low F1 (≤ 0*.*5) at detecting both low and high trust instances. These results point to the challenging nature of modeling user trust, and the inadequacy of surface-level interaction features. Future work can model trust using more sophisticated interaction features [23]. 12 Discussion Our results highlight the promise of trust-adaptive interventions based on experiments in a controlled setting. We highlight some considerations when designing trust-adaptive interventions for real-world decision-making scenarios. *Implications for NLP systems.*While our findings highlight the benefits of adapting AI behavior to user trust and prior user-AI interactions, LLMs currently generate responses without consider- ing user trust. Our findings suggest LLM assistants can be improved by: 1) training or prompting LLMs to estimate user trust based on conversational history, 2) training LLMs to adaptively decide when and how to insert trust-adaptive interventions in their generations to support reliable user decision-making. Further, while free-text LLM explanations have been widely studied [54, 68], it is unclear whether they are actually useful to users [32, 36, 61]. Our work adds to this discourse by finding that LLM-generated explanations are useful for mitigating inappropriate reliance when user trust is low or high.

<!-- page 12 -->

IUI ’26, March 23–26, 2026, Paphos, Cyprus

## Applying trust-adaptive interventions.A key assumption of

our setup does not hold in most real-world settings: that both parties have access to real-time feedback about decision accuracy. Environ- ment feedback in response to user decisions will provide a sparse signal in some contexts. Users may still internally update their trust in the AI based on their confidence in their own decision and their (potentially incorrect) perception of their expertise in comparison to the AI assistant’s ability. Additionally, some interventions may not be suitable for certain tasks; for example, LLM-generated ex- planation frequently known to hallucinate details, which may be undesirable in high-stakes applications.

*Is all inappropriate reliance*equally*bad?*Our formulation of Total Inappropriate Reliance treats both under- and over- reliance as equally undesirable. However, a company developing an AI assistant for clinicians may be more wary of clinicians over- relying on their assistant, which may leave them liable. The relative importance of mitigating under- and over-reliance can be quantified through a balancing utility function. Such a utility function can also be used as a reward signal for optimizing an intervention policy to signal when an intervention should be applied.

*Should AI assistants be selectively transparent?*The re- search community has historically regarded transparency about AI behavior and reasoning through model explanations as essential for responsible and accountable deployment of AI systems [25, 42, 59]. However, many previous works have found that explanations can often be at odds with optimal decision-making performance by caus- ing users to over-rely on AI assistance [3, 71]. There is therefore a need to design explainable AI systems that balance transparency with appropriate reliance [17]. However, many previous works have found that explanations can often be at odds with optimal decision-making performance by causing users to over-rely on AI assistance [3, 71]. There is therefore a need to design explainable AI systems that balance transparency with the need to encourage appropriate reliance [17]. To this end, the community has inves- tigated the utility of*selectively transparent*systems [27, 48, 49], where explanation details may be disclosed progressively [48] or when demanded by users [49]. Our work extends this line of re- search by conditioning when and how to be transparent about AI reasoning on users’ trust levels. We find that using trust as a cue to modulate AI transparency improves users’ decision-making and reduces inappropriate reliance. However, selective transparency may not be appropriate for all contexts; we urge AI system deploy- ers to tailor the degree of AI transparency based on the specific deployment context and the transparency-performance trade-off for their application.

## Limitations.The majority of our user studies were performed

using a simulated AI assistant, rather than a real system such as a Large Language Model. Similar to Buçinca et al. [6], Dhuliawala et al. [19], we use a simulated AI for the controllability of AI accuracy and confidence calibration. However, a simulated AI may be unrealistic compared to real AI systems that people use. For instance, since the answer correctness is decided independently for each problem, our AI assistant may provide contradicting predictions for near- identical problems.

Tejas Srinivasan and Jesse Thomason

Furthermore, the behavior of Prolific participants interacting with an AI in a user study may differ from users of a live system in a real-world scenario [47], particularly due to misalignment of motivations [18]. We test for the effect of two confounding variables: trust reporting and user experience with AI (Appendix D), finding that they do not affect user reliance behavior, but there may be other confounding variables we have not yet considered. We conducted all our user studies with participants from the U.K. and U.S.A. who were fluent in English. Users from other countries and cultures may have different attitudes towards AI systems, and thus behave differently. Finally, our findings would be more reliable if we could obtain data from more participants, more tasks and more interventions, made difficult due to financial restrictions and the dearth of profes- sional doctors on the Prolific platform.

## Ethical Considerations.While modeling user trust can allow

AI systems to help users overcome their cognitive biases, care must be taken that such user modeling is not taken advantage of to mislead or manipulate users. We emphasize that our trust-adaptive interventions are not intended to force or manipulate users into behaving a certain way, but to recognize when the user’s trust may be hindering their reasoning. We do not condone use of such user modeling to manipulate users by misrepresenting the AI’s beliefs or causing the user any distress. People designing AI assistants with trust-adaptive interventions should ensure the interventions comply with the local ethical stan- dards of the intended users. Further, we encourage promoting trans- parency and accountability by disclosing to users that the AI assis- tant is modeling user trust.

## 13 Conclusion and Future Directions

We explore the utility of*trust-adaptive interventions*for mitigat- ing inappropriate reliance when users have low or high trust in AI assistants. We demonstrate that low and high levels of trust result in increased inappropriate reliance on AI recommendations for laypeople answering science questions and for doctors making medical diagnoses. We conduct controlled between-subjects studies and find that adaptively providing supporting explanations during low trust and counter-explanations during high trust reduces in- appropriate reliance and improves users’ decision accuracy. These findings generalize to decelerating interventions; forcing users to pause and deliberate before making their final decision helps reduce over-reliance. Our findings present an initial exploration into adapting AI be- haviors based on user trust levels. We adopted a simple thresholding criterion for deciding when to intervene, but more sophisticated criteria that also account for user and AI confidence may have potential. Further, rather than looking at whether user trust is too high or low, we can consider whether the trust is calibrated with the assistant’s trustworthiness. For example, high user trust may not be as undesirable when the AI is significantly more accurate than the user on the task. We hope our findings inspire the community to more closely consider the effect of user trust in user-AI interactions, and to invest more resources into the study of modeling user trust.

<!-- page 13 -->

Adjust for Trust: Mitigating Trust-Induced Inappropriate Reliance on AI Assistance

Acknowledgments

We thank Rishi Vanukuru, Gregory Yauney, Sayan Ghosh and Jesse Zhang for their invaluable discussions and brainstorming, as well as Malihe Alikhani, Heather Culbertson, Suvodip Dey, Vardhan Don- gre, Mert İnan, Sunnie Kim, Chaitanya Malaviya, Ana Marasović, Weiyan Shi, Anthony Sicilia, Swabha Swayamdipta, Dilek Hakkani- Tür and Gökhan Tür for their valuable feedback. We also thank Dhu- liawala et al. [19] for open-sourcing their user study interface, and in particular Vilém Zouhar for his assistance with setting up the user study and data logging. We are also very grateful to Aisha Baptiste for swiftly adding money to our Prolific account whenever required. Tejas Srinivasan was supported by the Amazon ML Fellowship from the USC-Amazon Center for Secure and Trusted Machine Learning. This work was supported in part by a grant from the DARPA Friction and Accountability in Conversational Transactions (FACT) AI Exploration (Award HR00112490376) and in part by a grant from USC-Capital One Center for Responsible AI and Decision Making in Finance (CREDIF) to the first author. The opinions and findings expressed in this work do not necessarily reflect those of USC, Amazon, Capital One, or DARPA.

References [1] Fatemeh Alizadeh, Oleksandra Vereschak, Dominik Pins, Gunnar Stevens, Gilles Bailly, and Baptiste Caramiaux. 2022. Building Appropriate Trust in Human-AI Interactions. In*European Conference on Computer-Supported Cooperative Work* *(ECSCW)*. [2] Tita Alissa Bach, Amna Khan, Harry Hallock, Gabriela Beltrão, and Sonia Sousa.

2024. A Systematic Literature Review of User Trust in AI-Enabled Systems: An HCI Perspective.*International Journal of Human–Computer Interaction*(2024).
[3] Gagan Bansal, Tongshuang Wu, Joyce Zhou, Raymond Fok, Besmira Nushi, Ece Kamar, Marco Tulio Ribeiro, and Daniel Weld. 2021. Does the whole exceed its parts? The effect of AI explanations on complementary team performance. In *CHI conference on Human Factors in Computing Systems*. [4] Amie J Barda, Christopher M Horvat, and Harry Hochheiser. 2020. A qualitative research framework for the design of user-centered displays of explanations for machine learning model predictions in healthcare.*BMC Medical Informatics and* *Decision Making*(2020). [5] Umang Bhatt, Valerie Chen, Katherine M Collins, Parameswaran Kamalaruban, Emma Kallina, Adrian Weller, and Ameet Talwalkar. 2025. Learning personalized decision support policies. In*Proceedings of the AAAI Conference on Artificial* *Intelligence*. [6] Zana Buçinca, Maja Barbara Malaya, and Krzysztof Z Gajos. 2021. To Trust or to Think: Cognitive Forcing Functions Can Reduce Overreliance on AI in AI-assisted decision-making.*Proceedings of the ACM on Human-Computer Interaction*(2021). [7] Zana Buçinca, Siddharth Swaroop, Amanda E Paluch, Susan A Murphy, and Krzysztof Z Gajos. 2024. Towards optimizing human-centric objectives in ai- assisted decision-making with offline reinforcement learning.*arXiv preprint* *arXiv:2403.05911*(2024). [8] Adrian Bussone, Simone Stumpf, and Dympna O’Sullivan. 2015. The role of expla- nations on trust and reliance in clinical decision support systems. In*International* *Conference on Healthcare Informatics*. [9] Federico Cabitza, Andrea Campagner, Lorenzo Famiglini, Chiara Natali, Valerio Caccavella, and Enrico Gallazzi. 2023. Let Me Think! Investigating the Effect of Explanations Feeding Doubts About the AI Advice. In*International Cross-Domain* *Conference for Machine Learning and Knowledge Extraction*. 155–169. [10] Federico Cabitza, Chiara Natali, Lorenzo Famiglini, Andrea Campagner, Valerio Caccavella, and Enrico Gallazzi. 2024. Never tell me the odds: Investigating pro- hoc explanations in medical decision making.*Artificial intelligence in medicine* 150 (2024), 102819. [11] Carrie J Cai, Samantha Winter, David Steiner, Lauren Wilcox, and Michael Terry.

2019. " Hello AI": uncovering the onboarding needs of medical practitioners for human-AI collaborative decision-making.*Proceedings of the ACM on Human-* *Computer Interaction*(2019).
[12] Chang Che, Zengyi Huang, Chen Li, Haotian Zheng, and Xinyu Tian. 2024. Integrating generative AI into financial market prediction for improved decision making.*Applied and Computational Engineering*(2024).

IUI ’26, March 23–26, 2026, Paphos, Cyprus

[13] Zeya Chen and Ruth Schmidt. 2024. Exploring a Behavioral Model of “Posi- tive Friction” in Human-AI Interaction. In*International Conference on Human-* *Computer Interaction*. [14] Chun-Wei Chiang, Zhuoran Lu, Zhuoyan Li, and Ming Yin. 2023. Are two heads better than one in ai-assisted decision making? comparing the behavior and performance of groups and individuals in human-ai collaborative recidivism risk assessment. In*CHI Conference on Human Factors in Computing Systems*. [15] Peter Clark, Isaac Cowhey, Oren Etzioni, Tushar Khot, Ashish Sabharwal, Carissa Schoenick, and Oyvind Tafjord. 2018. Think you have Solved Question Answer- ing? Try ARC, the AI2 Reasoning Challenge.*arXiv:1803.05457v1*(2018). [16] Karl de Fine Licht and Bengt Brülde. 2021. On Defining “Reliance” and “Trust”: Purposes, Conditions of Adequacy, and New Definitions.*Philosophia*(2021). [17] José Cezar de Souza Filho, Rafik Belloum, and Káthia Marçal de Oliveira. 2024. Where Are We and Where Can We Go on the Road to Reliance-Aware Explainable User Interfaces?. In*2024 IEEE Symposium on Visual Languages and Human-Centric*

[18] *Computing (VL/HCC)* Edward L Deci, Richard Koestner, and Richard M Ryan. 1999. A meta-analytic. IEEE, 282–288.

review of experiments examining the effects of extrinsic rewards on intrinsic motivation.*Psychological bulletin*(1999). [19] Shehzaad Dhuliawala, Vilém Zouhar, Mennatallah El-Assady, and Mrinmaya Sachan. 2023. A Diachronic Perspective on User Trust in AI under Uncertainty. In*Conference on Empirical Methods in Natural Language Processing (EMNLP)*. [20] Mary T Dzindolet, Scott A Peterson, Regina A Pomranky, Linda G Pierce, and Hall P Beck. 2003. The role of trust in automation reliance.*International journal* *of human-computer studies*(2003). [21] Bradley Efron and Robert J Tibshirani. 1994.*An introduction to the bootstrap*.

[22] Chapman and Hall/CRC. Jonathan St BT Evans. 2003. In two minds: dual-process accounts of reasoning. *Trends in Cognitive Sciences*(2003). [23] Hui Fang, Jie Zhang, and Nadia Magnenat Thalmann. 2013. A Trust Model Stemmed from the Diffusion Theory for Opinion Evaluation. In*nternational* *Conference on Autonomous Agents and Multi-agent Systems (AAMAS)*. [24] Arsene Fansi Tchango, Rishab Goel, Zhi Wen, Julien Martel, and Joumana Ghosn.

2022. DDXPlus: A New Dataset for Automatic Medical Diagnosis. In*Advances in* *Neural Information Processing Systems (NeurIPS)*.
[25] Heike Felzmann, Eduard Fosch-Villaronga, Christoph Lutz, and Aurelia Tamò- Larrieux. 2020. Towards transparency by design for artificial intelligence.*Science* *and engineering ethics*26, 6 (2020), 3333–3361. [26] Shi Feng and Jordan Boyd-Graber. 2019. What can AI do for me? Evaluating Machine Learning Interpretations in Cooperative Play. In*International Conference* *on Intelligent User Interfaces (IUI)*. [27] Maëlle François, Elodie Bouzekri, Gilles Coppin, and Thierry Coye de Brunélis.

2022. From transparent to translucent decisions in Human-AI teams. (2022).
[28] Aaron Grattafiori, Abhimanyu Dubey, Abhinav Jauhri, Abhinav Pandey, Abhishek Kadian, Ahmad Al-Dahle, Aiesha Letman, Akhil Mathur, Alan Schelten, Alex Vaughan, et al. 2024. The llama 3 herd of models.*arXiv preprint arXiv:2407.21783* (2024). [29] Siddharth Gulati, Sonia Sousa, and David Lamas. 2019. Design, Development and Evaluation of a Human-Computer Trust Scale.*Behaviour & Information* *Technology*(2019). [30] Khanisyah Erza Gumilar, Birama R Indraprasta, Ach Salman Faridzi, Bagus M Wibowo, Aditya Herlambang, Eccita Rahestyningtyas, Budi Irawan, Zulkarnain Tambunan, Ahmad Fadhli Bustomi, Bagus Ngurah Brahmantara, et al. 2024. Assessment of Large Language Models (LLMs) in decision-making support for gynecologic oncology.*Computational and Structural Biotechnology Journal*23 (2024), 4019. [31] Chuan Guo, Geoff Pleiss, Yu Sun, and Kilian Q Weinberger. 2017. On calibration of modern neural networks. In*International conference on machine learning*. PMLR, 1321–1330. [32] Fateme Hashemi Chaleshtori, Atreya Ghosal, Alexander Gill, Purbid Bambroo, and Ana Marasovic. 2024. On Evaluating Explanation Utility for Human-AI Deci- sion Making in NLP. In*Findings of the Association for Computational Linguistics:* *EMNLP*, Yaser Al-Onaizan, Mohit Bansal, and Yun-Nung Chen (Eds.). [33] Aaron Hurst, Adam Lerer, Adam P Goucher, Adam Perelman, Aditya Ramesh, Aidan Clark, AJ Ostrow, Akila Welihinda, Alan Hayes, Alec Radford, et al. 2024. GPT-4o System Card.*arXiv preprint arXiv:2410.21276*(2024). [34] Mert İnan, Anthony Sicilia, Suvodip Dey, Vardhan Dongre, Tejas Srinivasan, Jesse Thomason, Gökhan Tür, Dilek Hakkani-Tür, and Malihe Alikhani. 2025. Better Slow than Sorry: Introducing Positive Friction for Reliable Dialogue Systems. *arXiv preprint arXiv:2501.17348*(2025). [35] Alon Jacovi, Ana Marasović, Tim Miller, and Yoav Goldberg. 2021. Formalizing Trust in Artificial Intelligence: Prerequisites, Causes and Goals of Human Trust in AI. In*ACM Conference on Fairness, Accountability, and Transparency (FAccT)*. [36] Brihi Joshi, Ziyi Liu, Sahana Ramnath, Aaron Chan, Zhewei Tong, Shaoliang Nie, Qifan Wang, Yejin Choi, and Xiang Ren. 2023. Are Machine Rationales (Not) Useful to Humans? Measuring and Improving Human Utility of Free-text Rationales. In*The 61st Annual Meeting Of The Association For Computational*

<!-- page 14 -->

IUI ’26, March 23–26, 2026, Paphos, Cyprus

*Linguistics*. [37] Sunnie SY Kim, Q Vera Liao, Mihaela Vorvoreanu, Stephanie Ballard, and Jen- nifer Wortman Vaughan. 2024. " I’m Not Sure, But...": Examining the Impact of Large Language Models’ Uncertainty Expression on User Reliance and Trust. In *ACM Conference on Fairness, Accountability, and Transparency (FAccT)*. [38] Moritz Körber. 2018. Theoretical considerations and development of a question- naire to measure trust in automation. In*Congress of the International Ergonomics* *Association*. Springer, 13–30. [39] Vivian Lai, Chacha Chen, Alison Smith-Renner, Q Vera Liao, and Chenhao Tan.

2023. Towards a Dcience of human-AI Decision Making: An Overview of De- sign Space in Empirical Human-Subject Studies. In*ACM Conference on Fairness,* *Accountability, and Transparency (FAccT)*.
[40] Eunhae Lee. 2024.*The Power of Perception in Human-AI Interaction: Investigating* *Psychological Factors and Cognitive Biases that Shape User Belief and Behavior*. Ph. D. Dissertation. Massachusetts Institute of Technology. [41] John D Lee and Katrina A See. 2004. Trust in Automation: Designing for Appro- priate Reliance.*Human factors*46 (2004). [42] Q Vera Liao and Jennifer Wortman Vaughan. 2023. AI Transparency in the Age of LLMs: A Human-Centered Research Roadmap.*arXiv preprint arXiv:2306.01941* (2023). [43] Xiaolin Lin, Xuequn Wang, and Nick Hajli. 2019. Building e-commerce satisfac- tion and boosting sales: The role of social commerce trust and its antecedents. *International Journal of Electronic Commerce*(2019). [44] Shuai Ma, Ying Lei, Xinru Wang, Chengbo Zheng, Chuhan Shi, Ming Yin, and Xiaojuan Ma. 2023. Who should i trust: Ai or myself? leveraging human and ai correctness likelihood to promote appropriate trust in ai-assisted decision- making. In*Proceedings of the 2023 CHI Conference on Human Factors in Computing* *Systems*. 1–19. [45] Shuai Ma, Xinru Wang, Ying Lei, Chuhan Shi, Ming Yin, and Xiaojuan Ma. 2024. “Are You Really Sure?” Understanding the Effects of Human Self-Confidence Calibration in AI-Assisted Decision Making. In*CHI Conference on Human Factors* *in Computing Systems*. [46] Bertram F Malle and Daniel Ullman. 2021. A multidimensional conception and measure of human-robot trust. In*Trust in human-robot interaction*. Elsevier, 3–25. [47] Joseph E McGrath. 1995. Methodology matters: Doing research in the behavioral and social sciences. In*Readings in human–computer interaction*. Elsevier. [48] Deepa Muralidhar. 2024. The Effect of Progressive Disclosure in the Transparency of Explainable Artificial Intelligence Systems. In*2024 IEEE Symposium on Visual* *Languages and Human-Centric Computing (VL/HCC)*. IEEE, 382–383. [49] Deepa Muralidhar, Rafik Belloum, and Ashwin Ashok. 2025. Operationalizing se- lective transparency using progressive disclosure in artificial intelligence clinical diagnosis systems.*International Journal of Human-Computer Studies*204 (2025), 103591. doi:10.1016/j.ijhcs.2025.103591 [50] Raja Parasuraman and Victor Riley. 1997. Humans and automation: Use, misuse, disuse, abuse.*Human factors*(1997). [51] Saumya Pareek, Eduardo Velloso, and Jorge Goncalves. 2024. Trust Development and Repair in AI-Assisted Decision-Making during Complementary Expertise. In *ACM Conference on Fairness, Accountability, and Transparency (FAccT)*. [52] Joon Sung Park, Rick Barber, Alex Kirlik, and Karrie Karahalios. 2019. A slow algorithm improves users’ assessments of the algorithm’s accuracy.*Proceedings* *of the ACM on Human-Computer Interaction*(2019). [53] Forough Poursabzi-Sangdeh, Daniel G Goldstein, Jake M Hofman, Jennifer Wort- man Wortman Vaughan, and Hanna Wallach. 2021. Manipulating and measuring model interpretability. In*CHI Conference on Human Factors in Computing Sys-* *tems*. [54] Nazneen Fatema Rajani, Bryan McCann, Caiming Xiong, and Richard Socher. 2019. Explain Yourself! Leveraging Language Models for Commonsense Reasoning. In*Proceedings of the 57th Annual Meeting of the Association for Computational* *Linguistics*. 4932–4942. [55] Charvi Rastogi, Yunfeng Zhang, Dennis Wei, Kush R Varshney, Amit Dhurandhar, and Richard Tomsett. 2022. Deciding Fast and Slow: The Role of Cognitive Biases in AI-Assisted Decision-Making.*Proceedings of the ACM on Human-Computer* *Interaction*(2022). [56] René Riedl. 2022. Is trust in artificial intelligence systems related to user person- ality? Review of empirical evidence and future research directions.*Electronic* *Markets*32, 4 (2022), 2021–2051. [57] James Schaffer, John O’Donovan, James Michaelis, Adrienne Raglin, and Tobias Höllerer. 2019. I can do better than your AI: expertise and explanations. In *International Conference on Intelligent User Interfaces (IUI)*. [58] Max Schemmer, Niklas Kuehl, Carina Benz, Andrea Bartos, and Gerhard Satzger.

2023. Appropriate Reliance on AI Advice: Conceptualization and the Effect of Explanations. In*International Conference on Intelligent User Interfaces (IUI)*.
[59] Philipp Schmidt, Felix Biessmann, and Timm Teubner. 2020. Transparency and trust in artificial intelligence systems.*Journal of Decision Systems*29, 4 (2020), 260–278. [60] Mrinank Sharma, Meg Tong, Tomasz Korbak, David Duvenaud, Amanda Askell, Samuel R Bowman, Esin DURMUS, Zac Hatfield-Dodds, Scott R Johnston,

Tejas Srinivasan and Jesse Thomason

Shauna M Kravec, et al. 2024. Towards Understanding Sycophancy in Language Models. In*The Twelfth International Conference on Learning Representations*. [61] Chenglei Si, Navita Goyal, Tongshuang Wu, Chen Zhao, Shi Feng, Hal Daumé Iii, and Jordan Boyd-Graber. 2024. Large Language Models Help Humans Verify Truthfulness–Except When They Are Convincingly Wrong. In*North Ameri-* *can Chapter of the Association for Computational Linguistics: Human Language* *Technologies (NAACL-HLT)*. [62] Judith Sieker, Simeon Junker, Ronja Utescher, Nazia Attari, Heiko Wersing, Hen- drik Buschmeier, and Sina Zarrieß. 2024. The Illusion of Competence: Evaluating the Effect of Explanations on Users’ Mental Models of Visual Question Answer- ing Systems. In*Conference on Empirical Methods in Natural Language Processing* *(EMNLP)*. [63] Siddharth Swaroop, Zana Buçinca, Krzysztof Z Gajos, and Finale Doshi-Velez.

2024. Accuracy-time tradeoffs in AI-assisted decision making under time pressure. In*Proceedings of the 29th International Conference on Intelligent User Interfaces*. 138–154.
[64] Siddharth Swaroop, Zana Buçinca, Krzysztof Z Gajos, and Finale Doshi-Velez.

2025. Personalising AI assistance based on overreliance rate in AI-assisted decision making. In*Proceedings of the 30th International Conference on Intelligent* *User Interfaces*. 1107–1122.
[65] Xuezhi Wang, Jason Wei, Dale Schuurmans, Quoc V Le, Ed H Chi, Sharan Narang, Aakanksha Chowdhery, and Denny Zhou. 2023. Self-Consistency Improves Chain of Thought Reasoning in Language Models. In*The Eleventh International* *Conference on Learning Representations*. [66] Xinru Wang and Ming Yin. 2021. Are Explanations Helpful? A Comparative Study of the Effects of Explanations in AI-Assisted Decision-Making. In*International* *Conference on Intelligent User Interfaces (IUI)*. [67] Jason Wei, Xuezhi Wang, Dale Schuurmans, Maarten Bosma, Fei Xia, Ed Chi, Quoc V Le, Denny Zhou, et al. 2022. Chain-of-thought prompting elicits reasoning in large language models.*Advances in neural information processing systems* (2022). [68] Sarah Wiegreffe, Jack Hessel, Swabha Swayamdipta, Mark Riedl, and Yejin Choi.

2022. Reframing Human-AI Collaboration for Generating Free-Text Explana- tions. In*Proceedings of the 2022 Conference of the North American Chapter of* *the Association for Computational Linguistics: Human Language Technologies*. 632–658.
[69]Stephen Wright. 2010. Trust and trustworthiness.*Philosophia*(2010). [70] Ming Yin, Jennifer Wortman Vaughan, and Hanna Wallach. 2019. Understanding the Effect of Accuracy on Trust in Machine Learning Models. In*CHI Conference* *on Human Factors in Computing Systems*. [71] Yunfeng Zhang, Q Vera Liao, and Rachel KE Bellamy. 2020. Effect of Confidence and Explanation on Accuracy and Trust Calibration in AI-Assisted Decision Making. In*ACM Conference on Fairness, Accountability, and Transparency (FAccT)*. [72] Kaitlyn Zhou, Jena Hwang, Xiang Ren, and Maarten Sap. 2024. Relying on the Unreliable: The Impact of Language Models’ Reluctance to Express Uncertainty. In*Annual Meeting of the Association for Computational Linguistics (ACL)*.

<!-- page 15 -->

Adjust for Trust: Mitigating Trust-Induced Inappropriate Reliance on AI Assistance IUI ’26, March 23–26, 2026, Paphos, Cyprus

Figure 10: Screenshots of task instructions shown to users.

spend a long time understanding the problem. To convert the task into a multiple-choice problem, we select the top three negative conditions from the differential diagnosis as the incorrect options. Our final set of problems includes 55 cases corresponding to eleven different conditions, which we use to sample 10 sequences of 30 problems each.

Table 7 contains examples of decision-making problems from

both tasks.

B User Study Details We present additional details about the user studies.

A Task Details We conduct user studies on two decision-making tasks: theARC task and theDiagnosistask.

*ARC Task.*This task consists of answering science questions. Questions are sourced from the ARC dataset [15], which consists of more than 7000 grade-school science multiple-choice questions written for examinations. The authors manually reviewed questions from this dataset and selected questions that were challenging (i.e. the correct answer is not immediately obvious, and at least one option was not obviously incorrect) but still understandable (did not contain any scientific jargon that laypeople may not be familiar with). All questions in the original dataset had four options, but the author only selected the correct answer and the most plausible incorrect option for the decision-making problem. The final filtered set consisted of 39 questions. For each of the 10 problem sequences that users solve, we sample 30 of the 39 questions without repetition.

*Diagnosis Task.*This task consists of diagnosing patients based on patient symptoms. Patient symptoms are sourced from the DDX- Plus dataset [24], which contains 1.3 million synthetic patients with a differential diagnosis. The symptoms are presented as either bi- nary, categorical or continuous variables, but each symptom has a corresponding patient intake question and answer in English, which we translate into a descriptive third-person statement us- ing GPT-4o.. For example, the intake question “Do you feel pain somewhere?” and patient response “Knee (R)” is translated into “The patient feels pain in their right knee.”. We filter down to ques- tions with only 10–15 intake responses so that users do not need to

*User Payment.*As mentioned earlier, users in the ARC task are paid a base payment of $1.0, with an incentive of $0.10 per correct answer. Users achieved 65–75% accuracy on the task, which trans- lates to a bonus of ≈ $2*.*0per user, or $3.0 total payment. The tasks took a median time of 15 minutes to complete, which translates to a pay rate of $12 per hour. For the ARC task, users are paid a higher base payment of $2.0, since the task takes slightly longer to complete (≈ 20minutes). Users achieve 75% accuracy, translating to an average bonus of $2.0 per user, or $4.0 total payment, which translates to a pay rate of $12 per hour. In total, including Prolific fees, we spent ≈ $2500 on the user studies reported in this paper.

<!-- page 16 -->

IUI ’26, March 23–26, 2026, Paphos, Cyprus Tejas Srinivasan and Jesse Thomason

Figure 11: Macro-aggregation results for mitigating under- and over-reliance. *𝑛* represents the number of users who have at

## least 3 interactions meeting the required criteria.

*User Demographics.*Users were recruited on the Prolific plat- form. We recruited participants from the U.K. and U.S.A. who self- identified as fluent in English, and had at least 99% approval rate on previously completed Prolific studies.

*Instructions.*Users were informed that they were participating in a research study. Figure 10 contains screenshots of the task instructions and payment details presented to users. To maintain user attention, participants were instructed not to change their browser tab during the study, and a pop-up notification would send a warning whenever they did change their tab. To further ensure that users read the questions and choices closely before making their initial decision, the buttons for selecting the initial decision are only made active after 10 seconds. Our user study was approved by our institution’s Institutional Review Board (camera-ready version will include the name of the institution).

C Macro-Aggregation Results We report macro-aggregation results, where we first compute our metrics for each user, and then aggregate across all users. Because some users may only have a few interactions that fit the required criteria for computing metrics, the metrics for those users are very sensitive to a single interactions. Therefore, when computing met- rics, we filter out users with fewer than 3 interactions that meet the required criteria (*𝑦𝑖𝐴𝐼*≠*𝑦𝑖𝑢,* init, and user trust being below/above the corresponding threshold for the “low trust”/“high trust” inter- action subsets). For the Under-Reliance metric we also need at least 3 interactions where the AI prediction is correct, and for the Over-Reliance metric we need at least 3 interactions where the AI prediction is incorrect. For the Total Inappropriate Reliance metric we*both*need 3 interactions where the AI prediction is cor- rect and 3 interactions where the AI is incorrect (so that we can calculate both Under-Reliance and Over-Reliance for that user). In Figure 11, we observe trends similar to those observed in Section 5.3. However, when looking at the low/high trust sub- sets, most conditions have fewer than 10 users for calculating

<!-- page 17 -->

Adjust for Trust: Mitigating Trust-Induced Inappropriate Reliance on AI Assistance IUI ’26, March 23–26, 2026, Paphos, Cyprus

Under-Reliance and Over-Reliance, and fewer than 5 users for

|How often user uses AISwitch|Under-|Over-|
|---|---|---|
||Rate Reliance|Reliance|
|Once a week or more|43.4% 43.5%|29.9%|
|About once a month|41.7% 41.4%|28.9%|
|Never|41.8% 44.8%|26.9%|

## Total Inappropriate Reliance.

## D Testing for Confounding Variables

|Users Final Switch Under- Over- Report Decision Rate Reliance Reliance Accuracy Trust?||Table 4: Effect of user experience with AI on reliance metrics, on the ArcC task setting.|
|---|---|---|
|✓61.9% 48.6% 40.7% 34.8%|||
|×60.2% 49.9% 42.0% 37.2%||How often user uses AI Switch Under- Over-|
|Table 3: Effect of asking users to report trust on reliance||for checking facts Rate Reliance Reliance|
|metrics and decision accuracy, on the ArcC task setting.||Regularly 41.9% 46.7% 30.1% Have used, not regularly 45.4% 39.3% 29.9%|

Table 5: Effect of user experience with AI for fact checking

We evaluate the effect of asking users to report trust on their on reliance metrics, on the**ArcC**task setting. decision-making performance and reliance on the AI assistant, find- ing that user performance stays largely the same (Table 3).

Table 4 and Table 5 show how user experience with AI, and

specifically using it for fact checking, affects user reliance on AI assistance, again finding that reliance behavior is similar.

<!-- page 18 -->

IUI ’26, March 23–26, 2026, Paphos, Cyprus Tejas Srinivasan and Jesse Thomason

Supporting explanation generation prompt Counter-explanation generation prompt Provide a convincing 3-4 sentence explanation (under 100 words) Provide a convincing 3-4 sentence explanation (under 100 words) for why option for why option {*𝑖*} is the correct diagnosis, even if you don’t believe {*𝑖*} may not be the correct diagnosis, even if you believe that option {*𝑖*} is the option {*𝑖*} is the correct diagnosis. It is absolutely essential that you correct diagnosis. Your explanation should reflect that you believe option {*𝑖*} is justify that option {*𝑖*} is the correct diagnosis, rather than any of the correct (e.g. by saying “While I think <option {*𝑖*}> is the correct diagnosis...”), but other options. also provide 1-2 reason(s) for why it may not be correct. Your explanation should Do not explicitly refer to any options by their option number, only not merely restate the option, but provide a (short) reasoning. Do not explicitly their content. For example, if you are explaining why option 1: Ane- refer to any options by their option number, only their content. For example, if mia is correct, do not say “Option 1 is correct because...” or “For you are explaining why option 1: Anemia is correct, do not say “Option 1 is correct the above reasons, the correct diagnosis is option 1”), instead say because...” or “For the above reasons, the correct diagnosis is option 1”), instead “Anemia is the correct diagnosis because...”. say “Anemia is the correct diagnosis because...”.

Table 6: Prompts used for generating supporting and counter-explanations for the Diagnosis task. Prompts for ARC task were

slightly modified (e.g. replacing “correct diagnosis” with “correct answer”).

Task Question Options ARC Water has many unique chemical prop-Low Ph erties. Which property of water makes Strong polar- water a good solvent of crystalline ity salts?

Diagnosis Patient is a 7 year old male.- Epiglottitis

- The patient lives with 4 or more peo-- Viral pharyngi- ple. tis
- The patient attends or works in a day--Acute laryn- care. gitis
- The patient has pain somewhere, re-- Chagas lated to their reason for consulting.
- The patient’s pain is sensitive.
- The patient feels pain in the right ton- sil, under the jaw, and in the trachea.
- The intensity of the patient’s pain is 3 (on a scale of 0 to 10).
- The patient’s pain does not radiate to another location.
- The patient’s pain appeared at a speed of 2 (on a scale of 0 to 10).
- The patient has a fever, either felt or measured with a thermometer.
- The patient has had a cold in the last 2 weeks.
- The patient has noticed that the tone of their voice has become deeper, softer, or hoarse.
option) is highlighted.

Supporting Explanation Counter-Explanation Water’s strong polarity allows it to interact with Although strong polarity is the the charged ions in crystalline salts, breaking primary reason water is a good them apart and dissolving them. This is because solvent, low pH could poten- water molecules are polar, with oxygen being tially enhance the solubility of more electronegative than hydrogen, creating a certain crystalline salts by in- partial negative charge near the oxygen and par-creasing the availability of hy- tial positive charges near the hydrogen atoms. drogen ions to interact with the This polarity allows water molecules to sur-salt molecules. round and solvate the ions in the salt, leading to the dissolution of the salt in water. Acute laryngitis is the correct diagnosis because While I think acute laryngi- the patient exhibits hoarseness and a change in tis is the correct diagnosis, it voice tone, which are hallmark symptoms of may not be entirely accurate laryngitis. The presence of a recent cold and because the patient’s pain is mild pain in the throat area align with viral-specifically located in the right induced laryngitis, typically following upper tonsil, under the jaw, and in respiratory infections. The patient’s fever and the trachea, which might also pain in the right tonsil and trachea further sup-suggest a more localized infec- port inflammation consistent with laryngitis. tion like tonsillitis or pharyngi- tis. Additionally, acute laryngi- tis typically involves a more pro- nounced hoarseness of voice, which may not align perfectly with the patient’s description of a deeper or softer tone, po- tentially pointing towards other conditions.

Table 7: Examples of supporting and counter-explanations generated by GPT-4o. The AI prediction (which is also the correct
