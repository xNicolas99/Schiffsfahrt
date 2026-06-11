<script setup lang="ts">
import { ref, onMounted, onBeforeUnmount } from 'vue'
import * as monaco from 'monaco-editor'
import api from '../utils/api'

const editorContainer = ref<HTMLElement | null>(null)
let editor: monaco.editor.IStandaloneCodeEditor

const projectName = ref('my_stack')
const isDeploying = ref(false)
const deployMessage = ref('')

const defaultYaml = `version: '3'\nservices:\n  web:\n    image: nginx:latest\n    ports:\n      - "8080:80"\n`

onMounted(() => {
  if (editorContainer.value) {
    editor = monaco.editor.create(editorContainer.value, {
      value: defaultYaml,
      language: 'yaml',
      theme: document.documentElement.classList.contains('dark') ? 'vs-dark' : 'vs',
      automaticLayout: true,
      minimap: { enabled: false }
    })
  }
})

onBeforeUnmount(() => {
  if (editor) {
    editor.dispose()
  }
})

const deployStack = async () => {
  if (!editor || !projectName.value) return
  isDeploying.value = true
  deployMessage.value = 'Deploying...'

  try {
    const yamlContent = editor.getValue()
    await api.post('/docker/compose/up', {
      project_name: projectName.value,
      yaml_content: yamlContent
    })
    deployMessage.value = 'Deployment successful!'
  } catch (e: any) {
    deployMessage.value = `Error: ${e.response?.data?.detail || e.message}`
  } finally {
    isDeploying.value = false
    setTimeout(() => deployMessage.value = '', 5000)
  }
}

const destroyStack = async () => {
  if (!projectName.value) return
  isDeploying.value = true
  deployMessage.value = 'Destroying stack...'

  try {
    await api.post('/docker/compose/down', {
      project_name: projectName.value
    })
    deployMessage.value = 'Stack destroyed successfully!'
  } catch (e: any) {
    deployMessage.value = `Error: ${e.response?.data?.detail || e.message}`
  } finally {
    isDeploying.value = false
    setTimeout(() => deployMessage.value = '', 5000)
  }
}
</script>

<template>
  <div class="h-[calc(100vh-8rem)] flex flex-col space-y-4">
    <div class="flex justify-between items-center">
      <h2 class="text-2xl font-bold text-gray-800 dark:text-white">Compose Editor</h2>

      <div class="flex space-x-4 items-center">
        <input v-model="projectName" type="text" placeholder="Project Name" class="p-2 border rounded dark:bg-gray-800 dark:border-gray-700 dark:text-white">
        <button @click="deployStack" :disabled="isDeploying" class="px-4 py-2 bg-blue-600 text-white rounded hover:bg-blue-700 disabled:opacity-50">
          Deploy Stack
        </button>
        <button @click="destroyStack" :disabled="isDeploying" class="px-4 py-2 bg-red-600 text-white rounded hover:bg-red-700 disabled:opacity-50">
          Destroy Stack
        </button>
      </div>
    </div>

    <div v-if="deployMessage" class="p-4 bg-gray-100 dark:bg-gray-800 rounded text-gray-800 dark:text-white font-mono text-sm border-l-4 border-blue-500">
      {{ deployMessage }}
    </div>

    <div ref="editorContainer" class="flex-grow border border-gray-300 dark:border-gray-700 rounded-lg overflow-hidden"></div>
  </div>
</template>
