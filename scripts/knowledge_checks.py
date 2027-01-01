"""Render existing authored questions and explanations without changing source guides.

Only explicitly recognized check sections and losslessly parsed pairs are changed.
Unknown, incomplete, or ambiguous formats stay as written. This is presentation,
not an assessment of the correctness or completeness of the teaching material.
"""
from __future__ import annotations

from dataclasses import dataclass
import re

PRIORITY_VENDORS = frozenset({"microsoft", "github", "aws", "google-cloud"})
# For other vendors, opt in individual guides during their normal reviewed refresh.
OPT_IN_EXAMS: frozenset[str] = frozenset({
    "ZDXA", "C_DEVJS",
    "C_SIGDA", "C_SIGPM", "E_BW4HE", "P_SAPEA", "SAP-ARSOR", "SAP-ARSUM", "SAP-BCAIP", "SAP-LCNC",
    "C_CI325", "C_CT325", "SAP-CE325", "SAP-CR125", "SAP-TFG51", "SAP-TFG61", "SAP-ARCIG", "SAP-ARCON", "SAP-ARP2P", "SAP-ARSCC",
    "C_THR87", "C_THR88", "C_THR92", "C_THR94", "C_THR95", "C_THR97",
    "C_IBP", "C_INISR", "C_SCMES", "C_WME",
    "C_HCMP", "C_HRHPC", "C_THR104", "C_THR70", "C_THR81", "C_THR82", "C_THR83", "C_THR84", "C_THR85", "C_THR86",
    "C_BRSOM", "C_BRU2C", "C_C4H22", "C_C4H27", "C_C4H47", "C_C4H56", "C_C4H63", "C_C4HCX", "C_FSM", "C_TB120",
    "PC-MOP-FOUNDATION", "PC-MOP-PRACTITIONER", "PC-MOR3-FOUNDATION", "PC-MOR3-PRACTITIONER", "PC-MOR4-PRACTITIONER", "PC-MSP5-FOUNDATION", "PC-MSP5-PRACTITIONER", "PC-P3O-FOUNDATION", "PC-P3O-PRACTITIONER", "PC-PRINCE2-7-FOUNDATION", "PC-SDI-SDA-V8", "PC-SDI-SDM-V8",
    "META-BMS", "META-CSP", "META-DMA", "META-MBP", "META-MPP", "META-MSP", "JN0-650", "JPR-946", "JPR-962", "CSPP", "PC-TRIM-FOUNDATION",
    "GAWN", "GBFA", "GDAT", "GIME", "GLIR", "GMOB", "GPEN", "GRTP", "GWAPT", "GX-FA", "GX-FE", "GXPN",
    "C_CPI", "C_FIOAD", "C_FIORD", "C_HAMOD", "C_SEC", "C_SAC", "C_MDG", "C_STC", "SAP-ABAPD", "SAP-JSD",
    "D-VXR-OE-02", "NS0-015", "NS0-077", "CRP", "FAIS", "MGS", "PAE", "PEP",
    "PC-ECDL-COMPUTER-ESSENTIALS", "PC-ECDL-PRESENTATION", "PC-IASSC-ICBB", "PC-IASSC-ICGB", "PC-IASSC-ICYB", "PC-IASSC-LEAN-EXPERT", "PC-IASSC-LEAN-LEADER", "PC-IASSC-LEAN-PRACTITIONER",
    "GEMINI-CERTIFIED-FACULTY", "GEMINI-CERTIFIED-STUDENT-K12", "GEMINI-CERTIFIED-STUDENT-UNIVERSITY",
    "LIB-PC-CONTINUOUS-TESTING-FOUNDATION", "LIB-PC-VSM-FOUNDATION-V2", "CLOUDFLARE-ZERO-TRUST-ASSOCIATE", "ARCHIMATE-3-PRACTITIONER",
    "GCFA", "GCFE", "GCTI", "GEIR", "GNFA",
    "PMI-PBA", "PMI-PMOCP", "PMI-RMP", "PMI-SP",
    "HPE6-A88", "ATLASSIAN-JSM-AGENT-ESSENTIALS", "PMI-ACP", "PMI-CPMAI",
    "PC-ITIL5-AIG", "PC-ITIL5-EXP", "PC-ITIL5-PROD",
    "LIB-PC-DEVOPS-FOUNDATION", "LIB-PC-DEVOPS-LEADER", "LIB-PC-DEVSECOPS-FOUNDATION", "LIB-PC-DEVSECOPS-PRACTITIONER-V11",
    "LIB-PC-AIOPS-FOUNDATION-V11", "LIB-PC-OBSERVABILITY-FOUNDATION-V11", "LIB-PC-SRE-FOUNDATION", "LIB-PC-SRE-PRACTITIONER",
    "HPE6-A87", "HPE6-A89", "HPE6-A90",
    "ARUBA-ACX-CAA", "ARUBA-ACX-CAS", "ARUBA-ACP-DCA", "ARUBA-ACX-CAM", "ARUBA-ACX-NS", "ARUBA-ACP-DC",
    "CAPM", "PFMP", "PGMP", "PMI-CP",
    "PC-ITIL5-SERVICE", "PC-ITIL5-STRATEGY", "PC-ITIL5-TRANSFORMATION", "PC-ITIL5-MPT", "D-PST-DY-01", "D-PSTE-OE-00",
    "ARCHIMATE-3-FOUNDATION", "IT4IT-3-FOUNDATION", "OAA-PRACTITIONER", "OGBA-101", "OGEA-102", "OPEN-FAIR-2-FOUNDATION",
    "JN0-1103", "JN0-214", "JN0-232", "JN0-253", "JN0-336", "JN0-481",
    "JN0-281", "JN0-683", "EVERPURE-FAAA-005", "EVERPURE-FAAP-004", "EVERPURE-FBAA-004", "EVERPURE-FBAP-004", "EVERPURE-PURE1-PROFESSIONAL",
    "D-PST-DS-00", "D-PE-OE-01", "D-PSC-MN-01", "D-DP-DS-01", "D-PE-FN-01", "D-PEXE-OE-00", "D-PVM-OE-01",
    "ATLASSIAN-CLOUD-FUNDAMENTALS", "ATLASSIAN-FORGE-FUNDAMENTALS", "ATLASSIAN-JSM-AI-FUNDAMENTALS", "ATLASSIAN-ROVO-FUNDAMENTALS", "ATLASSIAN-CONFLUENCE-ESSENTIALS", "ATLASSIAN-JIRA-ESSENTIALS", "ATLASSIAN-LOOM-FUNDAMENTALS",
    "HPE3-U01", "HPE6-A86", "HPE7-A02", "HPE7-A08", "HPE7-A09", "ARUBA-ACP-CA", "ARUBA-ACP-CAA", "ARUBA-ACA-NS",
    "NS0-005", "NS0-594", "NS0-522", "NS0-177", "NS0-176", "NS0-404", "NS0-305", "NS0-529", "NS0-516", "NS0-165",
    "F5-CA-BIGIP", "F5-CA-NGINX", "F5-CSE-CLOUD", "F5-CSE-SEC", "F5-CTP", "F5-CTS-APM", "F5-CTS-ASM", "F5-CTS-DNS",
    "2V0-16-25", "2V0-18-25", "3V0-21-25", "6V0-24-26",
    "1Z0-1067-26", "1Z0-1072-26", "1Z0-1084-26", "1Z0-1085-26", "1Z0-1104-26", "1Z0-1109-26",
    "1Z0-1111-26", "1Z0-1124-26", "1Z0-171", "1Z0-182", "1Z0-830", "ADEV1",
    "BCP", "C1000-156", "C1000-175", "C1000-184", "C1000-185", "C1000-197",
    "C1000-206", "CAPA", "CBA", "CCA", "CCAO-F", "CCAR-F", "CCAAK", "CCAC", "CCDAK",
    "CCAR-P", "CCCS", "CCDV-F", "CCFA", "CCFH", "CCFP",
    "CCFR", "CCIS", "CCSA", "CCSE", "CGOA", "CKNE",
    "CNPA", "CNPE", "CODE", "ELASTIC-CERTIFIED-ANALYST", "ELASTIC-CERTIFIED-ENGINEER", "ELASTIC-CERTIFIED-OBSERVABILITY-ENGINEER",
    "ELASTIC-CERTIFIED-SIEM-ANALYST", "FCFP", "FSOSD", "GITLAB-AGILE-PORTFOLIO", "GITLAB-CICD-ASSOCIATE", "GITLAB-DUO-AGENT-PLATFORM",
    "GITLAB-FUNDAMENTALS", "HFCP", "ICA", "KCA", "KCNA", "KCSA",
    "LCAE", "MCPA", "NCA", "NCM-MCI", "NCP-AI", "NCP-BC",
    "NCP-CI-AWS", "NCP-CI-AZURE", "NCP-CN", "NCP-DB", "NCP-EUC", "NCP-MCA",
    "NCP-MCI", "NCP-NS", "NCP-US", "NCX-MCI", "NPX", "OKADM1",
    "OKAG3", "OKCON1", "OKDEV1", "OKPRO1", "OKTA-TECHNICAL-ARCHITECT", "OKWF1",
    "OSCA", "OTCA", "PANW-EPM-ENGINEER", "PANW-IAM-ENGINEER", "PANW-IDIRA-PAM-SH", "PANW-PAM-SAAS-ENGINEER",
    "PANW-PAM-SH-ENGINEER", "PCA", "PTCA", "RVFA", "SAIA", "VMCE-PLUS",
    "VMCSE", "ZDTA", "ZDTE",
})
COMPACT_NUMBERED = frozenset({
    "GOOGLE-ASSOCIATE-CLOUD-ENGINEER", "GOOGLE-PROFESSIONAL-CLOUD-ARCHITECT",
})
HEADING = re.compile(r"^(#{2,6}) (.+?)\s*$")
CHECK = re.compile(
    r"^(?:(?:Part )?\d+[.:]? )?(?:Original )?"
    r"(?:Knowledge checks(?: and distinctions| with (?:explained )?answers)?"
    r"|Readiness checks(?: and answers| with answers)?|Quick review checks"
    r"|Scenario practice|Scenario checks and exam distinctions"
    r"|Additional reasoning checks|October scenario checks)$", re.I)
ANSWER = re.compile(
    r"^(?:\d+\. )?Answer(?:s(?: and reasoning| to checks \d+[–-]\d+)?"
    r"| (?:key|guide|checkpoints|explanations))$", re.I)
BOUNDARY = re.compile(
    r"^(?:\d+\. )?(?:Final )?(?:Readiness checklist|Review checklist|"
    r"Distinctions(?: to explain without notes)?|Primary references|"
    r"Supplementary .*references|Source(?: and freshness| map|s)?(?: notes| and .*)?|"
    r"Key terms and phrases|Places to learn)$", re.I)
NUMBER = re.compile(r"^(\d+)\. (\S.*)$")
ANSWER_MARKER = "**Answer:**"


@dataclass(frozen=True)
class Block:
    start: int
    end: int
    level: int
    title: str


@dataclass(frozen=True)
class Row:
    number: int
    start: int
    end: int
    text: str


@dataclass(frozen=True)
class Pair:
    number: int
    prompt: str
    answer: str


def headings(lines: list[str]) -> list[Block]:
    """Find Markdown headings, ignoring fenced code examples."""
    found = []
    fence = None
    for i, raw in enumerate(lines):
        line = raw.rstrip("\r\n")
        marker = re.match(r"^ {0,3}(`{3,}|~{3,})", line)
        if marker:
            token = marker[1]
            if fence is None:
                fence = token
            elif token[0] == fence[0] and len(token) >= len(fence):
                fence = None
            continue
        if fence is None and (m := HEADING.fullmatch(line)):
            found.append((i, len(m[1]), m[2]))
    return [Block(start, found[j+1][0] if j+1 < len(found) else len(lines), level, title)
            for j, (start, level, title) in enumerate(found)]


def ordered(rows: list[Row], *, first: int = 1) -> bool:
    return bool(rows) and [r.number for r in rows] == list(range(first, first + len(rows)))


def list_rows(lines: list[str], block: Block, *, compact: bool = False) -> list[Row] | None:
    """Read a contiguous simple numbered list, optionally expanding known compact lines.

    Never consume a wrapped/indented line, or intervening prose, as mere whitespace.
    Multiple headings can carry successive parts of a numbered list.
    """
    if any(re.match(r"^ {0,3}(`{3,}|~{3,})", line) for line in lines[block.start+1:block.end]):
        return None
    rows = []
    for i in range(block.start + 1, block.end):
        line = lines[i].rstrip("\r\n")
        m = NUMBER.fullmatch(line)
        if m:
            if compact:
                tokens = list(re.finditer(r"(?<!\S)(\d+)\. ", line))
                pairs = [(int(t[1]), line[t.end():tokens[j+1].start() if j+1 < len(tokens) else len(line)].strip())
                         for j,t in enumerate(tokens)]
                if not all(body for _,body in pairs):
                    return None
                if len(pairs) > 1:
                    if [n for n,_ in pairs] != list(range(pairs[0][0], pairs[0][0]+len(pairs))):
                        return None
                    rows.extend(Row(n,i,i+1,body) for n,body in pairs)
                    continue
            rows.append(Row(int(m[1]), i, i+1, m[2]))
    if rows:
        used = {r.start for r in rows}
        if any(lines[i].strip() not in {"", "---"} for i in range(rows[0].start, rows[-1].end) if i not in used):
            return None
        # A continuation line after the last item is not an independent paragraph.
        if rows[-1].end < block.end and re.match(r"^ {2,}\S", lines[rows[-1].end]):
            return None
    return rows


def table_rows(lines: list[str], block: Block, *, pair_table: bool) -> tuple[tuple[int,int], list[Row], list[Pair]] | None:
    """Read only explicit question/answer or numbered answer tables."""
    if any(re.match(r"^ {0,3}(`{3,}|~{3,})", line) for line in lines[block.start+1:block.end]):
        return None
    for start in range(block.start + 1, block.end - 2):
        header = [c.strip().casefold() for c in lines[start].strip().strip("|").split("|")]
        if not lines[start].lstrip().startswith("|"):
            continue
        if pair_table:
            if not (len(header) == 3 and header[0] in {"#", "check", "no.", "number"}
                    and header[1] in {"question", "prompt"} and
                    re.match(r"^answer(?:s)?(?: and reasoning| and explanation| explanation)?$", header[2])):
                continue
        else:
            if not (len(header) == 2 and header[0] in {"#", "check", "no.", "number"}
                    and ("answer" in header[1] or "reasoning" in header[1])):
                continue
        divider = lines[start+1].strip().strip("|").split("|")
        if len(divider) != len(header) or not all(re.fullmatch(r"\s*:?-{3,}:?\s*", c) for c in divider):
            # Some source tables use 3+ dashes; never guess at a non-table.
            return None
        rows, pairs = [], []
        i = start + 2
        while i < block.end and lines[i].lstrip().startswith("|"):
            # Split only actual table cells, not escaped pipes. Unescaped pipes are ambiguous.
            fields = [c.strip() for c in re.split(r"(?<!\\)\|",lines[i].strip().strip("|"))]
            if len(fields)!=len(header) or not fields[0].isdigit() or not all(fields[1:]):
                return None
            n=int(fields[0])
            if pair_table:
                pairs.append(Pair(n,fields[1],fields[2]))
            else:
                rows.append(Row(n,i,i+1,fields[1]))
            i+=1
        if rows or pairs:
            return (start,i),rows,pairs
    return None


def inline_pair(text: str) -> tuple[str,str] | None:
    if text.count(ANSWER_MARKER)==1:
        q,a=text.split(ANSWER_MARKER,1)
        if q.strip() and a.strip():
            return q.rstrip(),ANSWER_MARKER+" "+a.lstrip()
    # A bold prompt with its own closing punctuation, followed by an explanation.
    m=re.fullmatch(r"(\*\*.+?[?.!:]\*\*)\s+(\S.+)",text)
    if m:
        return m[1],m[2]
    # Explicit question mark, followed by a bold response or a separator.
    m=re.fullmatch(r"(.+?\?)\s+(\*\*\S.+)",text)
    if m:
        return m[1],m[2]
    m=re.fullmatch(r"(.+?\?)\s+[–—]\s+(\S.+)",text)
    if m:
        return m[1],m[2]
    return None


def reveal(pair: Pair, *, numbered: bool = True) -> str:
    prompt=(f"**{pair.number}.** " if numbered else "")+pair.prompt
    answer="\n".join("    "+line if line.strip() else "" for line in pair.answer.splitlines())
    return f'{prompt}\n\n??? question "Show answer for question {pair.number}"\n{answer}\n\n'


def inline_block(lines: list[str], block: Block, code: str) -> list[tuple[int,int,Pair]]:
    """Pair a complete run of authored numbered prompt/explanation items."""
    if any(re.match(r"^ {0,3}(`{3,}|~{3,})", line) for line in lines[block.start+1:block.end]):
        return []
    result=[]
    i=block.start+1
    while i<block.end:
        m=NUMBER.fullmatch(lines[i].rstrip("\r\n"))
        if not m:
            i+=1;continue
        n,body=int(m[1]),m[2]
        end=i+1
        pair=inline_pair(body)
        if pair is None and end<block.end:
            # Explicit indented answer (or the one known consistent AI-901
            # bold-prompt/indented-answer format); do not swallow ordinary lists.
            aidx=end
            if aidx+1<block.end and not lines[aidx].strip():
                aidx+=1
            nextline=lines[aidx].rstrip("\r\n")
            a=re.fullmatch(r" {2,4}(\S.*)",nextline)
            if a and (a[1].startswith(ANSWER_MARKER) or
                      (code=="AI-901" and re.fullmatch(r"\*\*.+[?.!]\*\*",body))):
                pair=(body,a[1]);end=aidx+1
        if pair is None:
            return []
        if end<block.end and re.match(r"^ {2,}\S",lines[end]):
            return []
        result.append((i,end,Pair(n,*pair)))
        i=end
    if result and [p.number for _,_,p in result]!=list(range(result[0][2].number,result[0][2].number+len(result))):
        return []
    return result


def scenario_block(lines: list[str], block: Block) -> tuple[int,int,Pair] | None:
    m=re.fullmatch(r"Scenario (\d+)",block.title,re.I)
    if not m:
        return None
    # Explicit single paragraph prompt and single paragraph answer, with no
    # other prose or heading inside the answer. Preserve separator after it.
    content=[i for i in range(block.start+1,block.end) if lines[i].strip() and lines[i].strip()!="---"]
    if len(content)!=2:
        return None
    q,a=content
    if not lines[a].startswith(ANSWER_MARKER) or not lines[q].strip():
        return None
    return (q,a+1,Pair(int(m[1]),lines[q].strip(),lines[a].strip()))


def render_knowledge_checks(markdown: str, code: str) -> str:
    """Render only exact authored pairs in recognizable check sections.

    The source remains available with its original ordering and answer keys.
    The site copies retain each original heading (and therefore its anchor).
    Unknown formats remain visible instead of losing any material.
    """
    lines=markdown.splitlines(keepends=True)
    blocks=headings(lines)
    edits: list[tuple[int,int,str]]=[]
    i=0
    while i<len(blocks):
        base=blocks[i]
        if not CHECK.fullmatch(base.title):
            i+=1;continue
        j=i+1
        while j<len(blocks):
            b=blocks[j]
            if ANSWER.fullmatch(b.title):
                j+=1;continue
            if b.level<=base.level or BOUNDARY.fullmatch(b.title):
                break
            j+=1
        group=blocks[i:j]
        initial_edits=len(edits)
        # Handle AB-100-style wrapper by including its nested Knowledge checks.
        # The original AB-100 converter remains independent for regression safety.
        answer_indices=[k for k,b in enumerate(group) if ANSWER.fullmatch(b.title)]
        consumed=set()
        if answer_indices:
            first_answer=answer_indices[0]
            qrows=[];arows=[];answer_ranges=[];valid=True
            for b in group[:first_answer]:
                rows=list_rows(lines,b,compact=code in COMPACT_NUMBERED)
                if rows is None:
                    valid=False;break
                qrows.extend(rows)
            for k in answer_indices:
                b=group[k]
                tab=table_rows(lines,b,pair_table=False)
                if tab:
                    (start,end),rows,_=tab
                    arows.extend(rows);answer_ranges.append((start,end))
                else:
                    rows=list_rows(lines,b,compact=code in COMPACT_NUMBERED)
                    if not rows:
                        valid=False;break
                    arows.extend(rows)
                    answer_ranges.extend((r.start,r.end) for r in rows)
                consumed.add(k)
            if valid and ordered(qrows) and ordered(arows) and len(qrows)==len(arows):
                # A separate answer key is definitive; do not reinterpret the
                # question text even when it ends with a bold phrase.
                by_number={r.number:r.text for r in arows}
                grouped={}
                for q in qrows:
                    grouped.setdefault((q.start,q.end),[]).append(Pair(q.number,q.text,by_number[q.number]))
                for (start,end),pairs in grouped.items():
                    edits.append((start,end,"\n"+"".join(reveal(p) for p in pairs)))
                # Remove answer rows only, preserving intro, closing detail,
                # answer-heading anchors and subheadings. Preserve compact rows.
                all_ranges=sorted(set(answer_ranges))
                for start,end in all_ranges:
                    edits.append((start,end,""))
                # Replace the beginning of each answer block with a note, not
                # an empty heading, and keep its existing anchor intact.
                for k in answer_indices:
                    b=group[k]
                    edits.append((b.start+1,b.start+1,"\nAnswers are shown directly beneath the corresponding questions above.\n"))
                consumed.update(range(first_answer))
            else:
                # Never partially pair a mismatched separate answer key.
                consumed.update(range(len(group)))
        for k,b in enumerate(group):
            if k in consumed:
                continue
            if base.title.casefold().endswith("scenario practice"):
                pair=scenario_block(lines,b)
                if pair:
                    s,e,p=pair;edits.append((s,e,reveal(p,numbered=False)))
                continue
            tab=table_rows(lines,b,pair_table=True)
            if tab:
                (s,e),_,pairs=tab
                if [p.number for p in pairs]==list(range(pairs[0].number,pairs[0].number+len(pairs))):
                    edits.append((s,e,"\n"+"".join(reveal(p) for p in pairs)))
                continue
            for s,e,p in inline_block(lines,b,code):
                edits.append((s,e,"\n"+reveal(p)))
        if len(edits)>initial_edits:
            edits.append((base.start+1,base.start+1,
                          "\nRead each question, then select **Show answer** to compare your reasoning.\n"))
        i=j
    if not edits:
        return markdown
    # A conflict is a bug/unknown format: preserve the original guide.
    edits.sort(key=lambda e:(e[0],e[1]))
    result=[];cursor=0
    for start,end,replacement in edits:
        if start<cursor:
            return markdown
        result.extend(lines[cursor:start]);result.append(replacement);cursor=end
    result.extend(lines[cursor:])
    return "".join(result)
