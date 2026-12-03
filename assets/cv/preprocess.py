"""
Process ../../_data folder into tex documents
"""
import re
import yaml
from pathlib import Path

DATA_DIR = Path("../../_data/")
TEX_DIR = Path("auto_sections/")
TAB_HEADER = r"\noindent\begin{tabular}{ p{\leftwidth} | p{\rightwidth}}"
TAB_FOOTER = "\n\\end{tabular}"
FILE_HEADER = f"%THIS FILE WAS AUTO-GENERATED\n"

def markdown_to_latex(text):
    # URL
    pattern = r'\[([^\]]+)\]\(([^)]+)\)'
    replacement = r'\\href{\2}{\1}'
    text = re.sub(pattern, replacement, text)
    # emph
    text = re.sub(r'\*(?!\s)([^*]+?)(?<!\s)\*', r'\\emph{\1}', text)
    # code
    text = re.sub(r'``([^`]+)``', r'\\texttt{\1}', text)

    return text.replace("&", r"\&")

def main():
    # create auto section directory
    TEX_DIR.mkdir(parents=True, exist_ok=True)
    # read education yaml
    with open(DATA_DIR / "education.yml", "r") as file:
        edu_data = yaml.load(file, Loader=yaml.SafeLoader)
    # write to education tex
    with open(TEX_DIR / "education.tex", "w") as file:
        file.write(FILE_HEADER)
        file.write(TAB_HEADER)
        for i, entry in enumerate(edu_data):
            # parse entry to string
            year = f"\n{entry["start-year"]} -- {entry["end-year"]}"
            info = rf"{entry["degree"]} \newline {entry["location"]}"
            if "advisor" in entry.keys():
                info += rf"\newline Advisor: {entry["advisor"]}"
            info = info.replace("&", "\\&")
            file.write(rf"{year} & {info} \\")
            if i < len(edu_data)-1:
                file.write(r"\\")
        file.write(TAB_FOOTER)

    # process repositories.yml
    with open(DATA_DIR / "repositories.yml", "r") as file:
        repo_data = yaml.load(file, Loader=yaml.SafeLoader)
    # write to repositories.tex
    with open(TEX_DIR / "repositories.tex", "w") as file:
        file.write(FILE_HEADER)
        users = ""
        users = [users.join(fr"\texttt{{\href{{https://github.com/{user}}}{{{user}}}}}, ") for user in repo_data["github_users"]][0][:-2]
        #file.write(f"{{\\centering \\emph{{My open-source software contributions are made from the}} {users} \\emph{{GitHub account.}}\\par}}")
        #file.write(r"\vspace{1em}")

        # begin write to table
        file.write(TAB_HEADER)
        for i, entry in enumerate(repo_data["github_repos"]):
            # parse entry to string
            name = entry["name"]
            org, repo = name.split("/")
            if len(org) > 15:
                # try to split camel case

                camel = re.findall(r'[A-Z][a-z]*', org)
                name = r"\newline ".join(camel) + "/" + repo
            name = name.replace("/", r"/\newline ")
            name = r"\href{https://github.com/" + entry["name"] + r"}{\texttt{" + name + "}}"

            contributions = markdown_to_latex(entry["contributions"]).replace("_", r"\_")
            file.write(rf"{name} & {contributions}\\")
            if i < len(repo_data["github_repos"])-1:
                file.write(r"\\")
                file.write("\n")
        file.write(TAB_FOOTER)

    # process students.yml
    with open(DATA_DIR / "students.yml", "r") as file:
        stu_data = yaml.load(file, Loader=yaml.SafeLoader)

    # write to students.tex
    with open(TEX_DIR / "students.tex", "w") as file:
        # NOTE: for now, just process undergrads
        undergrads = stu_data["Undergraduates"]
        file.write(FILE_HEADER)
        file.write(TAB_HEADER)
        for i, undergrad in enumerate(undergrads):
            year = f"\n{undergrad["start-year"]} -- {undergrad["end-year"]}"
            info = f"{undergrad["name"]} ({undergrad["school"]})\\newline {undergrad["description"]}"
            file.write(rf"{year} & {info} \\")
            if i < len(undergrads)-1:
                file.write(r"\\")
                file.write("\n")
        file.write(TAB_FOOTER)

    # process research.yml
    with open(DATA_DIR / "research.yml", "r") as file:
        research_data = yaml.load(file, Loader=yaml.SafeLoader)

    # write to research.tex
    with open(TEX_DIR / "research.tex", "w") as file:
        file.write(FILE_HEADER)
        file.write(TAB_HEADER)
        for i, research in enumerate(research_data):
            year = f"\n{research["start-year"]} -- {research["end-year"]}"
            info = rf"{research["title"]} -- {{\bf {research["description"]} }}\newline {markdown_to_latex(research["advisor"])}\newline {research["institution"]}"
            file.write(rf"{year} & {info} \\")
            if i < len(research_data)-1:
                file.write(r"\\")
                file.write("\n")
        file.write(TAB_FOOTER)

    # preprocess seminars.yml
    with open(DATA_DIR / "seminars.yml", "r") as file:
        sem_data = yaml.load(file, Loader=yaml.SafeLoader)

    # write to seminars.tex
    with open(TEX_DIR / "seminars.tex", "w") as file:
        file.write(FILE_HEADER)
        file.write(TAB_HEADER)
        for i, sem in enumerate(sem_data):
            year = f"\n{sem["start-year"]} -- {sem["end-year"]}"
            info = rf"{sem["name"]} ({sem["place"]})\newline Co-organized with {sem["coorganizers"]}\newline {sem["description"]}"
            file.write(rf"{year} & {info} \\")
            if i < len(sem_data)-1:
                file.write(r"\\")
                file.write("\n")
        file.write(TAB_FOOTER)


    # process awards.yml
    with open(DATA_DIR / "awards.yml", "r") as file:
        awards_data = yaml.load(file, Loader=yaml.SafeLoader)

    # write to awards.tex
    with open(TEX_DIR / "awards.tex", "w") as file:
        file.write(FILE_HEADER)
        file.write(TAB_HEADER)
        for i, award in enumerate(awards_data):
            year = award["year"]
            if "result" in award.keys():
                info = markdown_to_latex(f"{award["issuer"]} {award["name"]}, *{award["result"]}*")
            else:
                info = markdown_to_latex(f"{award["issuer"]} {award["name"]}")
            file.write(rf"{year} & {info} \\")
        file.write(TAB_FOOTER)



if __name__ == "__main__":
    exit(main())
