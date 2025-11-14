import { useState } from 'react';

const API_URL = 'http://localhost:8000/calculate';

type OperandKey = 'a' | 'b';

type CalculatorState = {
  a: string;
  b: string;
  op: '+' | '-' | '*' | '/';
  result: number | null;
  message: string | null;
  isSubmitting: boolean;
  setOperand: (key: OperandKey, value: string) => void;
  setOperator: (value: string) => void;
  calculate: () => Promise<void>;
};

export function useCalculator(): CalculatorState {
  const [a, setA] = useState('0');
  const [b, setB] = useState('0');
  const [op, setOp] = useState<'+' | '-' | '*' | '/'>('+');
  const [result, setResult] = useState<number | null>(null);
  const [message, setMessage] = useState<string | null>(null);
  const [isSubmitting, setIsSubmitting] = useState(false);

  const setOperand = (key: OperandKey, value: string) => {
    if (key === 'a') {
      setA(value);
    } else {
      setB(value);
    }
  };

  const setOperator = (value: string) => {
    if (value === '+' || value === '-' || value === '*' || value === '/') {
      setOp(value);
    }
  };

  const calculate = async () => {
    setIsSubmitting(true);
    setMessage(null);

    try {
      const payload = {
        a: Number(a),
        b: Number(b),
        op,
      };

      if (Number.isNaN(payload.a) || Number.isNaN(payload.b)) {
        setResult(null);
        setMessage('Inputs must be valid numbers');
        return;
      }

      const response = await fetch(API_URL, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify(payload),
      });

      const body = await response.json();
      setResult(body.result);
      setMessage(body.message ?? null);
    } catch (error) {
      setResult(null);
      setMessage('Unable to reach calculator service');
    } finally {
      setIsSubmitting(false);
    }
  };

  return {
    a,
    b,
    op,
    result,
    message,
    isSubmitting,
    setOperand,
    setOperator,
    calculate,
  };
}
