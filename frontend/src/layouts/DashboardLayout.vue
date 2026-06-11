<script setup lang="ts">
import { useAppStore } from '../store/app'
import { Sun, Moon, Server, Settings, Activity, Network, Box } from 'lucide-vue-next'
import { onMounted } from 'vue'

const store = useAppStore()

onMounted(() => {
  store.initDarkMode()
})
</script>

<template>
  <div class="min-h-screen bg-gray-50 dark:bg-gray-900 transition-colors duration-200">
    <aside class="fixed inset-y-0 left-0 w-64 bg-white dark:bg-gray-800 border-r border-gray-200 dark:border-gray-700">
      <div class="flex items-center justify-between p-4 border-b border-gray-200 dark:border-gray-700">
        <h1 class="text-xl font-bold text-blue-600 dark:text-blue-400">YachtPlus V2</h1>
        <button @click="store.toggleDarkMode()" class="p-2 rounded hover:bg-gray-100 dark:hover:bg-gray-700 text-gray-600 dark:text-gray-300">
          <Moon v-if="!store.darkMode" :size="20" />
          <Sun v-else :size="20" />
        </button>
      </div>

      <nav class="p-4 space-y-2">
        <router-link to="/dashboard" class="flex items-center space-x-3 p-3 rounded-lg hover:bg-gray-100 dark:hover:bg-gray-700 text-gray-700 dark:text-gray-200" active-class="bg-blue-50 dark:bg-blue-900 text-blue-600 dark:text-blue-300">
          <Activity :size="20" />
          <span>Dashboard</span>
        </router-link>
        <router-link to="/containers" class="flex items-center space-x-3 p-3 rounded-lg hover:bg-gray-100 dark:hover:bg-gray-700 text-gray-700 dark:text-gray-200" active-class="bg-blue-50 dark:bg-blue-900 text-blue-600 dark:text-blue-300">
          <Server :size="20" />
          <span>Containers</span>
        </router-link>
        <router-link to="/compose" class="flex items-center space-x-3 p-3 rounded-lg hover:bg-gray-100 dark:hover:bg-gray-700 text-gray-700 dark:text-gray-200" active-class="bg-blue-50 dark:bg-blue-900 text-blue-600 dark:text-blue-300">
          <Box :size="20" />
          <span>Compose Editor</span>
        </router-link>
        <router-link to="/settings" class="flex items-center space-x-3 p-3 rounded-lg hover:bg-gray-100 dark:hover:bg-gray-700 text-gray-700 dark:text-gray-200" active-class="bg-blue-50 dark:bg-blue-900 text-blue-600 dark:text-blue-300">
          <Settings :size="20" />
          <span>Settings</span>
        </router-link>
      </nav>
    </aside>

    <main class="ml-64 p-8">
      <router-view></router-view>
    </main>
  </div>
</template>
