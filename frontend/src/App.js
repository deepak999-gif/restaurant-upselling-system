import React, { useEffect, useRef, useState } from "react";
import "./App.css";

const formatPrice = (value) => `Rs. ${value}`;
const createBillEntry = (name, price, type) => ({ name, price, type });
const API_BASE_URL = (process.env.REACT_APP_API_BASE_URL || "").replace(/\/$/, "");
const apiUrl = (path) => `${API_BASE_URL}${path}`;

function ScratchCard({
  eyebrow,
  title,
  description,
  locked,
  lockedMessage,
  items,
  loading,
  error,
  emptyMessage,
  coverLabel,
  coverAccent,
  onScratchStart,
  resetKey,
}) {
  const canvasRef = useRef(null);
  const containerRef = useRef(null);
  const scratchingRef = useRef(false);
  const startedRef = useRef(false);
  const measureRef = useRef(0);
  const [revealed, setRevealed] = useState(false);

  useEffect(() => {
    setRevealed(false);
    scratchingRef.current = false;
    startedRef.current = false;
  }, [resetKey]);

  useEffect(() => {
    const canvas = canvasRef.current;
    const container = containerRef.current;

    if (!canvas || !container || locked || revealed) {
      return undefined;
    }

    const context = canvas.getContext("2d");
    if (!context) {
      return undefined;
    }

    const drawCover = () => {
      const rect = container.getBoundingClientRect();
      const ratio = window.devicePixelRatio || 1;
      const width = Math.max(rect.width, 1);
      const height = Math.max(rect.height, 1);

      canvas.width = width * ratio;
      canvas.height = height * ratio;
      canvas.style.width = `${width}px`;
      canvas.style.height = `${height}px`;

      context.setTransform(ratio, 0, 0, ratio, 0, 0);
      context.globalCompositeOperation = "source-over";

      const gradient = context.createLinearGradient(0, 0, width, height);
      gradient.addColorStop(0, "#efe4cf");
      gradient.addColorStop(0.5, "#d8c3a2");
      gradient.addColorStop(1, coverAccent);

      context.fillStyle = gradient;
      context.fillRect(0, 0, width, height);

      context.fillStyle = "rgba(255, 255, 255, 0.24)";
      for (let i = -height; i < width; i += 26) {
        context.fillRect(i, 0, 10, height);
      }

      context.fillStyle = "rgba(78, 54, 28, 0.92)";
      context.textAlign = "center";
      context.textBaseline = "middle";
      context.font = "700 22px Georgia, serif";
      context.fillText(coverLabel, width / 2, height / 2 - 8);

      context.font = "500 12px Arial, sans-serif";
      context.fillText("Scratch with your finger", width / 2, height / 2 + 22);
    };

    drawCover();
    window.addEventListener("resize", drawCover);

    return () => {
      window.removeEventListener("resize", drawCover);
    };
  }, [coverAccent, coverLabel, locked, resetKey, revealed]);

  const measureReveal = () => {
    const now = Date.now();
    if (now - measureRef.current < 140) {
      return;
    }

    measureRef.current = now;

    const canvas = canvasRef.current;
    if (!canvas) {
      return;
    }

    const context = canvas.getContext("2d", { willReadFrequently: true });
    if (!context) {
      return;
    }

    const { data, width, height } = context.getImageData(0, 0, canvas.width, canvas.height);
    let transparentPixels = 0;
    const totalPixels = width * height;

    for (let i = 3; i < data.length; i += 4) {
      if (data[i] === 0) {
        transparentPixels += 1;
      }
    }

    const ratio = transparentPixels / totalPixels;
    if (ratio > 0.25) {
      setRevealed(true);
    }
  };

  const scratch = (event) => {
    const canvas = canvasRef.current;
    if (!canvas || locked || revealed) {
      return;
    }

    const context = canvas.getContext("2d");
    if (!context) {
      return;
    }

    const rect = canvas.getBoundingClientRect();
    const x = event.clientX - rect.left;
    const y = event.clientY - rect.top;

    context.globalCompositeOperation = "destination-out";
    context.beginPath();
    context.arc(x, y, 14, 0, Math.PI * 2);
    context.fill();

    measureReveal();
  };

  const handlePointerDown = (event) => {
    if (locked || revealed) {
      return;
    }

    scratchingRef.current = true;
    event.currentTarget.setPointerCapture(event.pointerId);

    if (!startedRef.current) {
      startedRef.current = true;
      onScratchStart();
    }

    scratch(event);
  };

  const handlePointerMove = (event) => {
    if (!scratchingRef.current) {
      return;
    }

    scratch(event);
  };

  const handlePointerUp = (event) => {
    scratchingRef.current = false;
    event.currentTarget.releasePointerCapture(event.pointerId);
  };

  const showResult = revealed && !locked;
  return (
    <section className={`scratch-card ${locked ? "scratch-card--locked" : ""}`}>
      <div className="scratch-card__copy">
        <p className="scratch-card__eyebrow">{eyebrow}</p>
        <h2>{title}</h2>
        <p>{description}</p>
      </div>

      <div
        ref={containerRef}
        className={`scratch-card__surface ${showResult ? "scratch-card__surface--revealed" : ""}`}
      >
        <div className={`scratch-card__result ${showResult ? "scratch-card__result--visible" : ""}`}>
          {locked ? (
            <div className="scratch-card__status">
              <span className="scratch-card__badge">Locked</span>
              <p>{lockedMessage}</p>
            </div>
          ) : loading ? (
            <div className="scratch-card__status">
              <span className="scratch-card__badge">Finding</span>
              <p>Checking your order and preparing your surprise...</p>
            </div>
          ) : error ? (
            <div className="scratch-card__status">
              <span className="scratch-card__badge scratch-card__badge--error">Oops</span>
              <p>{error}</p>
            </div>
          ) : items.length > 0 ? (
            <>
              <span className="scratch-card__badge">Revealed</span>
              <div className="scratch-card__items">
                {items.map((item) => (
                  <article key={item} className="scratch-card__pill">
                    {item}
                  </article>
                ))}
              </div>
            </>
          ) : (
            <div className="scratch-card__status">
              <span className="scratch-card__badge">Try Again</span>
              <p>{emptyMessage}</p>
            </div>
          )}
        </div>

        {!locked && !showResult && (
          <div className="scratch-card__tease">
            <span className="scratch-card__badge">Keep Scratching</span>
            <p>{startedRef.current ? "Keep scratching to uncover the surprise." : "Scratch the card to reveal the surprise."}</p>
          </div>
        )}

        {!locked && !revealed && (
          <canvas
            ref={canvasRef}
            className="scratch-card__canvas"
            onPointerDown={handlePointerDown}
            onPointerMove={handlePointerMove}
            onPointerUp={handlePointerUp}
            onPointerCancel={handlePointerUp}
          />
        )}
      </div>
    </section>
  );
}

function App() {
  const [menu, setMenu] = useState([]);
  const [selectedItems, setSelectedItems] = useState([]);
  const [chosenAddOn, setChosenAddOn] = useState(null);
  const [screenError, setScreenError] = useState("");
  const [recommended, setRecommended] = useState(null);
  const [freeItem, setFreeItem] = useState(null);
  const [recommendationLoading, setRecommendationLoading] = useState(false);
  const [freeLoading, setFreeLoading] = useState(false);
  const [recommendationError, setRecommendationError] = useState("");
  const [freeError, setFreeError] = useState("");
  const [recommendationResetKey, setRecommendationResetKey] = useState(0);
  const [freeResetKey, setFreeResetKey] = useState(0);

  useEffect(() => {
    let active = true;

    fetch(apiUrl("/menu"))
      .then((response) => {
        if (!response.ok) {
          throw new Error("Failed to load menu");
        }

        return response.json();
      })
      .then((data) => {
        if (active) {
          setMenu(data);
        }
      })
      .catch(() => {
        if (active) {
          setScreenError("Backend is not running or the menu could not be loaded.");
        }
      });

    return () => {
      active = false;
    };
  }, []);

  const priceMap = menu.reduce((accumulator, item) => {
    accumulator[item.item] = Number(item.price) || 0;
    return accumulator;
  }, {});

  const getPrice = (item) => priceMap[item] ?? 0;

  const getLineItemsTotal = (items) => items.reduce((total, item) => total + getPrice(item), 0);

  const resetScratchFlow = () => {
    setRecommended(null);
    setChosenAddOn(null);
    setFreeItem(null);
    setRecommendationError("");
    setFreeError("");
    setRecommendationLoading(false);
    setFreeLoading(false);
    setRecommendationResetKey((value) => value + 1);
    setFreeResetKey((value) => value + 1);
  };

  const handleSelect = (item) => {
    setScreenError("");
    resetScratchFlow();

    setSelectedItems((currentItems) => {
      if (currentItems.includes(item)) {
        return currentItems.filter((currentItem) => currentItem !== item);
      }

      return [...currentItems, item];
    });
  };

  const loadRecommendation = async () => {
    if (recommendationLoading || selectedItems.length === 0) {
      return;
    }

    setRecommendationLoading(true);
    setRecommendationError("");

    try {
      const response = await fetch(apiUrl("/recommend"), {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ items: selectedItems }),
      });

      if (!response.ok) {
        throw new Error("Could not fetch recommendations.");
      }

      const data = await response.json();
      setRecommended(data.recommended ?? null);
      setChosenAddOn(null);
      setFreeItem(null);
      setFreeError("");
      setFreeResetKey((value) => value + 1);
    } catch (error) {
      setRecommendationError("Could not fetch recommendations.");
      setRecommended(null);
    } finally {
      setRecommendationLoading(false);
    }
  };

  const loadFreeItems = async () => {
    if (freeLoading || !recommended) {
      return;
    }

    setFreeLoading(true);
    setFreeError("");

    try {
      const response = await fetch(apiUrl("/free"), {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ items: [recommended] }),
      });

      if (!response.ok) {
        throw new Error("Could not fetch free items.");
      }

      const data = await response.json();
      setFreeItem(data.free ?? null);
    } catch (error) {
      setFreeError("Could not fetch free items.");
      setFreeItem(null);
    } finally {
      setFreeLoading(false);
    }
  };

  const handleAddOnToggle = (item) => {
    setChosenAddOn((currentItem) => (currentItem === item ? null : item));
  };

  const finalOrderItems = [
    ...selectedItems,
    ...(chosenAddOn ? [chosenAddOn] : []),
    ...(chosenAddOn && freeItem ? [freeItem] : []),
  ];
  const billEntries = [
    ...selectedItems.map((item) => createBillEntry(item, getPrice(item), "Selected")),
    ...(chosenAddOn ? [createBillEntry(chosenAddOn, getPrice(chosenAddOn), "Add-on")] : []),
    ...(chosenAddOn && freeItem ? [createBillEntry(freeItem, getPrice(freeItem), "Free")] : []),
  ];
  const selectedTotal = getLineItemsTotal(selectedItems);
  const addOnTotal = chosenAddOn ? getPrice(chosenAddOn) : 0;
  const freeItemsValue = chosenAddOn && freeItem ? getPrice(freeItem) : 0;
  const payableTotal = selectedTotal + addOnTotal;

  return (
    <main className="app-shell">
      <section className="hero">
        <div className="hero__copy">
          <p className="hero__eyebrow">Scratch. Reveal. Delight.</p>
          <h1>Turn your menu into a playful reward experience.</h1>
          <p className="hero__text">
            Pick dishes, scratch with your finger, and uncover the add-on and free item waiting inside.
          </p>
        </div>

        <div className="hero__panel">
          <span className="hero__panel-label">Selected items</span>
          <div className="hero__selection">
            {finalOrderItems.length > 0 ? finalOrderItems.join(", ") : "No items selected yet"}
          </div>
          <p className="hero__panel-note">
            Scratch to preview both rewards, then decide whether to include the recommended add-on and claim the free gift.
          </p>
        </div>
      </section>

      <section className="menu-panel">
        <div className="section-heading">
          <p className="section-heading__eyebrow">Menu</p>
          <h2>Build your meal</h2>
        </div>

        {screenError && <p className="app-error">{screenError}</p>}

        <div className="menu-grid">
          {menu.map((item) => {
            const checked = selectedItems.includes(item.item);

            return (
              <label key={item.item} className={`menu-card ${checked ? "menu-card--selected" : ""}`}>
                <input
                  type="checkbox"
                  checked={checked}
                  onChange={() => handleSelect(item.item)}
                />
                <span className="menu-card__category">{item.category}</span>
                <strong>{item.item}</strong>
                <span className="menu-card__price">Rs. {item.price}</span>
              </label>
            );
          })}
        </div>
      </section>

      <section className="scratch-grid">
        <ScratchCard
          eyebrow="Scratch One"
          title="Reveal your perfect add-on"
          description="A silky scratch layer sits on top. Rub it away to see what pairs beautifully with your meal."
          locked={selectedItems.length === 0}
          lockedMessage="Select at least one menu item to unlock this card."
          items={recommended ? [`${recommended} - ${formatPrice(getPrice(recommended))}`] : []}
          loading={recommendationLoading}
          error={recommendationError}
          emptyMessage="This order does not have an add-on suggestion yet."
          coverLabel="Scratch For Add-On"
          coverAccent="#c98f43"
          onScratchStart={loadRecommendation}
          resetKey={recommendationResetKey}
        />

        <ScratchCard
          eyebrow="Scratch Two"
          title="Uncover your free surprise"
          description="Let the customer preview the free item first, then they can decide whether the recommendation is worth adding."
          locked={!recommended}
          lockedMessage="Reveal the recommended add-on first to preview the free gift."
          items={freeItem ? [`${freeItem} - ${formatPrice(getPrice(freeItem))}`] : []}
          loading={freeLoading}
          error={freeError}
          emptyMessage="No free gift is attached to this add-on yet."
          coverLabel="Scratch For Free Gift"
          coverAccent="#d76b4d"
          onScratchStart={loadFreeItems}
          resetKey={freeResetKey}
        />
      </section>

      {recommended && (
        <section className="menu-panel order-panel">
          <div className="section-heading">
            <p className="section-heading__eyebrow">Add-On Choice</p>
            <h2>Decide what joins the order</h2>
          </div>

          <div className="addon-grid">
            <button
              type="button"
              className={`addon-card ${chosenAddOn === recommended ? "addon-card--selected" : ""}`}
              onClick={() => handleAddOnToggle(recommended)}
            >
              <span className="addon-card__label">
                {chosenAddOn === recommended ? "Added to order" : "Tap to add"}
              </span>
              <strong>{recommended}</strong>
              <span className="addon-card__price">{formatPrice(getPrice(recommended))}</span>
              <span className="addon-card__hint">
                {chosenAddOn === recommended
                  ? "This add-on is included, so the free scratched item will also be added."
                  : "Skip this if the customer wants only the original order and no free item."}
              </span>
            </button>
          </div>
        </section>
      )}

      <section className="menu-panel order-panel">
        <div className="section-heading">
          <p className="section-heading__eyebrow">Order Summary</p>
          <h2>What the customer will receive</h2>
        </div>

        <div className="order-summary">
          <div className="order-summary__block">
            <span className="order-summary__title">Selected dishes</span>
            <p>{selectedItems.length > 0 ? selectedItems.join(", ") : "No base items selected yet."}</p>
            <strong className="order-summary__amount">{formatPrice(selectedTotal)}</strong>
          </div>

          <div className="order-summary__block">
            <span className="order-summary__title">Added recommended items</span>
            <p>{chosenAddOn ? chosenAddOn : "No recommended add-on included."}</p>
            <strong className="order-summary__amount">{formatPrice(addOnTotal)}</strong>
          </div>

          <div className="order-summary__block">
            <span className="order-summary__title">Free items</span>
            <p>
              {!freeItem
                ? "Scratch the second card to preview the free item."
                : !chosenAddOn
                  ? `${freeItem} is visible, but it will only be added if the recommendation is selected.`
                  : freeItem}
            </p>
            <strong className="order-summary__amount order-summary__amount--free">
              {!freeItem
                ? formatPrice(0)
                : formatPrice(getPrice(freeItem))}
            </strong>
          </div>

          <div className="order-summary__block order-summary__block--bill">
            <span className="order-summary__title">Customer bill</span>
            <p>
              {finalOrderItems.length === 0
                ? "No items in the order yet."
                : freeItem
                  ? `${finalOrderItems.join(", ")}`
                  : `${[...selectedItems, ...(chosenAddOn ? [chosenAddOn] : [])].join(", ")}`}
            </p>
            {billEntries.length > 0 && (
              <div className="bill-items">
                {billEntries.map((entry) => (
                  <div key={`${entry.type}-${entry.name}`} className="bill-items__row">
                    <div>
                      <span className="bill-items__name">{entry.name}</span>
                      <span className="bill-items__type">{entry.type}</span>
                    </div>
                    <strong>{formatPrice(entry.price)}</strong>
                  </div>
                ))}
              </div>
            )}
            <div className="bill-totals">
              <div className="bill-totals__row">
                <span>Subtotal</span>
                <strong>{formatPrice(payableTotal + (chosenAddOn ? freeItemsValue : 0))}</strong>
              </div>
              <div className="bill-totals__row bill-totals__row--discount">
                <span>Free item discount</span>
                <strong>{chosenAddOn ? `- ${formatPrice(freeItemsValue)}` : formatPrice(0)}</strong>
              </div>
              <div className="bill-totals__row bill-totals__row--total">
                <span>Total to pay</span>
                <strong>{formatPrice(payableTotal)}</strong>
              </div>
            </div>
          </div>
        </div>
      </section>
    </main>
  );
}

export default App;
