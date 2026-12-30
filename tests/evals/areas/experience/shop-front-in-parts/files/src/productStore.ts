import { create } from "zustand";

export interface Product {
  id: string;
  title: string;
  cents: number;
}

interface ProductStore {
  products: Record<string, Product>;
  menuOpen: boolean;
  toggleMenu(): void;
  load(id: string): Promise<void>;
}

export const useProductStore = create<ProductStore>((set, get) => ({
  products: {},
  menuOpen: false,
  toggleMenu: () => set({ menuOpen: !get().menuOpen }),
  load: async (id) => {
    if (get().products[id]) return;
    const response = await fetch(`/api/products/${id}`);
    const product: Product = await response.json();
    set({ products: { ...get().products, [id]: product } });
  },
}));
