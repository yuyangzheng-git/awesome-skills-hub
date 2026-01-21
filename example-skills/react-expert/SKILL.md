---
name: react-expert
description: Advanced React patterns, hooks, performance optimization, and best practices. Use when building React applications, optimizing performance, or debugging React issues.
---

# React Expert

Advanced React development guidance and best practices.

## Hooks Best Practices

### useState

```javascript
// ✅ Good - use functional updates
const [count, setCount] = useState(0);
setCount(prev => prev + 1);

// ✅ Good - group related state
const [form, setForm] = useState({
  name: '',
  email: '',
  password: ''
});

// ❌ Bad - separate unrelated state
const [name, setName] = useState('');
const [email, setEmail] = useState('');
const [password, setPassword] = useState('');
```

### useEffect

```javascript
// ✅ Good - proper dependency array
useEffect(() => {
  const subscription = props.source.subscribe();
  return () => {
    subscription.unsubscribe();
  };
}, [props.source]);

// ✅ Good - separate concerns
useEffect(() => {
  document.title = props.title;
}, [props.title]);

useEffect(() => {
  tracking.track('view', props.page);
}, [props.page]);
```

### useCallback / useMemo

```javascript
// useCallback - memoize functions
const handleClick = useCallback(() => {
  setCount(c => c + 1);
}, []);

// useMemo - memoize expensive computations
const expensiveValue = useMemo(() => {
  return computeExpensiveValue(a, b);
}, [a, b]);
```

## Performance Optimization

1. **Memoization**
   - `React.memo()` for component memoization
   - `useCallback()` for function memoization
   - `useMemo()` for value memoization

2. **Code Splitting**
   ```javascript
   import React, { Suspense } from 'react';

   const OtherComponent = React.lazy(() => import('./OtherComponent'));

   function MyComponent() {
     return (
       <Suspense fallback={<Loading />}>
         <OtherComponent />
       </Suspense>
     );
   }
   ```

3. **Virtual Lists**
   - Use react-window for long lists
   - Only render visible items

4. **Avoid Unnecessary Re-renders**
   - Proper use of React.memo
   - Component composition over prop drilling

## Component Patterns

### Compound Components

```javascript
// ✅ Good - flexible compound component
<Tabs>
  <Tabs.List>
    <Tabs.Tab>Tab 1</Tabs.Tab>
    <Tabs.Tab>Tab 2</Tabs.Tab>
  </Tabs.List>
  <Tabs.Panels>
    <Tabs.Panel>Content 1</Tabs.Panel>
    <Tabs.Panel>Content 2</Tabs.Panel>
  </Tabs.Panels>
</Tabs>
```

### Render Props

```javascript
// ✅ Good - flexible with render props
<DataFetcher url="/api">
  {({ data, loading, error }) => (
    loading ? <Loading /> : <Display data={data} />
  )}
</DataFetcher>
```

### Custom Hooks

```javascript
// ✅ Good - extract and reuse logic
function useLocalStorage(key, initialValue) {
  const [storedValue, setStoredValue] = useState(() => {
    try {
      const item = window.localStorage.getItem(key);
      return item ? JSON.parse(item) : initialValue;
    } catch (error) {
      return initialValue;
    }
  });

  const setValue = (value) => {
    try {
      const valueToStore = value instanceof Function ? value(storedValue) : value;
      setStoredValue(valueToStore);
      window.localStorage.setItem(key, JSON.stringify(valueToStore));
    } catch (error) {
      console.error(error);
    }
  };

  return [storedValue, setValue];
}
```

## State Management Comparison

| Solution | Best For | Pros | Cons |
|----------|----------|------|------|
| useState | Simple local state | Simple, no setup | Gets messy with complexity |
| useReducer | Complex local state | Predictable updates | More verbose |
| Context | Low-frequency updates | No library needed | Re-renders all consumers |
| Zustand | Global state | Simple, fast | Small ecosystem |
| Redux Toolkit | Large apps | DevTools, middleware | Boilerplate |

## Common Pitfalls

1. **Mutating State**
   ```javascript
   // ❌ Bad - mutating state directly
   items.push(newItem);
   setItems(items);

   // ✅ Good - create new array
   setItems([...items, newItem]);
   ```

2. **Missing Dependencies**
   ```javascript
   // ❌ Bad - missing dependency
   useEffect(() => {
     fetchData(props.id);
   }, []);  // Empty array but uses props.id

   // ✅ Good - include all dependencies
   useEffect(() => {
     fetchData(props.id);
   }, [props.id]);
   ```

3. **Not Using Key in Lists**
   ```javascript
   // ❌ Bad - missing key
   {items.map(item => <Item />)}

   // ✅ Good - unique key
   {items.map(item => <Item key={item.id} />)}
   ```
