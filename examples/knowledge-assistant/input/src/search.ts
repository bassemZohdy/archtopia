export interface Piece {
  id: number;
  text: string;
}

export interface Search {
  add(pieces: Piece[]): Promise<void>;
  find(question: string, count: number): Promise<Piece[]>;
}
