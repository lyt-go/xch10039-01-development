<template>
  <section class="page">
    <header class="page-head">
      <div>
        <h2>跨模块数据链路</h2>
        <p class="page-desc">贯通光伏电站运维各业务模块的关联数据链路，展示跨模块的数据流转和业务关联。</p>
      </div>
    </header>

    <div class="stat-row">
      <article class="stat-card">
        <span class="stat-label">数据链路总数</span>
        <strong class="stat-value">{{ links.length }}</strong>
      </article>
      <article class="stat-card">
        <span class="stat-label">当前查看链路</span>
        <strong class="stat-value">{{ currentIndex + 1 }}/{{ links.length }}</strong>
      </article>
    </div>

    <div class="link-nav">
      <button v-for="(link, idx) in links" :key="link.id" class="btn"
        :class="{ primary: currentIndex === idx }"
        @click="loadLink(idx)">
        {{ idx + 1 }}. {{ link.name }}
      </button>
    </div>

    <p v-if="loading" role="status">正在加载数据链路…</p>

    <div v-if="data && !loading" class="link-detail">
      <h3>{{ links[currentIndex].name }}</h3>
      <pre class="data-json">{{ JSON.stringify(data, null, 2) }}</pre>
    </div>
  </section>
</template>

<script setup lang="ts">
import { onMounted, ref } from 'vue'
import { fetchJson } from '@/api/client'

interface CrossLink {
  id: number
  name: string
  api: string
}

const links = ref<CrossLink[]>([])
const currentIndex = ref(0)
const data = ref<unknown>(null)
const loading = ref(false)

async function loadLinks() {
  const result = await fetchJson<{ links: CrossLink[] }>('/api/cross')
  links.value = result.links
}
async function loadLink(idx: number) {
  currentIndex.value = idx
  loading.value = true
  try {
    const link = links.value[idx]
    data.value = await fetchJson(link.api)
  } finally {
    loading.value = false
  }
}

onMounted(async () => {
  await loadLinks()
  if (links.value.length) await loadLink(0)
})
</script>

<style scoped>
.link-nav {
  display: flex;
  flex-wrap: wrap;
  gap: 8px;
  margin: 12px 0;
}
.link-nav .btn {
  font-size: 13px;
  padding: 4px 12px;
}
.link-detail { margin-top: 16px; }
.link-detail h3 { margin-bottom: 8px; }
.data-json {
  background: #f5f5f5;
  border: 1px solid #e0e0e0;
  border-radius: 6px;
  padding: 16px;
  font-size: 12px;
  max-height: 480px;
  overflow: auto;
  white-space: pre-wrap;
  word-break: break-all;
}
</style>