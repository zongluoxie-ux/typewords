<script setup lang="ts">
import { withAppBaseURL } from '@/core/utils/base-url'
import { computed, ref } from 'vue'
import { BaseButton, BasePage } from '@/base'
import ResourceCard from '@/components/ResourceCard.vue'
import { APP_NAME, Origin } from '@/core/config/env.ts'
import type { Resource } from '@/core'

const hasLocalBooks = useRuntimeConfig().public.hasLocalBooks
let route = useRoute()
let title = APP_NAME + ' 德语学习资料'
useSeoMeta({
  title: title,
  description: title,
  ogTitle: title,
  ogDescription: title,
  ogUrl: Origin + route.fullPath,
  twitterTitle: title,
  twitterDescription: title,
})

interface Subcategory {
  name: string
  description?: string
  resources: Resource[]
}

interface Category {
  id: string
  name: string
  icon?: string
  description?: string
  resources?: Resource[]
  subcategories?: Subcategory[]
}

// 资源分类
const categories = ref<Category[]>([1, 2].map(volume => ({
  id: 'a1-' + volume,
  name: 'Schritte plus Neu · A1.' + volume,
  description: volume === 1 ? '第 1 至 7 课' : '第 8 至 14 课',
  resources: [
    ...hasLocalBooks ? [{ name: '原书与练习册', description: '215 页，可翻页并写笔记。', link: '/schritte/index.html?volume=' + volume + '&tab=reader' }] : [],
    { name: '配套语法练习', description: '每课五题，含中文解释。', link: '/schritte/index.html?volume=' + volume + '&tab=gram' },
    ...hasLocalBooks ? [{ name: '可编辑文本', description: '按原书页码整理，便于检索。', link: '/schritte/private/a1' + volume + '/text.txt' }] : [],
  ],
})))

// 当前选中的分类
const selectedCategory = ref('all')

// 筛选后的资源
const filteredResources = computed(() => {
  if (selectedCategory.value === 'all') {
    return categories.value
  }
  return categories.value.filter(cat => cat.id === selectedCategory.value)
})

function openLink(url: string) {
  return navigateTo(withAppBaseURL(url), { external: true })
}
</script>

<template>
  <BasePage>
    <div class="flex flex-col items-center justify-center px-4 py-8">
      <!-- 页面标题 -->
      <div class="text-center mb-8">
        <h1 class="text-4xl font-bold mb-4">{{ $t('resource_sharing') }}</h1>
        <p class="text-lg text-gray-600 dark:text-gray-300 max-w-3xl mx-auto">
          按分册阅读原书、查看词表，或打开本册配套语法练习。
        </p>
      </div>

      <!-- 分类筛选 -->
      <div class="card-white flex flex-wrap justify-center gap-2 mb-8 p-4">
        <BaseButton :type="selectedCategory === 'all' ? 'primary' : 'info'" @click="selectedCategory = 'all'">
          {{ $t('all_resources') }}
        </BaseButton>
        <BaseButton
          v-for="category in categories"
          :key="category.id"
          :type="selectedCategory === category.id ? 'primary' : 'info'"
          @click="selectedCategory = category.id"
        >
          {{ category.name }}
        </BaseButton>
      </div>

      <!-- 资源列表 -->
      <div class="w-full">
        <div v-for="category in filteredResources" :key="category.id" class="mb-12">
          <div class="text-center mb-6">
            <h2 class="text-2xl font-bold mb-2">{{ category.icon }} {{ category.name }}</h2>
            <p v-if="category.description" class="text-gray-600 dark:text-gray-300">
              {{ category.description }}
            </p>
          </div>

          <!-- 如果有子分类，显示子分类 -->
          <template v-if="category.subcategories">
            <div v-for="subcategory in category.subcategories" :key="subcategory.name" class="mb-10">
              <div class="text-center mb-4">
                <h3 class="text-xl font-semibold mb-2 text-gray-800 dark:text-gray-200">
                  {{ subcategory.name }}
                </h3>
                <p v-if="subcategory.description" class="text-gray-600 dark:text-gray-300">
                  {{ subcategory.description }}
                </p>
              </div>

              <div class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-5">
                <ResourceCard
                  v-for="resource in subcategory.resources"
                  :key="resource.name"
                  :resource="resource"
                  @openLink="openLink"
                />
              </div>
            </div>
          </template>

          <!-- 如果没有子分类，直接显示资源 -->
          <template v-else>
            <div class="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-5">
              <ResourceCard
                v-for="resource in category.resources"
                :key="resource.name"
                :resource="resource"
                @openLink="openLink"
              />
            </div>
          </template>
        </div>
      </div>

    </div>
  </BasePage>
</template>
