from PIL import Image

img_mail = Image.open(r'c:\PRJ-530\apendixC\acceptance mail proof.png')
print('acceptance mail proof.png:', img_mail.size, img_mail.format, img_mail.mode)

img_plag = Image.open(r'c:\PRJ-530\research_figures\fig_plagiarism_report.png')
print('fig_plagiarism_report.png:', img_plag.size, img_plag.format, img_plag.mode)

img_sdg = Image.open(r'c:\PRJ-530\research_figures\fig_sdg_alignment.png')
print('fig_sdg_alignment.png:', img_sdg.size, img_sdg.format, img_sdg.mode)
