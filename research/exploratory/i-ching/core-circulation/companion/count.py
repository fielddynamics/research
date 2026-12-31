from pathlib import Path
import re
def remove(s,pattern,count=1):
 while (m:=re.search(pattern,s)):
  start=m.start()
  i=m.end()
  for _ in range(count):
   assert s[i]=='{',s[i:i+100]
   nest=1
   i+=1
   while nest:
    if s[i] in '{}' and s[i-1]!='\\':nest+=(1 if s[i]=='{' else -1)
    i+=1
  s=s[:start]+' '+s[i:]
 return s
def count(s):
 s=remove(s,r'\\fullproof')
 s=remove(s,r'\\fig(?=\{)',3)
 s=remove(s,r'\\partrow',3)
 s=remove(s,r'\\(?:cont|label|Needspace|kicker)(?=\{)')
 s=remove(s,r'\\textbf(?=\{Theorem)')
 s=re.sub(r'\\begin\{(tabular|longtable|table|minipage)\}.*?\\end\{\1\}', ' ',s,flags=re.S)
 s=re.sub(r'\\begin\{aside\}\{.*?\}|\\(?:begin|end)\{[^}]+\}|\\\[.*?\\\]|\\\(.*?\\\)|\$.*?\$',' ',s,flags=re.S)
 s=re.sub(r'\\[A-Za-z]+\*?|\\[^\w]',' ',s)
 return len(re.findall(r"[^\W\d_]+(?:[-'’][^\W\d_]+)*|\d+(?:\.\d+)?",s))
s=Path(__file__).with_name("body.tex").read_text()
for ch in re.split(r'\\unit\{(?:one|two|three|sources)\}.*?\n',s)[1:4]:
 parts=re.split(r'\\sect\{\w+\}\{\d+\}\{.*?\}\n',ch)
 print([count(item) for item in parts],sum(count(item) for item in parts))
