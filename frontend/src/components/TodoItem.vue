<script setup>

const props = defineProps([
  "item",
  "editingId",
  "editText"
])

const emit = defineEmits([
  "delete",
  "startEdit",
  "saveEdit",
  "updateEditText"
])

</script>

<template>

<div class="todo-item">

  <span v-if="editingId !== item.id">
    {{ item.text }}
  </span>

  <input
    v-if="editingId === item.id"
    :value="editText"
    @input="emit('updateEditText', $event.target.value)"
    @keyup.enter="emit('saveEdit', item.id)"
  />

  <div class="actions">

    <button
      v-if="editingId !== item.id"
      @click="emit('startEdit', item)"
    >
      edit
    </button>

    <button
      v-if="editingId === item.id"
      @click="emit('saveEdit', item.id)"
    >
      save
    </button>

    <button
      class="delete"
      @click="emit('delete', item.id)"
    >
      delete
    </button>

  </div>

</div>

</template>

<style scoped>

.todo-item{
  display:flex;
  justify-content:space-between;
  align-items:center;
  padding:12px;
  background:white;
  border-radius:8px;
  margin-bottom:10px;
  box-shadow:0 2px 6px rgba(0,0,0,0.08);
}

.actions{
  display:flex;
  gap:6px;
}

.delete{
  background:#ff5a5a;
}

</style>