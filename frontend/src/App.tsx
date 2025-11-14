import { FormEvent } from 'react';

import { ResultDisplay } from './components/ResultDisplay';
import { useCalculator } from './hooks/useCalculator';

function App() {
  const {
    a,
    b,
    op,
    message,
    result,
    isSubmitting,
    setOperand,
    setOperator,
    calculate,
  } = useCalculator();

  const handleSubmit = (event: FormEvent<HTMLFormElement>) => {
    event.preventDefault();
    calculate();
  };

  return (
    <main className="calculator">
      <h1>Classic Calculator</h1>
      <form className="calculator__form" onSubmit={handleSubmit}>
        <label>
          A
          <input
            type="number"
            value={a}
            onChange={(event) => setOperand('a', event.target.value)}
            required
            inputMode="decimal"
          />
        </label>

        <label>
          Operator
          <select value={op} onChange={(event) => setOperator(event.target.value)} required>
            <option value="+">+</option>
            <option value="-">-</option>
            <option value="*">*</option>
            <option value="/">/</option>
          </select>
        </label>

        <label>
          B
          <input
            type="number"
            value={b}
            onChange={(event) => setOperand('b', event.target.value)}
            required
            inputMode="decimal"
          />
        </label>

        <button type="submit" disabled={isSubmitting}>
          {isSubmitting ? 'Calculating…' : 'Calculate'}
        </button>
      </form>

      <ResultDisplay result={result} message={message} />
    </main>
  );
}

export default App;
