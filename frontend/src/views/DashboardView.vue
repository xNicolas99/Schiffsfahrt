<script setup lang="ts">
import { ref, onMounted } from 'vue'
import { Server, Cpu, HardDrive } from 'lucide-vue-next'
import api from '../utils/api'

const stats = ref({
  total: 0,
  running: 0,
  stopped: 0
})

onMounted(async () => {
  try {
    const res = await api.get('/docker/containers')
    const containers = res.data
    stats.value.total = containers.length
    stats.value.running = containers.filter((c: any) => c.status === 'running').length
    stats.value.stopped = containers.filter((c: any) => c.status !== 'running').length
  } catch (error) {
    console.error("Failed to load dashboard stats", error)
  }
})
</script>

<template>
  <div class="space-y-6">
    <h2 class="text-2xl font-bold text-gray-800 dark:text-white">Dashboard Overview</h2>

    <div class="grid grid-cols-1 md:grid-cols-3 gap-6">
      <div class="bg-white dark:bg-gray-800 p-6 rounded-xl shadow-sm border border-gray-200 dark:border-gray-700">
        <div class="flex items-center space-x-4">
          <div class="p-3 bg-blue-100 dark:bg-blue-900 rounded-lg text-blue-600 dark:text-blue-300">
            <Server :size="24" />
          </div>
          <div>
            <p class="text-sm text-gray-500 dark:text-gray-400">Total Containers</p>
            <h3 class="text-2xl font-bold text-gray-800 dark:text-white">{{ stats.total }}</h3>
          </div>
        </div>
      </div>

      <div class="bg-white dark:bg-gray-800 p-6 rounded-xl shadow-sm border border-gray-200 dark:border-gray-700">
        <div class="flex items-center space-x-4">
          <div class="p-3 bg-green-100 dark:bg-green-900 rounded-lg text-green-600 dark:text-green-300">
            <Cpu :size="24" />
          </div>
          <div>
            <p class="text-sm text-gray-500 dark:text-gray-400">Running</p>
            <h3 class="text-2xl font-bold text-gray-800 dark:text-white">{{ stats.running }}</h3>
          </div>
        </div>
      </div>

      <div class="bg-white dark:bg-gray-800 p-6 rounded-xl shadow-sm border border-gray-200 dark:border-gray-700">
        <div class="flex items-center space-x-4">
          <div class="p-3 bg-red-100 dark:bg-red-900 rounded-lg text-red-600 dark:text-red-300">
            <HardDrive :size="24" />
          </div>
          <div>
            <p class="text-sm text-gray-500 dark:text-gray-400">Stopped</p>
            <h3 class="text-2xl font-bold text-gray-800 dark:text-white">{{ stats.stopped }}</h3>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>
