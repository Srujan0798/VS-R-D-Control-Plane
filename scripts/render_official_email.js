const fs = require('fs');
const path = require('path');
const {
  Document, Packer, Paragraph, TextRun, HeadingLevel, AlignmentType,
} = require('docx');

const root = path.resolve(__dirname, '..');
const input = path.join(root, '01_portfolio', 'OFFICIAL_EMAIL_DRAFT_2026-12-07.txt');
const output = path.join(root, 'SEND_TO_VINAY', '0_Read_First_Message_and_Note', 'Vault Stack R&D - Official progress report - 2026-12-07.docx');
const lines = fs.readFileSync(input, 'utf8').split(/\r?\n/);
const children = [];
const labels = new Set([
  'Objective',
  'What is working now',
  'Measured result',
  'What is differentiated',
  'What the RL test actually showed',
  'Business value and next step',
  'Target outcome',
  'Resources',
  'Current position',
  'Measured result and limitations',
  'Differentiation and business value',
  'Ongoing/blocker',
  'Next step',
]);

children.push(new Paragraph({
  alignment: AlignmentType.CENTER,
  spacing: { after: 240 },
  children: [new TextRun({ text: 'Vault Stack R&D', bold: true, size: 32 })],
}));
children.push(new Paragraph({
  alignment: AlignmentType.CENTER,
  spacing: { after: 320 },
  children: [new TextRun({ text: 'Verified progress, current outputs and next milestones', bold: true, size: 24 })],
}));
children.push(new Paragraph({
  alignment: AlignmentType.CENTER,
  spacing: { after: 360 },
  children: [new TextRun({ text: '7 December 2026 · Srujan Sai · Consolidated progress update', italics: true, size: 18, color: '666666' })],
}));

for (const raw of lines) {
  const line = raw.trim();
  if (!line || line.startsWith('Subject:')) continue;
  if (/^[123]\. /.test(line)) {
    children.push(new Paragraph({
      heading: HeadingLevel.HEADING_1,
      spacing: { before: 320, after: 160 },
      children: [new TextRun({ text: line, bold: true, size: 26 })],
    }));
  } else if (labels.has(line)) {
    children.push(new Paragraph({
      heading: HeadingLevel.HEADING_2,
      spacing: { before: 200, after: 100 },
      children: [new TextRun({ text: line, bold: true, size: 22 })],
    }));
  } else if (line === 'Hi Vinay,' || line === 'Regards,' || line === 'Srujan') {
    children.push(new Paragraph({ spacing: { before: 160, after: 160 }, children: [new TextRun(line)] }));
  } else {
    children.push(new Paragraph({
      spacing: { after: 140, line: 300 },
      children: [new TextRun({ text: line, size: 22 })],
    }));
  }
}

const doc = new Document({
  creator: 'Srujan Sai',
  title: 'Vault Stack R&D — Official progress report — 2026-12-07',
  description: 'Owner review draft. No external communication has been sent.',
  sections: [{ properties: {}, children }],
});

(async () => {
  fs.mkdirSync(path.dirname(output), { recursive: true });
  const buffer = await Packer.toBuffer(doc);
  fs.writeFileSync(output, buffer);
  console.log(`${output}\t${buffer.length}`);
})();
