import React, { useEffect, useMemo, useState } from "react";
import "./App.css";

const API_BASE_URL = (process.env.REACT_APP_API_BASE_URL || "").replace(/\/$/, "");
const apiUrl = (path) => `${API_BASE_URL}${path}`;
const formatPrice = (value) => `Rs. ${Number(value || 0).toFixed(0)}`;

function App() {
  const [menu, setMenu] = useState([]);
  const [selectedItems, setSelectedItems] = useState([]);
  const [search, setSearch] = useState("");
  const [activeSection, setActiveSection] = useState("All");
  const [loadingMenu, setLoadingMenu] = useState(true);
  const [loadingRecommendations, setLoadingRecommendations] = useState(false);
  const [screenError, setScreenError] = useState("");
  const [recommendationError, setRecommendationError] = useState("");
  const [basketInsight, setBasketInsight] = useState(null);
  const [recommendations, setRecommendations] = useState([]);
  const [appliedOffer, setAppliedOffer] = useState(null);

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
        if (!active) {
          return;
        }
        setMenu(data);
        setLoadingMenu(false);
      })
      .catch(() => {
        if (!active) {
          return;
        }
        setScreenError("The backend menu could not be loaded.");
        setLoadingMenu(false);
      });

    return () => {
      active = false;
    };
  }, []);

  useEffect(() => {
    if (selectedItems.length === 0) {
      setRecommendations([]);
      setBasketInsight(null);
      setRecommendationError("");
      setAppliedOffer(null);
      return;
    }

    let active = true;
    setLoadingRecommendations(true);
    setRecommendationError("");

    fetch(apiUrl("/recommend"), {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ items: selectedItems }),
    })
      .then((response) => {
        if (!response.ok) {
          throw new Error("Failed to load recommendations");
        }
        return response.json();
      })
      .then((data) => {
        if (!active) {
          return;
        }
        setBasketInsight(data.basket ?? null);
        setRecommendations(data.recommendations ?? []);
      })
      .catch(() => {
        if (!active) {
          return;
        }
        setRecommendationError("Recommendations could not be generated.");
        setRecommendations([]);
      })
      .finally(() => {
        if (active) {
          setLoadingRecommendations(false);
        }
      });

    return () => {
      active = false;
    };
  }, [selectedItems]);

  const sectionOptions = useMemo(() => {
    const sections = Array.from(new Set(menu.map((item) => item.section))).sort();
    return ["All", ...sections];
  }, [menu]);

  const filteredMenu = useMemo(() => {
    const query = search.trim().toLowerCase();
    return menu.filter((item) => {
      const matchesSection = activeSection === "All" || item.section === activeSection;
      const haystack = `${item.item} ${item.section} ${item.role} ${item.cuisine}`.toLowerCase();
      const matchesSearch = !query || haystack.includes(query);
      return matchesSection && matchesSearch;
    });
  }, [activeSection, menu, search]);

  const groupedMenu = useMemo(() => {
    return filteredMenu.reduce((accumulator, item) => {
      if (!accumulator[item.section]) {
        accumulator[item.section] = [];
      }
      accumulator[item.section].push(item);
      return accumulator;
    }, {});
  }, [filteredMenu]);

  const menuLookup = useMemo(() => {
    return menu.reduce((accumulator, item) => {
      accumulator[item.item] = item;
      return accumulator;
    }, {});
  }, [menu]);

  const selectedMenuItems = selectedItems
    .map((itemName) => menuLookup[itemName])
    .filter(Boolean);

  const selectedBaseTotal = selectedMenuItems.reduce((sum, item) => sum + Number(item.price || 0), 0);
  const appliedAddOnTotal = appliedOffer ? Number(appliedOffer.addon_price || 0) : 0;
  const finalTotal = selectedBaseTotal + appliedAddOnTotal;

  const toggleSelection = (itemName) => {
    setAppliedOffer(null);
    setSelectedItems((currentItems) =>
      currentItems.includes(itemName)
        ? currentItems.filter((current) => current !== itemName)
        : [...currentItems, itemName]
    );
  };

  const previewOffer = recommendations[0] || null;

  return (
    <main className="app-shell">
      <section className="hero">
        <div className="hero__copy">
          <p className="hero__eyebrow">Restaurant Offer Engine</p>
          <h1>Recommend profitable add-ons with a free delight that still keeps the table margin healthy.</h1>
          <p className="hero__text">
            Select dishes from the real menu, and the app will suggest paid items that improve the meal
            experience while attaching a low-cost complimentary item customers love.
          </p>
        </div>

        <div className="hero__panel">
          <div className="metric">
            <span className="metric__label">Selected dishes</span>
            <strong>{selectedItems.length}</strong>
          </div>
          <div className="metric">
            <span className="metric__label">Base order</span>
            <strong>{formatPrice(selectedBaseTotal)}</strong>
          </div>
          <div className="metric">
            <span className="metric__label">Best freebie plan</span>
            <strong>{previewOffer ? previewOffer.free_item : "Pick dishes first"}</strong>
          </div>
          <p className="hero__panel-note">
            The profit numbers are planning estimates based on dish-type food cost bands, so the restaurant can
            use freebies carefully instead of giving away margin blindly.
          </p>
        </div>
      </section>

      <section className="workspace">
        <div className="workspace__main">
          <section className="panel panel--menu">
            <div className="panel__heading">
              <div>
                <p className="section-label">Menu selection</p>
                <h2>Build the customer basket</h2>
              </div>
              <div className="menu-tools">
                <input
                  type="search"
                  value={search}
                  onChange={(event) => setSearch(event.target.value)}
                  placeholder="Search dosa, paneer, soup..."
                />
              </div>
            </div>

            <div className="section-pills">
              {sectionOptions.map((section) => (
                <button
                  key={section}
                  type="button"
                  className={`section-pill ${activeSection === section ? "section-pill--active" : ""}`}
                  onClick={() => setActiveSection(section)}
                >
                  {section}
                </button>
              ))}
            </div>

            {screenError && <p className="app-error">{screenError}</p>}
            {loadingMenu && <p className="app-note">Loading menu...</p>}

            {!loadingMenu &&
              Object.entries(groupedMenu).map(([section, items]) => (
                <div key={section} className="menu-group">
                  <div className="menu-group__heading">
                    <h3>{section}</h3>
                    <span>{items.length} items</span>
                  </div>

                  <div className="menu-grid">
                    {items.map((item) => {
                      const checked = selectedItems.includes(item.item);

                      return (
                        <button
                          key={item.item}
                          type="button"
                          className={`menu-card ${checked ? "menu-card--selected" : ""}`}
                          onClick={() => toggleSelection(item.item)}
                        >
                          <span className="menu-card__meta">{item.role.replaceAll("_", " ")}</span>
                          <strong>{item.item}</strong>
                          <span className="menu-card__price">{formatPrice(item.price)}</span>
                        </button>
                      );
                    })}
                  </div>
                </div>
              ))}

            {!loadingMenu && filteredMenu.length === 0 && (
              <p className="app-note">No items matched the current filter.</p>
            )}
          </section>
        </div>

        <aside className="workspace__side">
          <section className="panel">
            <p className="section-label">Selected order</p>
            <h2>Basket summary</h2>
            <div className="summary-list">
              {selectedMenuItems.length > 0 ? (
                selectedMenuItems.map((item) => (
                  <div key={item.item} className="summary-row">
                    <div>
                      <strong>{item.item}</strong>
                      <span>{item.section}</span>
                    </div>
                    <strong>{formatPrice(item.price)}</strong>
                  </div>
                ))
              ) : (
                <p className="app-note">Select dishes to generate offers.</p>
              )}
            </div>
          </section>

          <section className="panel">
            <p className="section-label">AI offer plan</p>
            <h2>Recommended bundles</h2>
            {loadingRecommendations && <p className="app-note">Calculating best add-ons...</p>}
            {recommendationError && <p className="app-error">{recommendationError}</p>}
            {!loadingRecommendations && selectedItems.length === 0 && (
              <p className="app-note">Choose at least one menu item to unlock the recommendation engine.</p>
            )}
            {!loadingRecommendations && selectedItems.length > 0 && recommendations.length === 0 && !recommendationError && (
              <p className="app-note">No profitable offer bundle was found for the current basket.</p>
            )}

            <div className="offer-stack">
              {recommendations.map((offer) => {
                const active = appliedOffer?.addon === offer.addon;
                return (
                  <article key={offer.addon} className={`offer-card ${active ? "offer-card--active" : ""}`}>
                    <div className="offer-card__top">
                      <span className="offer-card__tag">{offer.strategy_tag}</span>
                      <strong>{offer.addon}</strong>
                      <span className="offer-card__price">{formatPrice(offer.addon_price)}</span>
                    </div>

                    <p className="offer-card__reason">{offer.reason}</p>

                    <div className="offer-card__gift">
                      <span>Free with this offer</span>
                      <strong>{offer.free_item}</strong>
                    </div>

                    <div className="offer-card__economics">
                      <div>
                        <span>Gross margin estimate</span>
                        <strong>{formatPrice(offer.gross_margin_value)}</strong>
                      </div>
                      <div>
                        <span>Freebie cost estimate</span>
                        <strong>{formatPrice(offer.free_item_est_cost)}</strong>
                      </div>
                      <div>
                        <span>Profit after free item</span>
                        <strong>{formatPrice(offer.estimated_profit_after_free)}</strong>
                      </div>
                    </div>

                    <button type="button" className="apply-button" onClick={() => setAppliedOffer(offer)}>
                      {active ? "Applied to bill" : "Apply this bundle"}
                    </button>
                  </article>
                );
              })}
            </div>
          </section>

          <section className="panel panel--bill">
            <p className="section-label">Customer-facing bill</p>
            <h2>Final order preview</h2>
            <div className="bill-box">
              <div className="bill-box__section">
                <span className="bill-box__title">Base dishes</span>
                <p>{selectedItems.length > 0 ? selectedItems.join(", ") : "None selected yet."}</p>
              </div>

              <div className="bill-box__section">
                <span className="bill-box__title">Recommended paid add-on</span>
                <p>{appliedOffer ? `${appliedOffer.addon} (${formatPrice(appliedOffer.addon_price)})` : "No add-on selected."}</p>
              </div>

              <div className="bill-box__section">
                <span className="bill-box__title">Complimentary item</span>
                <p>{appliedOffer ? `${appliedOffer.free_item} - complimentary` : "No complimentary item yet."}</p>
              </div>

              <div className="bill-total">
                <div className="bill-total__row">
                  <span>Base order total</span>
                  <strong>{formatPrice(selectedBaseTotal)}</strong>
                </div>
                <div className="bill-total__row">
                  <span>Applied add-on</span>
                  <strong>{formatPrice(appliedAddOnTotal)}</strong>
                </div>
                <div className="bill-total__row bill-total__row--discount">
                  <span>Complimentary item discount</span>
                  <strong>{formatPrice(0)}</strong>
                </div>
                <div className="bill-total__row bill-total__row--final">
                  <span>Total to pay</span>
                  <strong>{formatPrice(finalTotal)}</strong>
                </div>
              </div>

              {basketInsight && (
                <div className="insight-box">
                  <span className="bill-box__title">Basket insight</span>
                  <p>
                    {basketInsight.selected_count} dishes selected across {basketInsight.sections.join(", ") || "the menu"}.
                  </p>
                  <p>Current basket value: {formatPrice(basketInsight.selected_total)}</p>
                </div>
              )}
            </div>
          </section>
        </aside>
      </section>
    </main>
  );
}

export default App;
