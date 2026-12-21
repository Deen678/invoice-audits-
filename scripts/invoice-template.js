// Builds an invoice template (Word) for a website, for Operations to upload to Invoice Genie.
// Usage: node scripts/invoice-template.js <config.json> <out.docx>
const fs = require('fs');
const {
  Document, Packer, Paragraph, TextRun, Table, TableRow, TableCell, WidthType,
  AlignmentType, BorderStyle, ShadingType,
} = require('docx');

const c = JSON.parse(fs.readFileSync(process.argv[2], 'utf8'));
const out = process.argv[3];
const FONT = 'Arial';
const t = (text, o = {}) => new TextRun({ text, font: FONT, size: o.size || 20, bold: o.bold, color: o.color, italics: o.italics });
const p = (runs, o = {}) => new Paragraph({ children: Array.isArray(runs) ? runs : [runs], alignment: o.align, spacing: { after: o.after ?? 60, before: o.before ?? 0 } });
const none = { style: BorderStyle.NONE, size: 0, color: 'FFFFFF' };
const noBorders = { top: none, bottom: none, left: none, right: none, insideHorizontal: none, insideVertical: none };
const line = { style: BorderStyle.SINGLE, size: 4, color: 'BFBFBF' };
const cell = (children, o = {}) => new TableCell({
  children: Array.isArray(children) ? children : [children],
  width: { size: Math.round(o.w * 99.06), type: WidthType.DXA },
  shading: o.fill ? { type: ShadingType.CLEAR, color: 'auto', fill: o.fill } : undefined,
  borders: o.borders || { top: line, bottom: line, left: line, right: line },
  margins: { top: 80, bottom: 80, left: 100, right: 100 },
});

// Header: brand + INVOICE
const header = new Table({
  width: { size: 100, type: WidthType.PERCENTAGE }, borders: noBorders,
  rows: [new TableRow({ children: [
    cell([p(t(c.brand, { size: 36, bold: true })), p(t(c.website, { size: 18, color: '555555' }))], { w: 60, borders: noBorders }),
    cell([p(t('INVOICE', { size: 36, bold: true }), { align: AlignmentType.RIGHT })], { w: 40, borders: noBorders }),
  ] })],
});

const tradingLine = `${c.brand} (${c.website}) is a trading name of ${c.company} and is owned by ${c.company}.`;

const seller = [
  p(t('From', { bold: true, size: 18, color: '555555' })),
  p(t(c.company, { bold: true })),
  ...c.address.map((a) => p(t(a))),
  p(t(`Email: ${c.email}`)),
  ...(c.phone ? [p(t(`Phone: ${c.phone}`))] : []),
  p(t(tradingLine, { italics: true, size: 18 }), { before: 80 }),
];
const details = [
  ['Invoice number', '[INV-0000]'],
  ['Invoice date', '[DD/MM/YYYY]'],
  ['Order number', '[order number]'],
  ['Order date', '[DD/MM/YYYY]'],
  ['Currency', c.currencyField],
];
const detailTable = new Table({
  width: { size: 100, type: WidthType.PERCENTAGE }, borders: noBorders,
  rows: details.map(([k, v]) => new TableRow({ children: [
    cell(p(t(k, { bold: true, size: 18 })), { w: 45, borders: noBorders }),
    cell(p(t(v, { size: 18 })), { w: 55, borders: noBorders }),
  ] })),
});
const top = new Table({
  width: { size: 9906, type: WidthType.DXA }, columnWidths: [5448, 4458], borders: noBorders,
  rows: [new TableRow({ children: [cell(seller, { w: 55, borders: noBorders }), cell([detailTable], { w: 45, borders: noBorders })] })],
});

const billTo = [
  p(t('Bill to', { bold: true, size: 18, color: '555555' }), { before: 200 }),
  p(t('[Customer full name]')),
  ...(c.billCompany ? [p(t('[Company name, if given]'))] : []),
  p(t('[Billing address]')),
  p(t('[Customer email]')),
];

const head = ['Description', 'Qty', 'Unit price', 'Amount'];
const widths = [55, 10, 17, 18];
const rows = [new TableRow({ tableHeader: true, children: head.map((h, i) => cell(p(t(h, { bold: true, size: 18 }), { align: i ? AlignmentType.RIGHT : AlignmentType.LEFT }), { w: widths[i], fill: 'EDEDED' })) })];
for (const l of c.lines) {
  rows.push(new TableRow({ children: [
    cell([p(t(l.desc)), ...(l.sub ? [p(t(l.sub, { size: 16, color: '666666' }))] : [])], { w: widths[0] }),
    cell(p(t('[1]'), { align: AlignmentType.RIGHT }), { w: widths[1] }),
    cell(p(t('[0.00]'), { align: AlignmentType.RIGHT }), { w: widths[2] }),
    cell(p(t('[0.00]'), { align: AlignmentType.RIGHT }), { w: widths[3] }),
  ] }));
}
const items = new Table({ width: { size: 9906, type: WidthType.DXA }, columnWidths: widths.map((w) => Math.round(w * 99.06)), rows });

const totals = new Table({
  width: { size: 45, type: WidthType.PERCENTAGE }, alignment: AlignmentType.RIGHT, borders: noBorders,
  rows: c.totals.map(([k, v], i) => new TableRow({ children: [
    cell(p(t(k, { bold: i === c.totals.length - 1 })), { w: 60, borders: noBorders }),
    cell(p(t(v, { bold: i === c.totals.length - 1 }), { align: AlignmentType.RIGHT }), { w: 40, borders: noBorders }),
  ] })),
});

const payment = [
  p(t('Payment', { bold: true, size: 18, color: '555555' }), { before: 200 }),
  p(t('Paid in full by [Visa / Mastercard] card ending [0000] on [DD/MM/YYYY].')),
  p(t(`The charge shows on your card statement as ${c.descriptor}.`)),
];
const notes = [
  p(t('Notes', { bold: true, size: 18, color: '555555' }), { before: 200 }),
  ...c.notes.map((n) => p(t(n, { size: 18 }))),
];
const footer = [
  p(t(tradingLine, { size: 16, color: '555555' }), { before: 300, align: AlignmentType.CENTER }),
  p(t(`${c.company}, ${c.address.join(', ')}`, { size: 16, color: '555555' }), { align: AlignmentType.CENTER }),
];

const doc = new Document({
  sections: [{ properties: { page: { margin: { top: 900, bottom: 900, left: 1000, right: 1000 } } },
    children: [header, p(t(''), { after: 120 }), top, ...billTo, p(t(''), { after: 120 }), items, p(t(''), { after: 60 }), totals, ...payment, ...notes, ...footer] }],
});
Packer.toBuffer(doc).then((b) => { fs.writeFileSync(out, b); console.log('wrote', out); });
