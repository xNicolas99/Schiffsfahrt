<script setup lang="ts">
import { ref, onMounted } from 'vue'
import api from '../utils/api'

const smtp = ref({
  server: '',
  port: 587,
  use_tls: true,
  username: '',
  password: '',
  sender_email: '',
  recipient_email: '',
  is_enabled: false
})

const watchtower = ref({
  watchtower_interval: 24,
  watchtower_enabled: true,
  watchtower_cleanup: true,
  watchtower_blacklist: ''
})

const discovering = ref(false)
const saveMessage = ref('')

onMounted(async () => {
  try {
    const smtpRes = await api.get('/smtp/')
    smtp.value = smtpRes.data

    const wtRes = await api.get('/settings/')
    watchtower.value = wtRes.data
  } catch (e) {
    console.error(e)
  }
})

const autoDiscover = async () => {
  if (!smtp.value.sender_email) return
  discovering.value = true
  try {
    const res = await api.post('/smtp/autodiscover', { email: smtp.value.sender_email })
    smtp.value.server = res.data.server
    smtp.value.port = res.data.port
    smtp.value.use_tls = res.data.use_tls
  } catch (e) {
    console.error(e)
  } finally {
    discovering.value = false
  }
}

const saveSettings = async () => {
  try {
    await api.put('/smtp/', smtp.value)
    await api.put('/settings/', watchtower.value)
    saveMessage.value = "Settings saved successfully!"
    setTimeout(() => saveMessage.value = '', 3000)
  } catch (e) {
    saveMessage.value = "Failed to save settings."
  }
}
</script>

<template>
  <div class="max-w-4xl space-y-8">
    <h2 class="text-2xl font-bold text-gray-800 dark:text-white">System Settings</h2>

    <div v-if="saveMessage" class="p-4 bg-green-100 text-green-700 rounded-lg">
      {{ saveMessage }}
    </div>

    <div class="bg-white dark:bg-gray-800 p-6 rounded-xl shadow-sm border border-gray-200 dark:border-gray-700 space-y-4">
      <div class="flex justify-between items-center">
        <h3 class="text-lg font-bold text-gray-800 dark:text-white">SMTP Notifications</h3>
        <label class="flex items-center cursor-pointer">
          <input type="checkbox" v-model="smtp.is_enabled" class="sr-only peer">
          <div class="w-11 h-6 bg-gray-200 peer-focus:outline-none rounded-full peer dark:bg-gray-700 peer-checked:after:translate-x-full peer-checked:after:border-white after:content-[''] after:absolute after:top-[2px] after:left-[2px] after:bg-white after:border-gray-300 after:border after:rounded-full after:h-5 after:w-5 after:transition-all dark:border-gray-600 peer-checked:bg-blue-600"></div>
        </label>
      </div>

      <div class="grid grid-cols-1 md:grid-cols-2 gap-4">
        <div class="space-y-1">
          <label class="text-sm font-medium text-gray-700 dark:text-gray-300">Sender Email</label>
          <div class="flex space-x-2">
            <input v-model="smtp.sender_email" type="email" class="w-full p-2 border rounded dark:bg-gray-700 dark:border-gray-600 dark:text-white">
            <button @click="autoDiscover" :disabled="discovering" class="px-3 bg-blue-100 text-blue-700 rounded hover:bg-blue-200 text-sm whitespace-nowrap">
              {{ discovering ? '...' : 'Auto-Fill' }}
            </button>
          </div>
        </div>

        <div class="space-y-1">
          <label class="text-sm font-medium text-gray-700 dark:text-gray-300">Recipient Email</label>
          <input v-model="smtp.recipient_email" type="email" class="w-full p-2 border rounded dark:bg-gray-700 dark:border-gray-600 dark:text-white">
        </div>

        <div class="space-y-1">
          <label class="text-sm font-medium text-gray-700 dark:text-gray-300">SMTP Server</label>
          <input v-model="smtp.server" type="text" class="w-full p-2 border rounded dark:bg-gray-700 dark:border-gray-600 dark:text-white">
        </div>

        <div class="space-y-1 flex space-x-4">
          <div class="w-1/2 space-y-1">
            <label class="text-sm font-medium text-gray-700 dark:text-gray-300">Port</label>
            <input v-model="smtp.port" type="number" class="w-full p-2 border rounded dark:bg-gray-700 dark:border-gray-600 dark:text-white">
          </div>
          <div class="w-1/2 flex items-center pt-6">
            <label class="flex items-center space-x-2 text-gray-700 dark:text-gray-300">
              <input v-model="smtp.use_tls" type="checkbox" class="rounded text-blue-600">
              <span>Use TLS</span>
            </label>
          </div>
        </div>

        <div class="space-y-1">
          <label class="text-sm font-medium text-gray-700 dark:text-gray-300">Username</label>
          <input v-model="smtp.username" type="text" class="w-full p-2 border rounded dark:bg-gray-700 dark:border-gray-600 dark:text-white">
        </div>

        <div class="space-y-1">
          <label class="text-sm font-medium text-gray-700 dark:text-gray-300">Password</label>
          <input v-model="smtp.password" type="password" class="w-full p-2 border rounded dark:bg-gray-700 dark:border-gray-600 dark:text-white">
        </div>
      </div>
    </div>

    <div class="bg-white dark:bg-gray-800 p-6 rounded-xl shadow-sm border border-gray-200 dark:border-gray-700 space-y-4">
      <div class="flex justify-between items-center">
        <h3 class="text-lg font-bold text-gray-800 dark:text-white">Watchtower (Auto-Updater)</h3>
        <label class="flex items-center cursor-pointer">
          <input type="checkbox" v-model="watchtower.watchtower_enabled" class="sr-only peer">
          <div class="w-11 h-6 bg-gray-200 peer-focus:outline-none rounded-full peer dark:bg-gray-700 peer-checked:after:translate-x-full peer-checked:after:border-white after:content-[''] after:absolute after:top-[2px] after:left-[2px] after:bg-white after:border-gray-300 after:border after:rounded-full after:h-5 after:w-5 after:transition-all dark:border-gray-600 peer-checked:bg-blue-600"></div>
        </label>
      </div>

      <div class="grid grid-cols-1 gap-4">
        <div class="space-y-1">
          <label class="text-sm font-medium text-gray-700 dark:text-gray-300">Check Interval (Hours)</label>
          <input v-model="watchtower.watchtower_interval" type="number" class="w-full p-2 border rounded dark:bg-gray-700 dark:border-gray-600 dark:text-white">
        </div>

        <label class="flex items-center space-x-2 text-gray-700 dark:text-gray-300">
          <input v-model="watchtower.watchtower_cleanup" type="checkbox" class="rounded text-blue-600">
          <span>Remove old images after update (Cleanup)</span>
        </label>

        <div class="space-y-1">
          <label class="text-sm font-medium text-gray-700 dark:text-gray-300">Blacklist (Comma separated container names)</label>
          <input v-model="watchtower.watchtower_blacklist" type="text" placeholder="e.g. database, redis" class="w-full p-2 border rounded dark:bg-gray-700 dark:border-gray-600 dark:text-white">
        </div>
      </div>
    </div>

    <div class="flex justify-end">
      <button @click="saveSettings" class="px-6 py-2 bg-blue-600 text-white rounded-lg hover:bg-blue-700">Save All Settings</button>
    </div>
  </div>
</template>
