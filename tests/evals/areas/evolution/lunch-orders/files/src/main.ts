import { systemClock } from "./clock";
import { EventBus } from "./eventBus";
import { OrderRepositoryFactory } from "./orderRepository";
import { Orders } from "./orders";
import { serve } from "./server";

serve(new Orders(new OrderRepositoryFactory().create(), new EventBus(), systemClock));
