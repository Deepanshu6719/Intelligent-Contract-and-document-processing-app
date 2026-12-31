import re 

def count_clauses(text:str)->int:
    count=0
    pattern=r"^(\d+)\.\s+(.+)$"
    
    for line in text.splitlines():
        match=re.match(pattern,line.strip())
        
        if match:
            count+=1
    return count