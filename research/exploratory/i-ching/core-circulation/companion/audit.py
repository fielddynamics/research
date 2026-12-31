import fitz
d=fitz.open('book.pdf')
for i,p in enumerate(d):
 t=p.get_text().split()
 print(i+1,len(t),round(max([b[3] for b in p.get_text('blocks') if b[3]<600]+[0])), ' '.join(t[6:14]),'...',' '.join(t[-5:]))
