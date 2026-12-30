import { DatabaseSync } from "node:sqlite";

export interface Order { person: string; dish: string; day: string }
export interface OrderRepository { add(order: Order): void }

export class SqliteOrderRepository implements OrderRepository {
  private readonly db = new DatabaseSync("lunch.db");

  add(order: Order): void {
    this.db.prepare("INSERT INTO orders (person, dish, day) VALUES (?, ?, ?)").run(order.person, order.dish, order.day);
  }
}

export class OrderRepositoryFactory {
  constructor(private readonly kind: string = "sqlite") {}

  create(): OrderRepository {
    switch (this.kind) {
      case "sqlite": return new SqliteOrderRepository();
      default: throw new Error(`Not supported yet: ${this.kind}`);
    }
  }
}
