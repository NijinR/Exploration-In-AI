import pandas as pd
from google.colab import files
# Upload the input CSV file
uploaded = files.upload()
df = pd.read_csv(&quot;experiment_10_prompt_evaluation.csv&quot;)
def evaluate_prompt(prompt):
text = prompt.lower()
features = {
&quot;Role&quot;: any(word in text for word in [&quot;act as&quot;, &quot;you are&quot;]),
&quot;Context&quot;: any(word in text for word in [&quot;student&quot;, &quot;manager&quot;, &quot;college&quot;,
&quot;project&quot;, &quot;report&quot;]),
&quot;Clear task&quot;: any(word in text for word in [&quot;explain&quot;, &quot;draft&quot;, &quot;review&quot;,
&quot;summarize&quot;, &quot;compare&quot;]),
&quot;Constraints&quot;: any(word in text for word in [&quot;words&quot;, &quot;bullet&quot;, &quot;under&quot;, &quot;three&quot;,
&quot;five&quot;]),
&quot;Output format&quot;: any(word in text for word in [&quot;table&quot;, &quot;subject&quot;, &quot;bullet
points&quot;, &quot;example&quot;])
}
return sum(features.values()), features
print(&quot;----- PROMPT DESIGN AND EVALUATION -----&quot;)
for _, row in df.iterrows():
weak_score, _ = evaluate_prompt(row[&quot;Weak_Prompt&quot;])
improved_score, features = evaluate_prompt(row[&quot;Improved_Prompt&quot;])
print(f&quot;\nPrompt ID: {row[&#39;Prompt_ID&#39;]} | Task: {row[&#39;Task&#39;]}&quot;)
print(f&quot;Weak prompt score : {weak_score}/5&quot;)
print(f&quot;Improved prompt score : {improved_score}/5&quot;)
print(&quot;Satisfied features :&quot;, &quot;, &quot;.join(k for k, v in features.items() if v))
print(&quot;Evaluation :&quot;, &quot;Improved&quot; if improved_score &gt; weak_score else
&quot;Needs review&quot;)
df[&quot;Weak_Score&quot;] = df[&quot;Weak_Prompt&quot;].apply(lambda x: evaluate_prompt(x)[0])
df[&quot;Improved_Score&quot;] = df[&quot;Improved_Prompt&quot;].apply(lambda x: evaluate_prompt(x)[0])
print(&quot;\n----- OVERALL SUMMARY -----&quot;)
print(&quot;Average weak prompt score :&quot;, round(df[&quot;Weak_Score&quot;].mean(), 2))
print(&quot;Average improved prompt score:&quot;, round(df[&quot;Improved_Score&quot;].mean(), 2))
print(&quot;\nEvaluation completed. This is a rule-based prompt-quality checklist, not an LLM
evaluation.&quot;)

