import docx
from xml.etree import ElementTree as ET

doc = docx.Document(r'c:\PRJ-530\FINALREPORT\FRIEND.docx')
p323 = doc.paragraphs[323]
p324 = doc.paragraphs[324]
p325 = doc.paragraphs[325]

print("P323 style:", p323.style.name, "alignment:", p323.alignment)
print("P323 text:", repr(p323.text))
print("P323 XML:", ET.tostring(p323._p, encoding='unicode'))

print("P324 style:", p324.style.name, "alignment:", p324.alignment)
print("P324 text:", repr(p324.text))
print("P324 XML:", ET.tostring(p324._p, encoding='unicode'))

print("P325 style:", p325.style.name, "alignment:", p325.alignment)
print("P325 text:", repr(p325.text))
print("P325 XML:", ET.tostring(p325._p, encoding='unicode'))
