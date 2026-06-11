<script setup lang="ts">
import { ref, onMounted, onBeforeUnmount } from 'vue'
import { useRoute } from 'vue-router'
import { Terminal } from '@xterm/xterm'
import { FitAddon } from '@xterm/addon-fit'
import '@xterm/xterm/css/xterm.css'

const route = useRoute()
const terminalRef = ref<HTMLElement | null>(null)
let term: Terminal
let fitAddon: FitAddon
let ws: WebSocket

onMounted(() => {
  const containerId = route.params.id as string

  term = new Terminal({
    theme: {
      background: '#1a202c',
      foreground: '#a0aec0'
    }
  })

  fitAddon = new FitAddon()
  term.loadAddon(fitAddon)

  if (terminalRef.value) {
    term.open(terminalRef.value)
    fitAddon.fit()
  }

  ws = new WebSocket(`ws://127.0.0.1:8000/api/v1/docker/containers/${containerId}/ws`)

  ws.onmessage = (event) => {
    term.write(event.data + '\r\n')
  }

  ws.onopen = () => {
    term.write('\x1b[32mConnected to container logs...\x1b[0m\r\n')
  }

  ws.onclose = () => {
    term.write('\r\n\x1b[31mDisconnected from container.\x1b[0m\r\n')
  }

  window.addEventListener('resize', () => fitAddon.fit())
})

onBeforeUnmount(() => {
  if (ws) ws.close()
  if (term) term.dispose()
})
</script>

<template>
  <div class="h-[calc(100vh-8rem)]">
    <div class="flex items-center justify-between mb-4">
      <h2 class="text-2xl font-bold text-gray-800 dark:text-white">Container Terminal / Logs</h2>
      <button @click="$router.back()" class="px-4 py-2 bg-gray-200 dark:bg-gray-700 rounded text-gray-700 dark:text-gray-200">Back</button>
    </div>
    <div ref="terminalRef" class="h-full w-full bg-[#1a202c] rounded overflow-hidden p-2"></div>
  </div>
</template>
