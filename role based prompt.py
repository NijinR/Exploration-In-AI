import pandas as pd
from google.colab import files
uploaded = files.upload()
df = pd.read_csv(&quot;experiment_11_prompting_techniques.csv&quot;)
positive_words = {&quot;quick&quot;, &quot;perfectly&quot;, &quot;excellent&quot;, &quot;helpful&quot;, &quot;love&quot;, &quot;early&quot;, &quot;great&quot;}
negative_words = {&quot;poor&quot;, &quot;dull&quot;, &quot;stopped&quot;, &quot;broken&quot;, &quot;slow&quot;, &quot;unavailable&quot;}
def sentiment_demo(sentence):
words = set(sentence.lower().replace(&quot;.&quot;, &quot;&quot;).replace(&quot;,&quot;, &quot;&quot;).split())
score = len(words &amp; positive_words) - len(words &amp; negative_words)
return &quot;Positive&quot; if score &gt; 0 else &quot;Negative&quot; if score &lt; 0 else &quot;Neutral&quot;
def construct_prompt(row):
role = row[&quot;Role&quot;]
task = row[&quot;Task&quot;]
text = row[&quot;Input_Text&quot;]
technique = row[&quot;Technique&quot;]
if technique == &quot;Zero-Shot&quot;:
return f&quot;You are a {role}. {task}: {text}&quot;
if technique == &quot;One-Shot&quot;:
return (f&quot;You are a {role}. {task}. Example: &quot;
f&quot;{row[&#39;Example_Input&#39;]} -&gt; {row[&#39;Example_Output&#39;]}. New input: {text}&quot;)
if technique == &quot;Few-Shot&quot;:
return (f&quot;You are a {role}. {task}. Examples: &quot;
&quot;Excellent service -&gt; Positive; Poor quality -&gt; Negative. &quot;
f&quot;New input: {text}&quot;)
return f&quot;Act as a {role}. {task}: {text}&quot;
print(&quot;----- ROLE-BASED AND EXAMPLE-BASED PROMPTING -----&quot;)
for _, row in df.iterrows():
prompt = construct_prompt(row)
if &quot;sentiment&quot; in row[&quot;Task&quot;].lower():
response = sentiment_demo(row[&quot;Input_Text&quot;])
elif &quot;priority&quot; in row[&quot;Task&quot;].lower():
response = &quot;High&quot; if &quot;unavailable&quot; in row[&quot;Input_Text&quot;].lower() else &quot;Low&quot;
else:
response = &quot;Suggested rewrite: Please share the project file at your earliest
convenience.&quot;
print(f&quot;\nID: {row[&#39;Example_ID&#39;]} | Technique: {row[&#39;Technique&#39;]}&quot;)
print(&quot;Constructed prompt:&quot;, prompt)
print(&quot;Python demonstration response:&quot;, response)
print(&quot;\nDemonstration completed. Responses use predefined Python rules, not a live
LLM.&quot;)



