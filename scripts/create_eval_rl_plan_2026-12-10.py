from docx import Document
from docx.shared import Inches, Pt, RGBColor

OUT = '/Users/srujansai/Desktop/VS R&D CP/06_reports/EVALS_AND_RL_WORKFLOW_PLAN_2026-12-10.docx'
INK = RGBColor(0x17, 0x36, 0x5D)
BODY = RGBColor(0x1F, 0x29, 0x33)
MUTED = RGBColor(0x52, 0x60, 0x6D)

doc = Document()
doc.core_properties.author = 'Srujan Sai'
doc.core_properties.title = 'Evals-first workflow and RL learning plan'
doc.core_properties.subject = 'Owner review draft from the 9 December Vinay setup discussion'
section = doc.sections[0]
section.top_margin = Inches(0.55)
section.bottom_margin = Inches(0.55)
section.left_margin = Inches(0.55)
section.right_margin = Inches(0.55)

normal = doc.styles['Normal']
normal.font.name = 'Arial'
normal.font.size = Pt(10)
normal.font.color.rgb = BODY
normal.paragraph_format.space_after = Pt(5)
normal.paragraph_format.line_spacing = 1.1
for name, size in [('Title', 18), ('Heading 1', 14), ('Heading 2', 11.5)]:
    style = doc.styles[name]
    style.font.name = 'Arial'
    style.font.size = Pt(size)
    style.font.bold = True
    style.font.color.rgb = INK
    style.paragraph_format.space_before = Pt(10)
    style.paragraph_format.space_after = Pt(5)


def add(text, *, bold=False, italic=False, size=10, color=BODY, after=6, align=None):
    p = doc.add_paragraph()
    if align is not None:
        p.alignment = align
    p.paragraph_format.space_after = Pt(after)
    p.paragraph_format.line_spacing = 1.1
    run = p.add_run(text)
    run.bold = bold
    run.italic = italic
    run.font.name = 'Arial'
    run.font.size = Pt(size)
    run.font.color.rgb = color
    return p


def bullet(text):
    p = doc.add_paragraph(style='List Bullet')
    p.paragraph_format.space_after = Pt(4)
    p.paragraph_format.line_spacing = 1.1
    run = p.add_run(text)
    run.font.name = 'Arial'
    run.font.size = Pt(10)
    run.font.color.rgb = BODY
    return p


def h1(text):
    doc.add_heading(text, level=1)


def h2(text):
    doc.add_heading(text, level=2)


add('Evals-first workflow and RL learning plan', bold=True, size=18, color=INK, after=4)
add('Owner review draft · 10 December 2026 · Srujan', size=9.5, color=MUTED, after=14)
add('Vinay, your point was clear: a harness can coordinate work, but that alone does not prove the work is correct. I am putting independent evaluation before more automation, and using the RL learning to improve the method rather than to relabel what we already have.', after=10)

h1('1. The operating change')
add('Every new method or product phase now has to answer six questions before its result can be accepted:')
for text in [
    'Independent ground truth — what correct answer or source state exists outside the producing agent? A model cannot be the sole writer, scorer and approver of its own result.',
    'Machine-decidable outcome — what exact pass/fail or scored check applies, and which existing regression tests must remain green? We grade outcomes, not a preferred chain of tool calls.',
    'Held-out evidence — which company, document or fixture was never used for development or tuning? Its identity and hash are fixed before the run.',
    'Cost and latency — what do quality, tokens, money, wall time and memory cost? The budget and stop condition are fixed before execution.',
    'Honest trials — how many attempts are allowed, and are we reporting first-try reliability, consistency, or best-of-n? We never present best-of-n as first-try performance.',
    'Independent and human acceptance — which independent reviewer checks the evidence, and which named human accepts any external claim, pilot or release? Silence is not approval.',
]:
    bullet(text)
add('The numbers of trials, retry limit and cost ceiling are chosen for each packet before execution; there is no universal magic threshold. Model-graded review is secondary unless it is separately bound and calibrated against human judgment.', italic=True, color=MUTED, after=8)

h1('2. Harness versus RL environment')
add('The distinction I will use when explaining the system is:')
add('MODEL + HARNESS  →  action  →  ENVIRONMENT / TASK  →  new state + feedback  →  INDEPENDENT GRADER  →  baseline-versus-candidate decision  →  human next step', bold=True, color=INK, after=8)
for text in [
    'The harness is how the model acts: prompt, tools, context, permissions and execution loop.',
    'The environment is what the agent acts on: state, available actions, reward or grading feedback, termination and reset.',
    'A policy is the rule choosing actions. An episode is one attempt from start to finish. A held-out evaluation tests tasks not used to build or tune that policy.',
    '“Baseline” in an eval means the pinned current system we compare against. In policy-gradient math it can instead mean a variance-reduction term; I will not mix those meanings.',
]:
    bullet(text)
add('In one sentence: the harness is how the model acts; the environment is what it acts on and what supplies feedback; an eval measures the pair against independent ground truth.', bold=True, color=INK, after=8)

h1('3. What this means for our three workstreams')
h2('RAG-RL and the large-bank direction')
add('The bank expressed interest after the Singapore demo, but no new demo is scheduled. Before a client session, we still need the exact business workflow, fixed document set and named reviewer. The evaluation must prove each answered figure against the original filing page, period, scope and arithmetic, while also showing unanswered and not-readable rows honestly. The bank set cannot be used for tuning. Production remains 22/260; 42/260 remains an unadopted sidecar. RR-031 found no local bytes of the four phase documents within its declared search coverage. We need their actual Google Docs links or exports before ranking any of those ideas.')
h2('Medical Dataset Intelligence')
add('Synthetic fixtures and aggregate machine checks can measure a processing method, but they do not establish anonymization or release readiness. Patient content stays local. Human listening/review, corrected replacements, consent and privacy approval remain separate gates; no real-audio expansion is implied by this plan.')
h2('Vault Vision')
add('OCR candidates must be compared with the strongest available engine on frozen documents. Machine-derived reference text is advisory because its own reading-order noise can exceed the effect being measured. Human-gold transcription/order evidence remains necessary for a quality claim, and the measured NVML/admin gate still blocks GPU training.')

h1('4. Freehand: useful research, not a runtime decision')
add('Microsoft Research Freehand is real: the paper is Freehand: The Bitter Lesson Comes to Agent Harnesses (arXiv:2612.02442), and the repository is microsoft/FreeHand. The “crutch/cage” framing is genuinely in the paper.')
for text in [
    'Its score, speed and superiority results are author-reported, not independently replicated by me.',
    'The arXiv abstract reports 49% lower cost; the project page and README report 45%. That discrepancy is unresolved.',
    'It is a deliberately minimal harness, not a merger of every other harness.',
    'Its README says no sandbox and no approval prompt. That is incompatible with our privacy, permission and external-action boundaries.',
]:
    bullet(text)
add('Decision: I am not installing it or replacing Hack7. The only candidates for later testing are ideas such as cost/context metering and removing unnecessary presets, each behind a separately preregistered, sandboxed evaluation.', bold=True, color=INK)

h1('5. My learning and execution sequence')
for text in [
    'Evals: read Anthropic’s Demystifying evals for AI agents, focusing on grader families, outcome checks, pass@k versus pass^k, and transcript inspection.',
    'RL fundamentals: read Sutton and Barto chapters 1 and 3 for agent, environment, state, action, reward, policy, episode and return; use OpenAI Spinning Up for policy and baseline vocabulary.',
    'Explain in my own words, in at most five lines: baseline → candidate → environment/task → independent grader → pass/fail and commercial decision.',
    'Use RR-031’s SOURCE_MISSING result correctly: collect the four actual phase documents before ranking them; keep the sealed RR-027 baseline and owner bank gates without replaying work or inventing an RL result.',
    'Use the proposed three-day sync to review priorities and evidence. The recurring slot still needs to be confirmed; no client or professor contact is assumed.',
]:
    bullet(text)

h2('Primary references')
add('Anthropic Engineering, “Demystifying evals for AI agents,” 9 January 2026 — https://www.anthropic.com/research/demystifying-evals-for-ai-agents', size=8.5, color=MUTED, after=3)
add('Zeng et al., “Freehand: The Bitter Lesson Comes to Agent Harnesses,” arXiv:2612.02442, 1 December 2026 — https://arxiv.org/abs/2612.02442', size=8.5, color=MUTED, after=3)
add('Sutton and Barto, Reinforcement Learning: An Introduction, second edition — http://incompleteideas.net/book/the-book-2nd.html', size=8.5, color=MUTED, after=3)
add('OpenAI Spinning Up in Deep RL — https://spinningup.openai.com/en/latest/', size=8.5, color=MUTED, after=3)
add('Evidence note: OpenAI’s own migration page states that the OpenAI Evals API and dashboard shut down on 30 November 2026; no new work is planned on that API.', size=8.5, color=MUTED, italic=True, after=3)

footer = section.footer.paragraphs[0]
footer.alignment = 1
run = footer.add_run('Owner review draft — not sent · no training, client, pilot or release claim')
run.font.name = 'Arial'
run.font.size = Pt(8)
run.font.color.rgb = MUTED

doc.save(OUT)
print(OUT)
