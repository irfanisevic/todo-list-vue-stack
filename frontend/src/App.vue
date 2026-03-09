<script setup>
import { ref, onMounted } from "vue"
import TodoItem from "./components/TodoItem.vue"

const API = "http://127.0.0.1:5000/API/items"

const items = ref([])
const newTodo = ref("")
const editingId = ref(null)
const editText = ref("")

async function loadItems() {
  const res = await fetch(API)
  items.value = await res.json()
}

async function addTodo() {
  if (!newTodo.value) return

  await fetch(API, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ text: newTodo.value })
  })

  newTodo.value = ""
  loadItems()
}

async function deleteTodo(id) {
  await fetch(`${API}/${id}`, { method: "DELETE" })
  loadItems()
}

function startEdit(item) {
  editingId.value = item.id
  editText.value = item.text
}

function updateEditText(value) {
  editText.value = value
}

async function saveEdit(id) {
  await fetch(`${API}/${id}`, {
    method: "PUT",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ text: editText.value })
  })

  editingId.value = null
  editText.value = ""
  loadItems()
}

onMounted(loadItems)
</script>

<template>
  <div class="container">

    <h1>Todo App</h1>

    <div class="input-box">
      <input
        v-model="newTodo"
        placeholder="Add new task..."
        @keyup.enter="addTodo"
      />
      <button @click="addTodo">Add</button>
    </div>

    <div class="todo-list">

      <TodoItem
        v-for="item in items"
        :key="item.id"
        :item="item"
        :editingId="editingId"
        :editText="editText"
        @delete="deleteTodo"
        @startEdit="startEdit"
        @saveEdit="saveEdit"
        @updateEditText="updateEditText"
      />

    </div>

  </div>
</template>

<style>

body{
  margin:0;
  font-family: Arial, Helvetica, sans-serif;
  background:#f5f5f5;
}

.container{
  display:flex;
  flex-direction:column;
  align-items:center;
  justify-content:center;
  min-height:100vh;
}

h1{
  margin-bottom:20px;
}

.input-box{
  display:flex;
  gap:10px;
  margin-bottom:30px;
}

input{
  padding:10px;
  border-radius:6px;
  border:1px solid #ddd;
  width:220px;
}

button{
  padding:10px 16px;
  border:none;
  border-radius:6px;
  background:#42b883;
  color:white;
  cursor:pointer;
}

button:hover{
  opacity:0.9;
}

.todo-list{
  width:300px;
}

</style>