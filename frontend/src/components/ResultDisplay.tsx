import './ResultDisplay.css';

type ResultDisplayProps = {
  result: number | null;
  message: string | null;
};

export function ResultDisplay({ result, message }: ResultDisplayProps) {
  const hasResult = typeof result === 'number';
  const content = message ?? (hasResult ? result!.toString() : 'Run a calculation');
  const state = message ? 'error' : hasResult ? 'success' : 'idle';

  return (
    <section className={`result-display result-display--${state}`} aria-live="polite">
      <h2>Result</h2>
      <p>{content}</p>
    </section>
  );
}
