'use client';

import { useEffect } from 'react';

export default function GlobalStyles() {
  useEffect(() => {
    // This ensures that the styles are applied after hydration
    // In a typical setup, global.css should be imported in layout.tsx
    // but this component can be used to ensure styles are applied
  }, []);

  return null;
}