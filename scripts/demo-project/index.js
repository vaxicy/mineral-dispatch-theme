// Mineral & Dispatch Theme — five cool colour cards
import { readFile } from 'node:fs/promises';

const CARDS = {
  night: '#101418',
  mineral: '#A286A3',
  slate: '#798BA2',
  notebook: '#32406B',
  cobalt: '#778FAF',
};

export class Dispatch {
  constructor(edition = 'Mineral') {
    this.edition = edition;
    this.cards = Object.keys(CARDS);
  }

  blend(from, to, ratio = 0.5) {
    const parse = (hex) => [1, 3, 5].map((i) => parseInt(hex.slice(i, i + 2), 16));
    const [a, b] = [parse(from), parse(to)];
    return '#' + a.map((v, i) => Math.round(v * (1 - ratio) + b[i] * ratio)
      .toString(16).padStart(2, '0')).join('');
  }

  async readCard(file) {
    const content = await readFile(file, 'utf8');
    return { edition: this.edition, cards: this.cards.length,
             lines: content.split('\n').filter(Boolean).length, content };
  }
}

const dispatch = new Dispatch();
console.log(`mineral wash: ${dispatch.blend(CARDS.mineral, CARDS.cobalt)}`);
