type Handler = (data: unknown) => void;

export class EventBus {
  private readonly handlers = new Map<string, Handler[]>();

  subscribe(name: string, handler: Handler): void {
    this.handlers.set(name, [...(this.handlers.get(name) ?? []), handler]);
  }

  publish(name: string, data: unknown): void {
    for (const handler of this.handlers.get(name) ?? []) handler(data);
  }
}
