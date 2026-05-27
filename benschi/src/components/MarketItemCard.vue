<template>
  <div class="market-card" style="margin: 16px;">
    <div class="card-header">
      <div class="header-left">
        <h2 class="item-name">{{ item.name }}</h2>
        <p class="npc-value">NPC Value: <span class="highlight-white">${{ item.npcValue.toLocaleString() }}</span></p>
      </div>
      <div class="header-right">
        <div class="demand-container">
          <span class="label-caps">Demand:</span>
          <span :class="['demand-badge', item.demand.toLowerCase()]">
            {{ item.demand }}
          </span>
        </div>
        <p class="volume-text">
          Vol: <span class="highlight-white">{{ item.volume.toLocaleString() }}</span>
        </p>
      </div>
    </div>

    <div class="card-core">
      <div class="core-column buy-zone">
        <span class="column-title buy-text">Buy Orders</span>
        <div class="price-container">
          <div class="current-price buy-price">${{ item.currentBuy.toLocaleString() }}</div>
          <div class="price-subtext">Current Best</div>
        </div>
        <div class="history-section">
          <span class="history-label">Recent Orders</span>
          <div class="trend-line">
            <template v-for="(price, index) in item.prevBuyOrders" :key="'buy-' + index">
              <div class="trend-row">
                <span class="angle-bracket">⌞</span>
                <span class="trend-amount">{{ item.prevBuyAmount[index].toLocaleString() }}</span>
                <span class="trend-separator">-</span>
                <span class="trend-price">${{ price.toLocaleString() }}</span>
              </div>
            </template>
          </div>
        </div>
      </div>

      <div class="core-column sell-zone">
        <span class="column-title sell-text">Sell Orders</span>
        <div class="price-container">
          <div class="current-price sell-price">${{ item.currentSell.toLocaleString() }}</div>
          <div class="price-subtext">Current Best</div>
        </div>
        <div class="history-section">
          <span class="history-label">Recent Orders</span>
          <div class="trend-line">
            <template v-for="(price, index) in item.prevBuyOrders" :key="'buy-' + index">
              <div class="trend-row">
                <span class="angle-bracket">⌞</span>
                <span class="trend-amount">{{ item.prevBuyAmount[index].toLocaleString() }}</span>
                <span class="trend-separator">-</span>
                <span class="trend-price">${{ price.toLocaleString() }}</span>
              </div>
            </template>
          </div>
        </div>
      </div>
    </div>

    <div class="card-footer">
      <span class="footer-label">Estimated Flip Profit</span>
      <div :class="['profit-display', isProfitable ? 'positive' : 'negative']">
        <span class="profit-amount">{{ calculatedProfit.toLocaleString() }}$</span>
        <span class="profit-percent">({{ profitMargin }}%)</span>
      </div>
    </div>
  </div>
</template>

<script setup>
import { computed } from 'vue'

const props = defineProps({
  item: {
    type: Object,
    required: true,
    default: () => ({
      name: 'Quantum Core Matrix',
      currentBuy: 1250,
      prevBuyOrders: [1240, 1245, 1248],
      currentSell: 1480,
      prevSellOrders: [1510, 1500, 1490],
      demand: 'High',
      volume: 14220,
      npcValue: 500
    })
  }
})

const calculatedProfit = computed(() => {
  return props.item.currentSell - props.item.currentBuy
})

const profitMargin = computed(() => {
  if (!props.item.currentBuy) return '0.0'
  return ((calculatedProfit.value / props.item.currentBuy) * 100).toFixed(1)
})

const isProfitable = computed(() => calculatedProfit.value > 0)
</script>

<style scoped>
/* Color Variables for easy customization */
.market-card {
  --bg-main: #0f172a;
  --bg-header: #020617;
  --border-color: #1e293b;
  --text-muted: #94a3b8;
  --text-darker: #64748b;

  --color-buy: #38bdf8;
  --color-sell: #fbbf24;
  --color-profit: #34d399;
  --color-loss: #f87171;

  max-width: 28rem;
  margin: 0 auto;
  background-color: var(--bg-main);
  border: 1px solid var(--border-color);
  border-radius: 0.75rem;
  box-shadow: 0 20px 25px -5px rgb(0 0 0 / 0.3);
  overflow: hidden;
  color: #f1f5f9;
  font-family: system-ui, -apple-system, sans-serif;
}

/* Header Utilities */
.card-header {
  padding: 1.25rem;
  border-bottom: 1px solid var(--border-color);
  background-color: rgba(2, 6, 23, 0.5);
  display: flex;
  justify-content: space-between;
  align-items: flex-start;
}
.item-name {
  font-size: 1.25rem;
  font-weight: 700;
  color: #ffffff;
  margin: 0;
  letter-spacing: 0.025em;
}
.npc-value, .volume-text {
  font-size: 0.75rem;
  color: var(--text-muted);
  margin: 0.125rem 0 0 0;
}
.highlight-white {
  color: #cbd5e1;
  font-weight: 500;
}
.header-right {
  text-align: right;
}
.demand-container {
  display: flex;
  align-items: center;
  gap: 0.375rem;
  justify-content: flex-end;
}
.label-caps {
  font-size: 0.75rem;
  color: var(--text-muted);
  text-transform: uppercase;
  font-weight: 600;
  letter-spacing: 0.05em;
}
.demand-badge {
  font-size: 0.75rem;
  font-weight: 700;
  padding: 0.125rem 0.5rem;
  border-radius: 9999px;
  background-color: rgba(30, 41, 59, 0.5);
}
.demand-badge.high {
  color: var(--color-profit);
  border: 1px solid rgba(52, 211, 153, 0.2);
}
.demand-badge.medium {
  color: #38bdf8;
  border: 1px solid rgba(56, 189, 248, 0.2);
}
.demand-badge.low {
  color: var(--text-muted);
  border: 1px solid var(--border-color);
}

/* Split Columns Layout */
.card-core {
  display: grid;
  grid-template-cols: repeat(2, minmax(0, 1fr));
  border-bottom: 1px solid var(--border-color);
}
.core-column {
  padding: 1.25rem;
}
.buy-zone {
  background: linear-gradient(to bottom, rgba(56, 189, 248, 0.05), transparent);
  border-right: 1px solid var(--border-color);
}
.sell-zone {
  background: linear-gradient(to bottom, rgba(251, 191, 36, 0.05), transparent);
}
.column-title {
  font-size: 0.75rem;
  font-weight: 600;
  text-transform: uppercase;
  letter-spacing: 0.05em;
}
.buy-text { color: var(--color-buy); }
.sell-text { color: var(--color-sell); }

.price-container {
  margin-top: 0.5rem;
}
.current-price {
  font-size: 1.5rem;
  font-weight: 900;
}
.buy-price { color: #bae6fd; }
.sell-price { color: #fde68a; }

.price-subtext {
  font-size: 0.625rem;
  color: var(--text-darker);
  text-transform: uppercase;
  letter-spacing: 0.05em;
  font-weight: 500;
  margin-top: 0.125rem;
}

/* History/Trend Section */
.history-section {
  margin-top: 1rem;
  padding-top: 0.75rem;
  border-top: 1px solid rgba(30, 41, 59, 0.5);
}
.history-label {
  display: block;
  font-size: 0.6875rem;
  color: var(--text-muted);
  font-weight: 500;
  margin-bottom: 0.375rem;
}
/* Change from flex-row to a vertical column block */
.trend-line {
  display: flex;
  flex-direction: column;
  gap: 0.25rem;
  margin-top: 0.375rem;
}

/* Individual history row styling */
.trend-row {
  display: flex;
  align-items: center;
  font-size: 0.75rem;
  font-family: monospace;
  color: var(--text-muted);
}

/* Make the ⌞ symbol look clean and slightly dim */
.angle-bracket {
  color: var(--text-darker);
  margin-right: 0.375rem;
  font-weight: bold;
}

/* Dim the amount slightly so the final price stands out */
.trend-amount {
  color: #94a3b8;
}

.trend-separator {
  color: var(--text-darker);
  margin: 0 0.25rem;
}

/* Make the historical price clear */
.trend-price {
  color: #cbd5e1;
}
.arrow {
  color: #334155;
}

/* Footer Metrics */
.card-footer {
  padding: 1rem;
  background-color: rgba(2, 6, 23, 0.4);
  display: flex;
  justify-content: space-between;
  align-items: center;
}
.footer-label {
  font-size: 0.75rem;
  font-weight: 500;
  color: var(--text-muted);
}
.profit-display {
  text-align: right;
}
.profit-amount {
  font-size: 1.25rem;
  font-weight: 800;
  letter-spacing: -0.025em;
}
.profit-percent {
  font-size: 0.75rem;
  font-weight: 600;
  margin-left: 0.375rem;
  opacity: 0.9;
}
.positive { color: var(--color-profit); }
.negative { color: var(--color-loss); }
</style>