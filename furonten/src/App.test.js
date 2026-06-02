import { render, screen } from '@testing-library/react';
import App from './App';

test('renders newsletter heading', () => {
  render(<App />);
  const headingElement = screen.getByRole('heading', { name: /newsletter/i });
  expect(headingElement).toBeInTheDocument();
});
