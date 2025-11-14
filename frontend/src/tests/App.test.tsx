import { describe, expect, it, vi, afterEach, beforeEach } from 'vitest';
import '@testing-library/jest-dom';
import { fireEvent, render, screen } from '@testing-library/react';

import App from '../App';

describe('Calculator UI', () => {
  beforeEach(() => {
    vi.spyOn(global, 'fetch').mockRejectedValue(new Error('offline'));
  });

  afterEach(() => {
    vi.restoreAllMocks();
  });

  it('shows fallback message when backend request fails', async () => {
    render(<App />);

    fireEvent.change(screen.getByLabelText('A'), { target: { value: '8' } });
    fireEvent.change(screen.getByLabelText('B'), { target: { value: '2' } });
    fireEvent.click(screen.getByRole('button', { name: /calculate/i }));

    const message = await screen.findByText(/unable to reach calculator/i);
    expect(message).toBeInTheDocument();
  });
});
