import type { Clock } from "./clock";
import type { EventBus } from "./eventBus";
import type { OrderRepository } from "./orderRepository";

export class Orders {
  constructor(
    private readonly repository: OrderRepository,
    private readonly events: EventBus,
    private readonly clock: Clock,
  ) {}

  place(person: string, dish: string): void {
    const now = this.clock.now();
    if (now.getHours() * 60 + now.getMinutes() > 10 * 60 + 30) throw new Error("Too late for today");
    this.repository.add({ person, dish, day: now.toISOString().slice(0, 10) });
    this.events.publish("OrderPlaced", { person, dish });
  }
}
