<template>
  <aside>
    <div class="logo"><i class="fas fa-cube"></i>Benschi</div>
    <nav>
      <ul>
        <li
            :class="{ active: currentTab === 'dashboard' }"
            @click="changeTab('dashboard', 'Dashboard')"
        >
          <i class="fas fa-chart-line"></i> Dashboard
        </li>
        <li
            :class="{ active: currentTab === 'dimstorage' }"
            @click="changeTab('dimstorage', 'DimStorage')"
        >
          <i class="fas fa-box"></i> DimStorage
        </li>
        <li
            :class="{ active: currentTab === 'ae2' }"
            @click="changeTab('ae2', 'AE2 Network')"
        >
          <i class="fas fa-network-wired"></i> AE2 Network
        </li>
        <li
            :class="{ active: currentTab === 'notes' }"
            @click="changeTab('notes', 'Notes')"
        >
          <i class="fas fa-sticky-note"></i> Notes
        </li>
      </ul>
      <div style="margin-bottom: 40px;"></div>
    </nav>

    <div style="margin-bottom: 10px; display: flex; flex-direction: row;">
      <i class="fas fa-coins icon"></i>
      <div class="logo">
        Sky
      </div>
      <div class="logo_2">
        block
      </div>
    </div>
    <nav id="nav__skyblock">
      <ul>
        <li
            :class="{ active: currentTab === 'bazaar' }"
            @click="changeTab('bazaar', 'Bazaar')"
        >
          <i class="fas fa-coins"></i> Bazaar
        </li>
        <li
            :class="{ active: currentTab === 'forge' }"
            @click="changeTab('forge', 'Forge')"
        >
          <i class="fas fa-hammer"></i> Forge
        </li>
        <li
            :class="{ active: currentTab === 'kat' }"
            @click="changeTab('kat', 'Kat')"
          >
          <i class="fas fa-balance-scale"></i> Kat
        </li>
      </ul>
    </nav>
  </aside>

  <main>
    <header>
      <h1><span id="page-title">{{ activeTitle }}</span></h1>
      <div class="version-tag">v2.0.0</div>
    </header>

    <section v-if="currentTab === 'dashboard'" id="tab-dashboard" class="tab-content">
      <!--
      <MarketItemCard
          v-for="marketItem in marketItems"
          :key="marketItem.id"
          :item="marketItem"
      />
      -->

      <MIC_BZ_NPC
          v-for="mic in marktItems_BZ_NPC"
          :key="mic.id"
          :item="mic"
      />

    </section>

    <section v-if="currentTab === 'dimstorage'" id="tab-dimstorage" class="tab-content">
    </section>

    <section v-if="currentTab === 'ae2'" id="tab-ae2" class="tab-content">
    </section>

    <section v-if="currentTab === 'notes'" id="tab-notes" class="tab-content">
    </section>

    <section v-if="currentTab === 'bazaar'" id="tab-bazaar" class="tab-content">
    </section>

    <section v-if="currentTab === 'forge'" id="tab-forge" class="tab-content">
    </section>
  </main>
</template>

<script setup>
/* Usage: <example /> */
import {ref} from 'vue';
import MarketItemCard from "@/components/MarketItemCard.vue";
import MIC_BZ_NPC from '@/components/MarketItemCard_bz_npc.vue';

const currentTab = ref('dashboard');
const activeTitle = ref('Dashboard');

const changeTab = (target, title) => {
  currentTab.value = target;
  activeTitle.value = title;
};

const marketItems = ref([
  {
    id: 1,
    name: 'Carrot',
    currentBuy: 1250,
    prevBuyAmount: [95, 280, 8321],
    prevBuyOrders: [1240, 1245, 1248],
    currentSell: 1480,
    prevSellAmounts: [2391, 71680, 4134],
    prevSellOrders: [1510, 1500, 1490],
    demand: 'High',
    volume: 14220,
    npcValue: 500
  },
  {
    id: 2,
    name: 'Potato',
    currentBuy: 1300,
    prevBuyAmount: [23, 49, 810],
    prevBuyOrders: [1450, 4900, 12800],
    currentSell: 980,
    prevSellAmounts: [21, 39, 210],
    prevSellOrders: [239, 495, 870],
    demand: 'High',
    volume: 432910,
    npcValue: 1450
  }
])

const marktItems_BZ_NPC = ref([
  {
    id: 1,
    name: 'Beetroot',
    currentBuy: 1250,
    prevBuyAmount: [95, 280, 8321],
    prevBuyOrders: [1240, 1245, 1248],
    demand: 'High',
    volume: 14220,
    npcValue: 500
  }
])
</script>